#!/usr/bin/env python3
"""
Parse inverter monthly generation reports into one billable daily dataset.

Usage:
    python parse_inverter.py --start 2026-08-22 --end 2026-10-31 --out daily.json FILE [FILE ...]

Input files: .xlsx or .csv exported by the inverter portal, one per inverter per month,
with a date column (header like "Time" / "Date") and a kWh column (header containing "kWh").
The inverter id is read from the filename ("inverter_1", "Inverter-2", "INV3" ...).
Use --inv-map "pattern=ID" to override when filenames don't carry an id.

Output JSON:
  inverters  : sorted list of inverter ids
  daily      : {date: {inv_id: "kWh as string"}} for dates inside [start, end]
  excluded   : {date: {inv_id: kWh}} for non-zero days outside the window (test/commissioning energy)
  gaps       : list of (date, inv_id) inside the window with no reading
  summary    : per-month per-inverter totals (kWh, Decimal-exact), grand total
Prints a reconciliation table. Exits non-zero on duplicate readings or missing days unless --allow-gaps.
"""
import argparse, csv, json, re, sys
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path


def inv_id_from_name(name, inv_map):
    for pat, iid in inv_map:
        if re.search(pat, name, re.I):
            return iid
    m = re.search(r"inv(?:erter)?[\s_\-]*0*(\d+)", name, re.I)
    if not m:
        sys.exit(f"Cannot read inverter id from filename: {name}. Pass --inv-map 'pattern=ID'.")
    return m.group(1)


def to_date(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = str(v).strip()
    for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d", "%d-%b-%Y", "%d %b %Y", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


def rows_from(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        import warnings, openpyxl
        warnings.filterwarnings("ignore")
        ws = openpyxl.load_workbook(p, data_only=True).active
        return [list(r) for r in ws.iter_rows(values_only=True)]
    with open(p, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.reader(f)]


def parse_file(path):
    rows = [r for r in rows_from(path) if r and any(c not in (None, "") for c in r)]
    hdr_i = next((i for i, r in enumerate(rows) if any("kwh" in str(c).lower() for c in r)), None)
    if hdr_i is None:
        sys.exit(f"No kWh column header found in {path}")
    hdr = [str(c).lower() if c is not None else "" for c in rows[hdr_i]]
    kcol = next(i for i, h in enumerate(hdr) if "kwh" in h)
    dcol = next((i for i, h in enumerate(hdr) if h.strip() in ("time", "date", "day") or "date" in h or "time" in h), 0)
    out = {}
    for r in rows[hdr_i + 1:]:
        d = to_date(r[dcol])
        if d is None:
            continue  # total / footer rows
        v = r[kcol]
        v = "0" if v in (None, "", "-", "--") else str(v).replace(",", "").strip()
        Decimal(v)  # raises if not numeric
        if d in out:
            sys.exit(f"Duplicate date {d} in {path}")
        out[d] = v
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--start", required=True, help="first billable date YYYY-MM-DD (inclusive)")
    ap.add_argument("--end", required=True, help="last billable date YYYY-MM-DD (inclusive)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--inv-map", action="append", default=[], help="regex=ID, repeatable")
    ap.add_argument("--allow-gaps", action="store_true")
    a = ap.parse_args()
    start, end = to_date(a.start), to_date(a.end)
    inv_map = [tuple(x.split("=", 1)) for x in a.inv_map]

    data = {}  # inv -> {date: str}
    for f in a.files:
        iid = inv_id_from_name(Path(f).name, inv_map)
        for d, v in parse_file(f).items():
            if d in data.setdefault(iid, {}):
                sys.exit(f"Inverter {iid} has two readings for {d} (overlapping files?)")
            data[iid][d] = v

    invs = sorted(data, key=lambda x: int(x) if x.isdigit() else x)
    daily, excluded, gaps = {}, {}, []
    d = start
    while d <= end:
        for i in invs:
            if d not in data[i]:
                gaps.append((d.isoformat(), i))
        if any(d in data[i] for i in invs):
            daily[d.isoformat()] = {i: data[i].get(d, "0") for i in invs}
        d += timedelta(days=1)
    for i in invs:
        for dd, v in data[i].items():
            if (dd < start or dd > end) and Decimal(v) != 0:
                excluded.setdefault(dd.isoformat(), {})[i] = v

    # summary by month, Decimal-exact
    months = {}
    for dd, rec in daily.items():
        m = months.setdefault(dd[:7], {i: Decimal(0) for i in invs})
        for i in invs:
            m[i] += Decimal(rec[i])
    grand = sum((sum(m.values()) for m in months.values()), Decimal(0))
    excl_tot = sum((Decimal(v) for rec in excluded.values() for v in rec.values()), Decimal(0))

    # second route: sum straight from the raw per-inverter series inside the window
    route2 = sum((Decimal(v) for i in invs for dd, v in data[i].items() if start <= dd <= end), Decimal(0))
    if route2 != grand:
        sys.exit(f"Reconciliation failed: month build {grand} vs raw sum {route2}")

    summary = {
        "months": {k: {**{i: str(v) for i, v in m.items()}, "total": str(sum(m.values()))} for k, m in sorted(months.items())},
        "inverter_totals": {i: str(sum((m[i] for m in months.values()), Decimal(0))) for i in invs},
        "grand_total_kwh": str(grand),
        "excluded_kwh": str(excl_tot),
        "days_in_window": (end - start).days + 1,
        "days_with_data": len(daily),
    }
    Path(a.out).write_text(json.dumps({"inverters": invs, "start": start.isoformat(), "end": end.isoformat(),
                                       "daily": daily, "excluded": excluded, "gaps": gaps, "summary": summary}, indent=1))

    w = 12
    print(f"Window {start} to {end}  |  inverters: {', '.join(invs)}  |  files: {len(a.files)}")
    print("Month".ljust(9) + "".join(f"Inv {i}".rjust(w) for i in invs) + "Total".rjust(w))
    for k, m in sorted(months.items()):
        print(k.ljust(9) + "".join(f"{m[i]:,.2f}".rjust(w) for i in invs) + f"{sum(m.values()):,.2f}".rjust(w))
    print("TOTAL".ljust(9) + "".join(f"{Decimal(summary['inverter_totals'][i]):,.2f}".rjust(w) for i in invs) + f"{grand:,.2f}".rjust(w))
    print(f"Raw-sum check: {route2:,.2f}  OK")
    if excluded:
        print(f"Excluded non-zero energy outside window: {excl_tot:,.2f} kWh on {len(excluded)} day(s): {', '.join(sorted(excluded))}")
    if gaps:
        print(f"WARNING: {len(gaps)} missing reading(s) inside window: {gaps[:10]}{' ...' if len(gaps) > 10 else ''}")
        if not a.allow_gaps:
            sys.exit("Stop: missing days. Get the data or rerun with --allow-gaps and disclose it on the bill.")


if __name__ == "__main__":
    main()
