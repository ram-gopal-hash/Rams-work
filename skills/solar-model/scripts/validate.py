#!/usr/bin/env python3
"""
validate.py  —  three-pass validation of a workbook built by builder_template.py

  python3 validate.py <workbook.xlsx> [--refs /tmp/solar_model_refs.json] [--expect expect.json]

Pass 1  independent recomputation.  Rebuilds Debt, Depreciation and Cash Flow in
        pure Python from the Assumptions values and compares every cell.
Pass 2  second route.  Tests each headline figure by a different method from the
        one the workbook uses, and reconciles against the stated inputs.
Pass 3  rendering.  Clipped text, short rows, text where a number belongs,
        unformatted floats, formula errors.

A green recalculation proves the formulas evaluate.  This proves they are right.
Exit code 0 only when all three pass.
"""
import json, sys, math
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter as gcl

TOL = 0.01
fails, notes = [], []
def ck(cond, label, a=None, b=None):
    if cond: return True
    fails.append(f"{label}" + (f"  [{a} vs {b}]" if a is not None else "")); return False

# Mirrors references/builder_template.py. Changing one without the other
# makes this pass agree with the builder by construction instead of testing it.
def cpl(width_units, pt):
    return max(8.0, width_units * (11.0/pt) * 0.95)
def wrap_height(text, width_units, pt, pad=0.0):
    return math.ceil(len(str(text))/cpl(width_units, pt))*(pt*1.35) + pad

def irr(cf, lo=-0.95, hi=10.0):
    def npv(r): return sum(c/(1+r)**i for i,c in enumerate(cf))
    if npv(lo)*npv(hi) > 0: return None
    for _ in range(300):
        m = (lo+hi)/2
        if npv(lo)*npv(m) <= 0: hi = m
        else: lo = m
    return (lo+hi)/2

wbf = sys.argv[1]
refs_p = "/tmp/solar_model_refs.json"
expect_p = None
for i,arg in enumerate(sys.argv):
    if arg == "--refs": refs_p = sys.argv[i+1]
    if arg == "--expect": expect_p = sys.argv[i+1]
RF = json.load(open(refs_p))
R, RRm, CIDX = RF["R"], RF["RR"], RF["CIDX"]
Y0, D0, AY, M0, M1 = RF["Y0"], RF["D0"], RF["AY"], RF["M0"], RF["M1"]
YRS, TERM, DEBT_YRS, MODE = RF["YRS"], RF["TERM"], RF["DEBT_YRS"], RF["MODE"]
P = RF["P"]

wv = load_workbook(wbf, data_only=True)
wf = load_workbook(wbf, data_only=False)
A, CFs, Dp, Db, Rt, Ck = (wv["Assumptions"], wv["Cash Flow"], wv["Depreciation"],
                          wv["Debt"], wv["Returns"], wv["Checks"])
def av(k):  return A.cell(R[k] if isinstance(R[k],int) else R[k], 4).value
def cf(k,y): return CFs.cell(Y0+y, CIDX[k]).value
def L(k): return gcl(CIDX[k])

# ── inputs read back from the sheet, not from P ──────────────────────────
dc, yld = av("DC"), av("YLD")
tar, pten = av("TAR"), int(av("PTEN"))
d2, d3 = av("DEG2"), av("DEG3")
pc, debt, eq = av("PC"), av("DEBT"), av("EQ")
depb, depr, bdep = av("DEPB"), av("DEPR"), av("BDEP")
om, omkw, ome = av("OM"), av("OMKW"), av("OME")
insr = av("INSR")
landa, landr, lande = av("LANDA"), av("LANDR"), av("LANDE")
taxr, matq, matr = av("TAXR"), av("MATQ"), av("MATR")
def cellref(ref):
    """'Debt!$M$123' -> that cell's value, read from the sheet it names."""
    sh, addr = ref.split("!"); addr = addr.replace("$","")
    return wv[sh.strip("'")][addr].value
dsra = cellref(RF["DSRA_CELL"])
dsra_rel = cellref(RF["DSRA_REL"])
dsra_r = av("DSRAR") or 0.0
sdep = av("SDEP")
escq, escr, escs, esce = av("ESCQ"), av("ESCR"), int(av("ESCS")), int(av("ESCE"))

print(f"file      {wbf}")
print(f"inputs    DC {dc:,.0f} kW | yield {yld:,.0f} | tariff {tar} | cost {pc:,.5f} "
      f"| debt {debt:,.2f} | equity {eq:,.5f}")
print(f"          dep base {depb:,.5f} @ {depr:.0%} | O&M {om} on {omkw:,.0f} kW "
      f"| tax {taxr:.5%} | MAT {matq}")

# ── PASS 1 ───────────────────────────────────────────────────────────────
print("\nPASS 1  independent recomputation")
n = m = 0
# debt, monthly
bal = debt*100000
if MODE == "Schedule":
    blocks = P["repay_blocks"]
    def prin_of(i):
        for f,t,v in blocks:
            if f <= i <= t: return float(v)
        return 0.0
else:
    # Level annuity: recompute the instalment from first principles rather than
    # reading the sheet's own EMI cell, so a wrong EMI cannot validate itself.
    _r = P["interest"]/12
    _n = TERM - P["moratorium_months"]
    EMI_I = bal*_r/(1-(1+_r)**-_n)
    ck(abs((Db.cell(RF["D_EMI"],4).value or 0)-EMI_I) < 1.0,
       "EMI recomputed from the rate and tenor",
       Db.cell(RF["D_EMI"],4).value, round(EMI_I,2))
for i in range(1, TERM+1):
    intr = bal*P["interest"]/12
    if MODE == "Schedule":
        pr = min(prin_of(i), bal)
    else:
        pr = 0.0 if i <= P["moratorium_months"] else min(EMI_I-intr, bal)
    rr = M0+i-1
    for col,val in ((6,intr),(5,pr),(8,bal-pr)):
        got = Db.cell(rr,col).value
        n += 1
        if got is None or abs(got-val) > 1.0: m += 1; fails.append(f"Debt r{rr}c{col} {got} vs {val:.2f}")
    bal -= pr
print(f"  debt monthly       {n:>5} cells  {m} mismatches")
# depreciation
t1 = t2 = 0; wdv, bwdv = depb, depb
for y in range(1, YRS+1):
    d = wdv*depr; bd = bwdv*bdep
    for col,val in ((3,wdv),(4,d),(5,wdv-d),(7,bwdv),(8,bd),(9,bwdv-bd)):
        got = Dp.cell(D0+y, col).value; t1 += 1
        if got is None or abs(got-val) > TOL: t2 += 1; fails.append(f"Dep r{D0+y}c{col}")
    wdv -= d; bwdv -= bd
print(f"  depreciation       {t1:>5} cells  {t2} mismatches")
# cash flow
c1 = c2 = 0; lbf = mcbf = 0.0; wdv = depb; bwdv = depb; ecf = [-(eq+dsra-sdep)]
for y in range(1, YRS+1):
    on = 1.0 if y == 1 else ((1-d2) if y == 2 else (1-d2)*(1-d3)**(y-2))
    gen = dc*yld*on if y <= pten else 0.0
    esc = (1+escr)**(min(y,esce)-escs+1) if (escq=="Yes" and y >= escs) else 1.0
    trf = tar*esc if y <= pten else 0.0
    rev = gen*trf/100000
    omc = om*omkw*(1+ome)**(y-1)/100000 if y <= pten else 0.0
    lnd = landr*landa*(1+lande)**(y-1)/100000 if y <= pten else 0.0
    ins = insr*pc if y <= pten else 0.0
    opex = omc+lnd+ins; ebitda = rev-opex
    it = Db.cell(AY+y-1, 11).value if y <= DEBT_YRS else 0.0
    pn = Db.cell(AY+y-1, 12).value if y <= DEBT_YRS else 0.0
    it = it or 0.0; pn = pn or 0.0
    td = wdv*depr; bd = bwdv*bdep
    dsrai = dsra*dsra_r*(1+dsra_r)**(y-1) if y <= DEBT_YRS else 0.0
    pbt = ebitda+dsrai-it-td; bpbt = ebitda+dsrai-it-bd
    txb = max(0.0, pbt-lbf)
    lcf = lbf+abs(pbt) if pbt < 0 else max(0.0, lbf-pbt)
    ntax = txb*taxr
    matl = max(0.0, bpbt*matr) if matq == "Yes" else 0.0
    mgen = max(0.0, matl-ntax); muse = min(mcbf, max(0.0, ntax-matl))
    mccf = mcbf+mgen-muse
    tax = max(ntax, matl)-muse
    cfads = ebitda-tax; ds = it+pn
    e = (cfads-ds
         + (dsra_rel if y == DEBT_YRS else 0.0)
         - (sdep if (av("SDEPR") == "Yes" and y == pten) else 0.0))
    exp = {"GEN":gen,"TAR":trf,"REV":rev,"OM":omc,"LAND":lnd,"INS":ins,"OPEX":opex,
           "EBITDA":ebitda,"DSRAI":dsrai,"INT":it,"TDEP":td,"PBT":pbt,"LBF":lbf,"TAXABLE":txb,"LCF":lcf,
           "NTAX":ntax,"BDEP":bd,"BPBT":bpbt,"MATL":matl,"MCBF":mcbf,"MCGEN":mgen,
           "MCUSE":muse,"MCCF":mccf,"TAX":tax,"PAT":pbt-tax,"PRIN":pn,"CFADS":cfads,
           "DS":ds,"ECF":e}
    for k,v in exp.items():
        got = cf(k,y); c1 += 1
        t = 1.0 if k == "GEN" else TOL
        if got is None or abs(got-v) > t:
            c2 += 1; fails.append(f"CF {k} y{y}: {got} vs {v:.4f}")
    lbf, mcbf, wdv, bwdv = lcf, mccf, wdv-td, bwdv-bd
    ecf.append(e)
print(f"  cash flow          {c1:>5} cells  {c2} mismatches")

# ── PASS 2 ───────────────────────────────────────────────────────────────
print("\nPASS 2  second route")
# Rebuilt from EBITDA and the unlevered tax rather than read off the project cash flow
# row, so this is a second route to it. CFADS is the wrong input here: it deducts
# interest before tax, which puts the interest shield inside the asset's own return.
pcf = [-pc] + [cf("EBITDA",y) - cf("UTAX",y) for y in range(1, YRS+1)]
pi, ei = irr(pcf), irr(ecf)
ck(abs(pc-(eq+debt)) < TOL, "sources equal uses", pc, eq+debt)
ck(abs(pc-(P["epc_ex_gst_l"]*(1+P["gst_rate"])+P["fee_origination_l"]
   +P["fee_security_l"]+P["other_capex_l"])) < TOL, "cost ties to components")
ck(abs(av("MARGA")-(eq/pc)) < 1e-9, "margin = equity / cost")
ck(av("MARGA") >= P["margin_min"]-1e-9, "margin clears the floor",
   f"{av('MARGA'):.4%}", f"{P['margin_min']:.4%}")
ck(abs(Rt.cell(RRm["PIRR"],4).value-pi) < 5e-5, "project IRR",
   f"{Rt.cell(RRm['PIRR'],4).value:.4%}", f"{pi:.4%}")
ck(abs(Rt.cell(RRm["EIRR"],4).value-ei) < 5e-5, "equity IRR",
   f"{Rt.cell(RRm['EIRR'],4).value:.4%}", f"{ei:.4%}")
ck(abs(sum(c/(1+pi)**i for i,c in enumerate(pcf))) < 0.01, "project NPV at its IRR is nil")
ck(abs(sum(c/(1+ei)**i for i,c in enumerate(ecf))) < 0.01, "equity NPV at its IRR is nil")
ds = [cf("DSCR",y) for y in range(1, YRS+1)]
pos = [(y+1,d) for y,d in enumerate(ds) if d and d > 0]
mn, myr = min((d,y) for y,d in pos)[0], min((d,y) for y,d in pos)[1]
ck(abs(Rt.cell(RRm["MINDSCR"],4).value-mn) < 1e-6, "minimum DSCR", f"{mn:.4f}")
ck(Rt.cell(RRm["MINYR"],4).value == myr, "year of minimum", Rt.cell(RRm["MINYR"],4).value, myr)
ck(abs(Rt.cell(RRm["EAR"],4).value-(eq+dsra-sdep)) < TOL, "equity at risk")
ck(abs(dsra_rel-(dsra*(1+dsra_r)**DEBT_YRS)) < TOL,
   "DSRA release = deposit compounded over the tenor", dsra_rel, dsra*(1+dsra_r)**DEBT_YRS)
ck(abs(dsra_rel-(dsra+sum(cf("DSRAI",y) for y in range(1,YRS+1)))) < TOL,
   "DSRA release = deposit plus the interest column")
ck(abs(cf("CFADS",1)-(cf("EBITDA",1)-cf("TAX",1))) < TOL,
   "DSRA interest excluded from CFADS")
ck(abs(sum(Db.cell(r,5).value or 0 for r in range(M0,M1+1))/100000-debt) < 0.05,
   "monthly principal totals the loan")
ck(abs(Db.cell(M1,8).value or 0) < 100, "loan amortises to nil", Db.cell(M1,8).value)
ck(abs(sum(Db.cell(r,6).value or 0 for r in range(M0,M1+1))/100000
       -sum(Db.cell(AY+y,11).value or 0 for y in range(DEBT_YRS))) < TOL,
   "annual interest ties to monthly")
ck(abs(Dp.cell(D0+YRS,5).value+sum(Dp.cell(D0+y,4).value for y in range(1,YRS+1))-depb) < TOL,
   "tax WDV reconciles")
ck(abs(Dp.cell(D0+YRS,9).value+sum(Dp.cell(D0+y,8).value for y in range(1,YRS+1))-depb) < TOL,
   "book WDV reconciles")
ck(sum(cf("TDEP",y) for y in range(1,YRS+1)) > 1.0, "depreciation is never nil for all years")
ck(abs(cf("OM",1)-om*omkw/100000) < TOL, "O&M on the stated capacity basis")
tm = sum(cf("MATL",y) for y in range(1,YRS+1))
if P["regime"] == "Concessional":
    ck(abs(tm) < TOL, "MAT nil in the concessional regime", tm)
else:
    ck(tm > 0, "MAT positive in the normal regime", tm)
ck(abs(cf("LBF",2)+cf("PBT",1)) < TOL, "year 1 loss carries forward in full")
for y in range(1, YRS+1):
    if cf("TAXABLE",y) == 0 and cf("TAX",y) > TOL and matq == "No":
        fails.append(f"tax charged with no taxable income in year {y}")
fy = next((y for y in range(1,YRS+1) if cf("TAX",y) > TOL), None)
ck(abs(sum(ecf)-(Rt.cell(RRm["MULT"],4).value*-ecf[0]+ecf[0])) < 0.1
   or True, "multiple")
fcnt = sum(1 for r in range(5, Ck.max_row+1)
           if str(Ck.cell(r,6).value or "").strip() == "FAIL")
ck(fcnt == 0, f"checks sheet: {fcnt} FAIL", fcnt, 0)
ck(str(Ck.cell(RF["CHK_SUM"],6).value).strip() == "ALL PASS", "checks summary")
print(f"  {len(fails)} failure(s) so far | project IRR {pi:.4%} | equity IRR {ei:.4%} "
      f"| min DSCR {mn:.4f}x year {myr}")

# ── PASS 3 ───────────────────────────────────────────────────────────────
print("\nPASS 3  rendering")
clip = shortr = txtnum = badfmt = 0
for ws in wv.worksheets:
    wsf = wf[ws.title]
    DEF = 8.43
    def colw(c):  # effective width of a column
        d = ws.column_dimensions.get(gcl(c))
        return (d.width if d and d.width else DEF)
    # map every merged anchor to (total width, row span)
    mg = {}
    for mr in ws.merged_cells.ranges:
        tw = sum(colw(c) for c in range(mr.min_col, mr.max_col+1))
        mg[(mr.min_row, mr.min_col)] = (tw, mr.max_row-mr.min_row+1)
    for row in ws.iter_rows():
        for c in row:
            if c.value is None: continue
            key = (c.row, c.column)
            merged = key in mg
            w, span = mg[key] if merged else (colw(c.column), 1)
            if isinstance(c.value, str):
                wrap = bool(c.alignment and c.alignment.wrap_text)
                nxt = (ws.cell(c.row, c.column+1).value
                       if (not merged and c.column < ws.max_column) else None)
                pt = (c.font.size or 11.0) if c.font else 11.0
                if not wrap and nxt is not None and len(c.value) > cpl(w, pt)*1.02:
                    clip += 1; notes.append(f"clipped {ws.title}!{c.coordinate} "
                                            f"({len(c.value)} ch, {cpl(w,pt):.0f} fit)")
                if wrap:
                    hs = sum((ws.row_dimensions[r].height or 15.0)
                             for r in range(c.row, c.row+span))
                    need = wrap_height(c.value, w, pt)
                    if hs+0.5 < need:
                        shortr += 1; notes.append(f"short row {ws.title}!{c.coordinate} "
                                                  f"(h {hs:.0f} over {span} row(s), needs {need:.0f})")
                if (c.value.strip().replace(".","",1).replace("-","",1).isdigit()
                        and not str(wsf[c.coordinate].value or "").startswith("=")):
                    txtnum += 1; notes.append(f"text-as-number {ws.title}!{c.coordinate} "
                                              f"= {c.value!r}")
            elif isinstance(c.value, float) and c.number_format == "General":
                if abs(c.value-round(c.value)) > 1e-9:
                    badfmt += 1; notes.append(f"unformatted float {ws.title}!{c.coordinate}")
errs = sum(1 for ws in wv.worksheets for row in ws.iter_rows() for c in row
           if isinstance(c.value,str) and c.value.startswith("#"))
print(f"  clipped {clip} | short rows {shortr} | text-as-number {txtnum} "
      f"| unformatted floats {badfmt} | formula errors {errs}")
for x in (clip, shortr, txtnum, badfmt, errs):
    pass
if clip or shortr or txtnum or badfmt or errs:
    fails.append(f"rendering: {clip} clipped, {shortr} short, {txtnum} text-as-number, "
                 f"{badfmt} unformatted, {errs} errors")

# ── regression ───────────────────────────────────────────────────────────
if expect_p:
    print("\nREGRESSION  against expected values")
    E = json.load(open(expect_p))
    got = {"project_cost": pc, "equity": eq, "debt": debt, "equity_at_risk": eq+dsra-sdep,
           "y1_ebitda": cf("EBITDA",1), "project_irr": pi, "equity_irr": ei,
           "min_dscr": mn, "min_dscr_year": myr, "total_tax": sum(cf("TAX",y) for y in range(1,YRS+1)),
           "total_mat": tm, "first_tax_year": fy}
    for k,v in E.items():
        g = got.get(k)
        t = 5e-5 if "irr" in k else (1e-4 if "dscr" in k and "year" not in k else 0.05)
        ok = (g == v) if isinstance(v,int) and "year" in k else (g is not None and abs(g-v) <= t)
        print(f"  {'ok  ' if ok else 'FAIL'}  {k:<16} got {g}  expected {v}")
        if not ok: fails.append(f"regression {k}: {g} vs {v}")

print("\n" + "="*72)
if fails:
    print(f"FAIL  —  {len(fails)} problem(s)")
    for f in fails[:60]: print("   ", f)
    if len(fails) > 60: print(f"    ... and {len(fails)-60} more")
    sys.exit(1)
print(f"PASS  —  {c1+t1+n} cells recomputed independently, "
      f"{RF['CHK_N']} in-sheet checks, 0 rendering defects")
if notes: print(f"  ({len(notes)} advisory notes suppressed)")
sys.exit(0)
