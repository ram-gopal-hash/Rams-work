#!/usr/bin/env python3
"""Rewrite the four published tables positionally from the model.

A table row is a series, not a set of independent figures: replacing by value
lets one year's number overwrite another's when the two happened to print the
same. These four are rebuilt cell by cell from the register and the model, and
every label they consume is withheld from the value-matching pass.
"""
import json, sys
from openpyxl import load_workbook

REG = {e["lab"]: e for e in json.load(open("/tmp/register.json"))}
CONSUMED = set()

def M(lab, default=None):
    e = REG.get(lab)
    if e is None:
        if default is not None: return default
        raise KeyError(f"register has no entry for {lab!r}")
    CONSUMED.add(lab); return e["mdl"]

def cr(v, dp=2):  return f"{v:,.{dp}f}" if abs(v) >= 1000 else f"{v:.{dp}f}"
def pc(v, dp=1):  return f"{v*100:.{dp}f}%"
def xx(v, dp=2):  return f"{v:.{dp}f}x"

def setcell(cell, text):
    """Write text into a table cell, keeping the first run's formatting."""
    p = cell.paragraphs[0] if hasattr(cell, "paragraphs") else cell.text_frame.paragraphs[0]
    runs = p.runs
    if runs:
        runs[0].text = text
        for r in runs[1:]: r.text = ""
    else:
        p.add_run().text = text

# ── plan table 4 and deck slide 13: the consolidated projection ───────────
PROJ_ROWS = [
    ("Revenue",                                 "revenue, Rs Cr",          cr),
    ("Direct cost",                             "direct cost, Rs Cr",      cr),
    ("Corporate payroll, office and insurance", "corporate cost, Rs Cr",   cr),
    ("EBITDA",                                  "EBITDA, Rs Cr",           cr),
    ("EBITDA margin",                           "EBITDA margin",           pc),
    ("Finance cost, net of DSRA interest",      "finance cost, Rs Cr",     cr),
    ("Book depreciation",                       "book depreciation, Rs Cr",cr),
    ("Current tax",                             "current tax, Rs Cr",      cr),
    ("PAT",                                     "profit after tax, Rs Cr", cr),
    ("Principal repaid",                        "principal repaid, Rs Cr", cr),
    ("Free cash to equity",                     "free cash to equity, Rs Cr", cr),
    ("DSCR",                                    "DSCR",                    lambda v: f"{v:.2f}"),
    ("Closing debt",                            "closing debt, Rs Cr",     cr),
]

def plan_table4(t, log):
    for row in list(t.rows)[1:]:
        lab = row.cells[0].text.strip()
        hit = next((m for m in PROJ_ROWS if m[0] == lab), None)
        if hit is None: log.append(f"plan table 4: no mapping for row {lab!r}"); continue
        _, metric, fmt = hit
        for y in range(1, 8):
            e = REG.get(f"Y{y} {metric}")
            cur = row.cells[y].text.strip()
            if e is None:
                if cur.lower() != "nil":
                    log.append(f"plan table 4: no register entry for Y{y} {metric} (cell reads {cur!r})")
                continue
            CONSUMED.add(f"Y{y} {metric}")
            setcell(row.cells[y], fmt(e["mdl"]))

def deck_proj(tbl, log):
    cols = {1: 1, 2: 4, 3: 7}            # the deck shows Y1, Y4, Y7
    NAMES = {"Revenue":"revenue, Rs Cr", "EBITDA":"EBITDA, Rs Cr",
             "EBITDA margin":"EBITDA margin", "Finance cost, net":"finance cost, Rs Cr",
             "Current tax":"current tax, Rs Cr", "Profit after tax":"profit after tax, Rs Cr",
             "DSCR":"DSCR", "Closing debt":"closing debt, Rs Cr"}
    FMT = {"EBITDA margin": pc, "DSCR": xx,
           "Closing debt": lambda v: f"{v:,.1f}" if v >= 1000 else f"{v:.1f}"}
    for row in list(tbl.rows)[1:]:
        lab = row.cells[0].text.strip()
        metric = NAMES.get(lab)
        if metric is None: log.append(f"deck slide 13: no mapping for {lab!r}"); continue
        fmt = FMT.get(lab, cr)
        for ci, y in cols.items():
            e = REG.get(f"Y{y} {metric}")
            cur = row.cells[ci].text.strip()
            if e is None:
                if cur.lower() != "nil":
                    log.append(f"deck slide 13: no entry for Y{y} {metric} (reads {cur!r})")
                continue
            CONSUMED.add(f"Y{y} {metric}")
            setcell(row.cells[ci], fmt(e["mdl"]))

# ── deck slide 11: the business-line table ────────────────────────────────
LINE_ROWS = [("C&I PPA","C&I"), ("Open access and group captive","Open access"),
             ("DISCOM PPA","DISCOM"), ("Acquired operating assets","Acquired"),
             ("Acquired assets","Acquired"), ("BESS as a service","BESS"),
             ("BESS","BESS"), ("Demand aggregation","VPP"), ("VPP","VPP")]

VPP_IRR = None          # set by restate.py from the model's Line Returns sheet

def deck_lines(tbl, log, plan=False):
    tot_rev = tot_dc = tot_ebit = tot_cap = 0.0
    for row in list(tbl.rows)[1:]:
        lab = row.cells[0].text.strip()
        hit = next((s for n, s in LINE_ROWS if n == lab), None)
        if hit is None: continue
        vol  = M(f"{hit}: Year 1 volume, GWh")
        rev  = M(f"{hit}: Year 1 revenue")
        dc   = M(f"{hit}: direct cost")
        ebit = M(f"{hit}: Year 1 EBITDA")
        cap  = M(f"{hit}: capex")
        ay   = M(f"{hit}: Year 1 asset yield")
        setcell(row.cells[2], (f"{vol:.2f} GWh" if plan else f"{vol:.2f}"))
        setcell(row.cells[3], cr(rev)); setcell(row.cells[4], cr(dc))
        setcell(row.cells[5], cr(ebit)); setcell(row.cells[6], cr(cap, 1))
        setcell(row.cells[7], pc(ay))
        irr = REG.get(f"{hit}: project IRR")
        if irr is not None:
            CONSUMED.add(f"{hit}: project IRR"); setcell(row.cells[8], pc(irr["mdl"], 2))
        elif hit == "VPP" and VPP_IRR is not None:
            setcell(row.cells[8], pc(VPP_IRR, 2))
        if hit == "VPP":
            setcell(row.cells[1], "45 GWh, 15 MW")
        tot_rev += rev; tot_dc += dc; tot_ebit += ebit; tot_cap += cap
    for row in list(tbl.rows)[1:]:
        lab = row.cells[0].text.strip()
        if lab == "Segment total":
            seg = M("Segment EBITDA before corporate, Rs Cr")
            setcell(row.cells[3], cr(M("Year 1 revenue, Rs Cr")))
            setcell(row.cells[4], cr(tot_dc)); setcell(row.cells[5], cr(seg))
            setcell(row.cells[6], cr(M("Hard capex, Rs Cr"), 1))
            setcell(row.cells[7], pc(seg/tot_cap))
            if abs(seg-tot_ebit) > 0.02:
                log.append(f"deck slide 11: segment EBITDA {seg:.4f} against the "
                           f"sum of the lines {tot_ebit:.4f}")
        elif lab.startswith("Corporate payroll"):
            c = M("Corporate overhead, Year 1, Rs Cr")
            setcell(row.cells[4], cr(c)); setcell(row.cells[5], f"({cr(c)})")
        elif lab == "Consolidated EBITDA":
            setcell(row.cells[3], cr(M("Year 1 revenue, Rs Cr")))
            setcell(row.cells[5], cr(M("Year 1 EBITDA, Rs Cr")))

def plan_exit(t, EX, y7ebitda, log):
    """Plan table 6: the same exit table, with the Year 7 EBITDA row on top."""
    ROWS = {"Year 7 EBITDA": (None, cr), "Enterprise value": ("EV", lambda v: f"{v:.2f}"),
            "Less net debt": ("ND", lambda v: f"({abs(v):.2f})"),
            "Add DSRA release": ("DSR", lambda v: f"{v:.2f}"),
            "Equity proceeds": ("PROC", lambda v: f"{v:.2f}"),
            "Equity IRR": ("IRR", lambda v: pc(v,2)), "Money-on-money": ("MOM", xx)}
    for row in list(t.rows)[1:]:
        lab = row.cells[0].text.strip()
        hit = ROWS.get(lab)
        if hit is None: log.append(f"plan table 6: no mapping for {lab!r}"); continue
        key, fmt = hit
        for ci in (1, 2, 3):
            setcell(row.cells[ci], fmt(y7ebitda) if key is None else fmt(EX[key][ci-1]))

# ── deck slide 14: the exit table ─────────────────────────────────────────
def deck_exit(tbl, EX, log):
    ROWS = {"Enterprise value": ("EV", cr), "Less net debt": ("ND", lambda v: f"({cr(abs(v))})"),
            "Add debt service reserve release": ("DSR", lambda v: f"{v:.2f}"),
            "Equity proceeds": ("PROC", cr), "Equity IRR": ("IRR", lambda v: pc(v,2)),
            "Money-on-money": ("MOM", xx)}
    for row in list(tbl.rows)[1:]:
        lab = row.cells[0].text.strip()
        hit = ROWS.get(lab)
        if hit is None: log.append(f"deck slide 14: no mapping for {lab!r}"); continue
        key, fmt = hit
        for ci in (1, 2, 3):
            setcell(row.cells[ci], fmt(EX[key][ci-1]))
    for m, j in (("8.0x", 0), ("10.0x", 2)):
        for lab in ("Enterprise value at %s, Rs Cr", "Equity proceeds at %s, Rs Cr",
                    "Equity IRR at %s", "Money-on-money at %s"):
            CONSUMED.add(lab % m)
    for lab in ("Equity proceeds at exit, Rs Cr", "Equity IRR at the exit multiple",
                "Money-on-money", "DSRA release at exit, Rs Cr"):
        CONSUMED.add(lab)
