#!/usr/bin/env python3
"""Independent validation of an acquisition price model.

Pass 1  recomputes every year of the asset, operating and cash sheets in pure
        Python from the sheet's own inputs, and the price by a second route.
Pass 2  rendering: clipped text, short rows, unformatted floats, errors.
Pass 3  traceability: every number is a formula, a marked input, or a declared
        structural constant.
Pass 4  provenance: the Sources sheet is the only place a number is typed, every
        sourced figure carries a document, a locator and a class, and every
        declared input is actually referenced by something.
"""
import json, math, sys, datetime as dt, re
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter as gcl

wbf  = sys.argv[1]
refs = sys.argv[2] if len(sys.argv) > 2 else "/tmp/acq_refs.json"
RF = json.load(open(refs))
R,AS,OP,CS,PR,GD = RF["R"],RF["AS"],RF["OP"],RF["CS"],RF["PR"],RF["GD"]
OPI,CSI,LV = RF.get("OPI"),RF.get("CSI"),RF.get("LV")
N, Y0, P = RF["N"], RF["YCOL0"], RF["P"]
fails, notes = [], []
def ck(c, lab, a=None, b=None):
    if c: return True
    fails.append(lab + (f"  [{a} vs {b}]" if a is not None else "")); return False
def cpl(wu, pt): return max(8.0, wu*(11.0/pt)*0.95)

wv = load_workbook(wbf, data_only=True)
wf = load_workbook(wbf, data_only=False)
A,O,C,Pg,G,Rc = (wv["Asset"],wv["Operating"],wv["Cash"],wv["Pricing"],
                 wv["Price grid"],wv["Reconciliation"])
def av(k): return wv["Assumptions"].cell(R[k],4).value
def col(y): return Y0+y-1
print(f"file     {wbf}")
print(f"project  {P['project']} | {len(P['phases'])} phase(s) | horizon {N}y")

# ── PASS 1 ──────────────────────────────────────────────────────────────
print("\nPASS 1  independent recomputation")
gen0, deg, life = av("GENMU"), av("DEG"), av("LIFE")
# the inherited tax base, rebuilt from the vintages rather than read from the sheet
def _wdv_from_vintages(depr_, vd_):
    base_fy = vd_.year + (1 if vd_.month >= 4 else 0) - 1
    tot_ = 0.0
    for ph in P["phases"]:
        cod = dt.date.fromisoformat(ph["cod"])
        fy  = cod.year + (1 if cod.month >= 4 else 0)
        days = (dt.date(fy,3,31) - cod).days
        first = 1.0 if days >= 180 else 0.5
        full  = max(0, base_fy - fy)
        tot_ += ph["dc"]*ph["capex"]*(1-depr_*first)*(1-depr_)**full
    return tot_
tar, tesc = av("TAR"), av("TESC")
omr, trd, land, admin, insp, oesc = (av("OMR"),av("TRD"),av("LAND"),av("ADMIN"),
                                     av("INS"),av("OESC"))
hurd, gear, rate, ten, cov = av("HURD"),av("GEAR"),av("INT"),av("TEN"),av("COV")
taxr, wdv0, depr, ask, lres = av("TAXR"),av("WDV0"),av("DEPR"),av("ASK"),av("LRES")
tot_dc = sum(ph["dc"] for ph in P["phases"])
tot_ac = sum(ph["ac"] for ph in P["phases"])
wdv_ind = _wdv_from_vintages(av("DEPR"), dt.date.fromisoformat(P["valuation_date"]))
ck(abs(av("WDV0") - wdv_ind) < 0.005, "inherited tax base rebuilt from the vintages",
   round(av("WDV0"),4), round(wdv_ind,4))
if P.get("cuf_ac_reported") is not None:
    g_ind = tot_ac*8760*P["cuf_ac_reported"]/1000
    ck(abs(gen0 - g_ind) < 0.005, "generation base rebuilt from the seller's CUF claim",
       round(gen0,4), round(g_ind,4))
rem = [A.cell(ph_row,8).value for ph_row in
       [RF["PH0"]+i for i in range(len(P["phases"]))]]
tot = mis = 0
cap, gens, revs, opxs, ebs, taxs, cfads, dfs = {},{},{},{},{},{},{},{}
LVV = {k:(wv["Improvements"].cell(LV[k]["row"],4).value,
          wv["Improvements"].cell(LV[k]["row"],5).value,
          wv["Improvements"].cell(LV[k]["row"],7).value)
       for k in ("OFFTAKE","YIELD","OPEX","DEBT")} if LV else {}
adm2 = av("ADMIN2") if "ADMIN2" in R else admin
gen_b = tot_ac*8760*P["cuf_ac_reported"]/1000 if P.get("cuf_ac_reported") is not None \
        else P["generation_mu_reported"]
gen_o = tot_dc*8760*P["cuf_dc_target"]/1000
ck(abs(LVV["YIELD"][0]-gen_b) < 0.005, "yield lever, as it runs, is the model's own base",
   LVV["YIELD"][0], round(gen_b,4))
ck(abs(LVV["YIELD"][1]-gen_o) < 0.005, "yield lever, in our hands, derives from the target CUF",
   LVV["YIELD"][1], round(gen_o,4))
cases = [("A", OP, CS, gen_b, LVV["OFFTAKE"][0], LVV["OPEX"][0], admin)]
if OPI: cases.append(("B", OPI, CSI, gen_o, LVV["OFFTAKE"][1],
                      LVV["OPEX"][1], adm2))
pvs = {}
for cname, OPD, CSD, gen_c, tar_c, om_c, adm_c in cases:
  wdv_o = wdv0; lbf = 0.0; pv = 0.0
  for y in range(1,N+1):
    capy = sum(ph["dc"] for i,ph in enumerate(P["phases"]) if y-0.5 <= rem[i])
    degf = (1-deg)**(y-1)
    g = gen_c * capy/tot_dc * degf
    t = tar_c*(1+tesc)**(y-1)
    rev = g*t/10
    om  = om_c*capy/100*(1+oesc)**(y-1)
    tr  = g*trd/10
    la  = land*(1+oesc)**(y-1)
    ad  = adm_c*(1+oesc)**(y-1)
    ins = insp*ask*(1+oesc)**(y-1)
    opx = om+tr+la+ad+ins
    eb  = rev-opx
    dep = wdv_o*depr
    pbt = eb-dep
    taxable = max(0.0, pbt-lbf)
    lcf = lbf+abs(pbt) if pbt < 0 else max(0.0, lbf-pbt)
    tax = taxable*taxr
    cf  = eb-tax
    df  = 1/(1+hurd)**y
    exp = {("Asset",AS["CAPY"]):capy,
           ("Asset",AS["GEN"] if cname=="A" else AS["GENI"]):g,
           ("Operating",OPD["REV"]):rev, ("Operating",OPD["OM"]):om,
           ("Operating",OPD["TRD"]):tr, ("Operating",OPD["LAND"]):la,
           ("Operating",OPD["ADMIN"]):ad, ("Operating",OPD["INSC"]):ins,
           ("Operating",OPD["OPEX"]):opx, ("Operating",OPD["EBITDA"]):eb,
           ("Cash",CSD["WDV0"]):wdv_o, ("Cash",CSD["DEP"]):dep,
           ("Cash",CSD["PBT"]):pbt, ("Cash",CSD["TAXABLE"]):taxable,
           ("Cash",CSD["TAX"]):tax, ("Cash",CSD["CFADS"]):cf,
           ("Cash",CSD["DF"]):df, ("Cash",CSD["PVC"]):cf*df}
    for (sh,rw),val in exp.items():
        got = wv[sh].cell(rw,col(y)).value; tot += 1
        if got is None or abs(got-val) > 0.005:
            mis += 1; fails.append(f"{sh} {cname} row {rw} Y{y}: {got} vs {val:.5f}")
    if cname=="A": cfads[y]=cf; dfs[y]=df
    pv += cf*df
    wdv_o -= dep; lbf = lcf
  pvs[cname] = pv
print(f"  year rows            {tot:>6} cells  {mis} mismatches")

pvc = pvs["A"]
pvl = lres/(1+hurd)**N
ck(abs(Pg.cell(PR["PVC"],4).value - pvc) < 0.01, "present value of cash",
   Pg.cell(PR["PVC"],4).value, round(pvc,4))
ck(abs(Pg.cell(PR["EVU"],4).value - (pvc+pvl)) < 0.01, "unlevered price")
rate_a, rate_b = LVV["DEBT"][0], LVV["DEBT"][1]
k   = rate_a/(1-(1+rate_a)**-ten)
ki  = rate_b/(1-(1+rate_b)**-ten)
ann = (1-(1+hurd)**-ten)/hurd
div, divi = (1-gear)+gear*k*ann, (1-gear)+gear*ki*ann
ten_i = min(N,int(ten))
dmax  = min(cfads[y] for y in range(1,ten_i+1))/cov/k
cfadsB = {y: C.cell(CSI["CFADS"],col(y)).value for y in range(1,N+1)} if CSI else {}
dmaxi = (min(cfadsB[y] for y in range(1,ten_i+1))/cov/ki) if cfadsB else 0.0
evl_g  = (pvc+pvl)/div
evl_c  = (pvc+pvl) + dmax*(1-k*ann)
evl    = min(evl_g, evl_c)
evih_g = (pvs["B"]+pvl)/divi
evih_c = (pvs["B"]+pvl) + dmaxi*(1-ki*ann)
evih   = min(evih_g, evih_c)
ck(abs(Pg.cell(PR["EVSAG"],5).value - evl_g) < 0.01, "standalone at the intended gearing",
   Pg.cell(PR["EVSAG"],5).value, round(evl_g,4))
ck(abs(Pg.cell(PR["EVSAC"],5).value - evl_c) < 0.01, "standalone at the cover-allowed debt",
   Pg.cell(PR["EVSAC"],5).value, round(evl_c,4))
ck(abs(Pg.cell(PR["EVSA"],4).value - evl) < 0.01, "standalone price",
   Pg.cell(PR["EVSA"],4).value, round(evl,4))
ck(abs(Pg.cell(PR["EVIH"],4).value - evih) < 0.01, "in-our-hands price",
   Pg.cell(PR["EVIH"],4).value, round(evih,4))
bind_expect = "GEARING" if dmax >= evl_g*gear else "COVER"
ck(str(Pg.cell(PR["BIND"],4).value).strip() == bind_expect,
   "the sheet names the binding constraint correctly",
   Pg.cell(PR["BIND"],4).value, bind_expect)
ck(abs(Pg.cell(PR["UPLIFT"],4).value - (evih-evl)) < 0.01, "value created")
# the probability-weighted price must sit between the two, never outside
evpw = Pg.cell(PR["EVPW"],4).value
ck(evl - 0.01 <= evpw <= evih + 0.01,
   "the weighted price sits between standalone and in-our-hands", evpw, (evl,evih))
# the defining test: at the levered price, equity earns exactly the hurdle
D = min(evl*gear, dmax); E = evl-D; ds = D*k
fcfe = [cfads[y]-(ds if y <= ten else 0) for y in range(1,N+1)]
fcfe[N-1] += lres
npv = sum(f/(1+hurd)**(i+1) for i,f in enumerate(fcfe))
ck(abs(npv-E) < 0.02, "equity earns exactly the hurdle at the levered price",
   round(npv,4), round(E,4))
ck(abs(Pg.cell(PR["DMAX"],4).value - dmax) < 0.01, "maximum debt on the cover test")
br,bc = GD["BASE"]
ck(abs(G.cell(br,bc).value - evl_g) < 0.01,
   "the grid's base cell equals the gearing-solved price", G.cell(br,bc).value, round(evl_g,4))
# the hurdle sheet must reproduce the pricing sheet in its policy column
HS = RF.get("HS")
if HS:
    j = P["hurdle_sens"].index(P["hurdle"])
    ck(abs(wv["Hurdle"].cell(HS["Standalone"],4+j).value - evl) < 0.01,
       "the hurdle sheet reproduces the standalone price at policy")
    ck(abs(wv["Hurdle"].cell(HS["In our hands"],4+j).value - evih) < 0.01,
       "the hurdle sheet reproduces the in-our-hands price at policy")
kf = sum(1 for r in range(RF["HD"]+1, RF["HD"]+RF["CHK_N"]+1)
         if str(Rc.cell(r,6).value or "").strip() == "FAIL")
ck(kf == 0, f"reconciliation sheet: {kf} FAIL")
print(f"  {len(fails)} failure(s) | standalone {evl:,.2f} | weighted {evpw:,.2f} "
      f"| ceiling {evih:,.2f} | ask {ask:,.1f}")

# ── PASS 2 ──────────────────────────────────────────────────────────────
print("\nPASS 2  rendering")
clip = shortr = badfmt = 0
for ws in wv.worksheets:
    DEF = 8.43
    def colw(c):
        d = ws.column_dimensions.get(gcl(c)); return d.width if d and d.width else DEF
    mg = {}
    for mr in ws.merged_cells.ranges:
        mg[(mr.min_row,mr.min_col)] = (sum(colw(c) for c in range(mr.min_col,mr.max_col+1)),
                                       mr.max_row-mr.min_row+1)
    for row in ws.iter_rows():
        for c in row:
            if c.value is None: continue
            key=(c.row,c.column); merged = key in mg
            w,span = mg[key] if merged else (colw(c.column),1)
            if isinstance(c.value,str):
                pt = (c.font.size or 11.0) if c.font else 11.0
                wrap = bool(c.alignment and c.alignment.wrap_text)
                nxt = (ws.cell(c.row,c.column+1).value
                       if (not merged and c.column < ws.max_column) else None)
                if not wrap and nxt is not None and len(c.value) > cpl(w,pt)*1.02:
                    clip += 1; notes.append(f"clipped {ws.title}!{c.coordinate}")
                if wrap:
                    hs = sum((ws.row_dimensions[rr].height or 15.0)
                             for rr in range(c.row,c.row+span))
                    need = math.ceil(len(c.value)/cpl(w,pt))*(pt*1.35)
                    if hs+0.5 < need:
                        shortr += 1; notes.append(f"short row {ws.title}!{c.coordinate}")
            elif isinstance(c.value,float) and c.number_format == "General":
                if abs(c.value-round(c.value)) > 1e-9:
                    badfmt += 1; notes.append(f"unformatted {ws.title}!{c.coordinate}")
errs = sum(1 for ws in wv.worksheets for row in ws.iter_rows() for c in row
           if isinstance(c.value,str) and c.value.startswith("#"))
print(f"  clipped {clip} | short rows {shortr} | unformatted {badfmt} | errors {errs}")
if clip or shortr or badfmt or errs:
    fails.append(f"rendering: {clip} clipped, {shortr} short, {badfmt} unformatted, {errs} errors")

# ── PASS 3 ──────────────────────────────────────────────────────────────
print("\nPASS 3  traceability")
STRUCT, INPUTS = RF.get("STRUCT",{}), RF.get("INPUTS",{})
nform = ninp = stray = 0; strays = []
def marked(c):
    col_ = c.font.color.rgb if (c.font and c.font.color and c.font.color.rgb) else ""
    fil = c.fill.start_color.rgb if (c.fill and c.fill.start_color) else ""
    return ("0000FF" in str(col_)) or (str(fil) not in ("00000000","FFFFFFFF","None",""))
for ws in wf.worksheets:
    for row in ws.iter_rows():
        for c in row:
            v = c.value
            if isinstance(v,str) and v.startswith("="): nform += 1
            elif isinstance(v,(int,float)) and not isinstance(v,bool):
                if f"{ws.title}!{c.coordinate}" in STRUCT or marked(c): ninp += 1
                else:
                    stray += 1
                    if len(strays) < 10: strays.append(f"{ws.title}!{c.coordinate}={v}")
print(f"  formulas {nform} | inputs and {len(STRUCT)} declared constants {ninp} "
      f"| stray literals {stray}")
if stray: fails.append(f"traceability: {stray} stray literal(s): {', '.join(strays)}")

# ── PASS 4 ──────────────────────────────────────────────────────────────
print("\nPASS 4  provenance")
SRC0, SRC1 = RF["SRC0"], RF["SRC1"]
ws_s, ws_a = wf["Sources"], wf["Assumptions"]
# 4a  every sourced figure carries a value, a class, a document and a locator
blank = badcls = 0
for rr in range(SRC0, SRC1+1):
    val = ws_s.cell(rr,4).value
    cls = ws_s.cell(rr,5).value
    doc = ws_s.cell(rr,6).value
    loc = ws_s.cell(rr,7).value
    rd  = ws_s.cell(rr,8).value
    if val is None or (isinstance(val,str) and val.startswith("=")):
        blank += 1; fails.append(f"Sources row {rr} has no typed value")
    if cls not in ("S","A","P","L"):
        badcls += 1; fails.append(f"Sources row {rr} class {cls!r} not one of S A P L")
    if not doc or not loc or not rd:
        fails.append(f"Sources row {rr} is missing a document, a locator or a read date")
n_src = SRC1-SRC0+1
by_cls = {c: sum(1 for rr in range(SRC0,SRC1+1) if ws_s.cell(rr,5).value==c)
          for c in ("S","A","P","L")}
print(f"  sourced figures      {n_src:>6}  "
      + "  ".join(f"{c}={by_cls[c]}" for c in ("S","A","P","L")))

# 4b  no sheet but Sources may type a number
typed = {}
for ws in wf.worksheets:
    if ws.title == "Sources": continue
    for row in ws.iter_rows():
        for c in row:
            v = c.value
            if isinstance(v,(int,float)) and not isinstance(v,bool):
                typed.setdefault(ws.title,[]).append(f"{c.coordinate}={v}")
n_typed = sum(len(v) for v in typed.values())
print(f"  typed numbers off Sources  {n_typed}")
if n_typed:
    for t_,cs_ in typed.items():
        fails.append(f"typed number(s) on {t_}: {', '.join(cs_[:6])}")

# 4c  every value on Assumptions is a link, and the class column agrees with Sources
nlink = 0
for rr in range(5, RF["ASSUMP_LAST"]+1):
    v = ws_a.cell(rr,4).value
    if v is None: continue
    if not (isinstance(v,str) and v.startswith("=")):
        fails.append(f"Assumptions!D{rr} is typed, not a link")
    else:
        nlink += 1
        if ws_a.cell(rr,5).value not in ("S","A","P","L","C"):
            fails.append(f"Assumptions!E{rr} carries no provenance class")
print(f"  assumption rows, all links {nlink}")

# 4d  no declared input may sit unreferenced. A figure nobody reads is a trap:
#     an investor edits it, nothing moves, and the model looks alive when it is not
alltext = []
for ws in wf.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value,str) and c.value.startswith("="):
                alltext.append((ws.title, c.value))
orphan = []
for rr in range(SRC0, SRC1+1):
    pat = re.compile(rf"(?:^|[^A-Za-z0-9_!]){re.escape('Sources')}!\$?D\$?{rr}(?![0-9])")
    if not any(pat.search(f) for _,f in alltext):
        orphan.append(f"{ws_s.cell(rr,2).value} (row {rr})")
print(f"  unreferenced sourced figures  {len(orphan)}")
if orphan:
    fails.append("sourced but never used: " + "; ".join(orphan[:6]))

print("\n"+"="*70)
if fails:
    print(f"FAIL  —  {len(fails)} problem(s)")
    for f in fails[:25]: print("   ",f)
    sys.exit(1)
print(f"PASS  —  {tot} cells recomputed independently, {RF['CHK_N']} in-sheet checks, "
      f"0 rendering defects, 0 stray literals,\n         {n_src} sourced figures all cited, "
      f"0 numbers typed outside Sources, 0 unreferenced inputs")
if notes: print(f"  ({len(notes)} advisory)")
for n_ in notes[:6]: print("   ",n_)
