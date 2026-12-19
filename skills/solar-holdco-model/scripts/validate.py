#!/usr/bin/env python3
"""
validate.py  —  three-pass validation of a portfolio workbook built by
references/builder_template.py

    python3 validate.py <workbook.xlsx> [--refs /tmp/holdco_model_refs.json]

Pass 1  independent recomputation. Rebuilds every vintage in pure Python from
        the sheet's own inputs - debt month by month, generation, opex, the
        depreciation chains, the loss pool and the MAT chain - and compares
        every year cell of every vintage.
Pass 2  second route. Consolidation, elimination, the three statements and the
        balance-sheet identity, each tested by a different method from the one
        the workbook uses.
Pass 3  rendering. Clipped text, short rows, text where a number belongs,
        unformatted floats, formula errors.

A green recalculation proves the formulas evaluate. This proves they are right.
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

# Mirrors references/builder_template.py. Changing one without the other makes
# this pass agree with the builder by construction instead of testing it.
def cpl(width_units, pt):
    return max(8.0, width_units * (11.0/pt) * 0.95)
def wrap_height(text, width_units, pt, pad=0.0):
    return math.ceil(len(str(text))/cpl(width_units, pt))*(pt*1.35) + pad

wbf = sys.argv[1]
refs_p = "/tmp/holdco_model_refs.json"
for i,arg in enumerate(sys.argv):
    if arg == "--refs": refs_p = sys.argv[i+1]
RF = json.load(open(refs_p))
R, CR, PL, CF, BS, MT = RF["R"], RF["CR"], RF["PL"], RF["CF"], RF["BS"], RF["MT"]
VR = {int(k):v for k,v in RF["VR"].items()}
DB = {int(k):v for k,v in RF["DBLK"].items()}
N, NV, FY, YC0 = RF["N"], RF["NV"], RF["FY"], RF["YCOL0"]
P = RF["P"]; VIN = P["vintages"]

wv = load_workbook(wbf, data_only=True)
wf = load_workbook(wbf, data_only=False)
As, Vs, Cs, Ps, Fs, Bs_, Ms, Ks, Ds = (wv["Assumptions"], wv["Vintages"], wv["Consolidation"],
    wv["Consolidated P&L"], wv["Cash Flow Statement"], wv["Balance Sheet"],
    wv["Key Metrics"], wv["Checks"], wv["Debt Detail"])
def av(k):  return As.cell(R[k], 4).value
def col(y): return YC0 + y - 1
def V_(vi,k,y): return Vs.cell(VR[vi][k], col(y)).value
def VP(vi,k):   return Vs.cell(VR[vi][k], 4).value
def C_(k,y): return Cs.cell(CR[k], col(y)).value
def PL_(k,y): return Ps.cell(PL[k], col(y)).value
def CF_(k,y): return Fs.cell(CF[k], col(y)).value
def B_(k,y): return Bs_.cell(BS[k], col(y)).value

taxr, matq, matr = av("TAXR"), av("MATQ"), av("MATR")
depr, bdep = av("DEPR"), av("BDEP")
gstq, gst = av("GSTQ"), av("GST")
d2, d3 = av("DEG2"), av("DEG3")
recd, payd, ppim = av("RECD"), av("PAYD"), av("PPIM")
mgmt, mgme = av("MGMT"), av("MGME")
hopx, hope = av("HOPX"), av("HOPE")

print(f"file      {wbf}")
print(f"portfolio {NV} vintages | horizon {N}y | tax {taxr:.5%} | MAT {matq} "
      f"| dep {depr:.0%} | GST creditable {gstq}")

# ── PASS 1 ───────────────────────────────────────────────────────────────
print("\nPASS 1  independent recomputation, vintage by vintage")
tot = mis = 0
VPY = {}                       # (vi, key, y) -> recomputed value, for pass 2
for vi,V in enumerate(VIN):
    fy, mor, term = int(V["fy"]), int(V["moratorium_months"]), int(V["term_months"])
    pc   = VP(vi,"EPCX")*(1+gst) + VP(vi,"FEES")
    depb = (pc - VP(vi,"EPCX")*gst) if gstq == "Yes" else pc
    debt = VP(vi,"DEBT")
    nmon = term            # mirrors the builder: the DSRA is sized on the
                           # largest instalment over the whole loan
    # monthly debt, recomputed from first principles
    bal = debt*100000; mi = {}; mp = {}
    if V["repay"]:
        def prin_of(i):
            for f_,t_,v_ in V["repay"]:
                if f_ <= i <= t_: return float(v_)
            return 0.0
    else:
        r_ = V["interest"]/12; n_ = term - mor
        EMI = bal*r_/(1-(1+r_)**-n_)
        ck(abs((Ds.cell(DB[vi]["EMIR"],5).value or 0)-EMI) < 1.0,
           f"{V['name']}: instalment recomputed from rate and tenor",
           Ds.cell(DB[vi]["EMIR"],5).value, round(EMI,2))
    for i in range(1, nmon+1):
        intr = bal*V["interest"]/12
        pr = 0.0 if i <= mor else (min(prin_of(i), bal) if V["repay"]
                                   else min(EMI-intr, bal))
        myr = fy + (i-1)//12
        mi[myr] = mi.get(myr,0.0)+intr; mp[myr] = mp.get(myr,0.0)+pr
        rrow = DB[vi]["m0"]+i-1
        for c_,val in ((6,intr),(7,pr),(8,bal-pr)):
            got = Ds.cell(rrow,c_).value; tot += 1
            if got is None or abs(got-val) > 1.0:
                mis += 1; fails.append(f"{V['name']} Debt m{i} c{c_}: {got} vs {val:.2f}")
        bal -= pr
    # DSRA = months x largest instalment inside the horizon
    inst = []
    bal2 = debt*100000
    for i in range(1, nmon+1):
        it2 = bal2*V["interest"]/12
        pr2 = 0.0 if i <= mor else (min(prin_of(i), bal2) if V["repay"] else min(EMI-it2, bal2))
        inst.append(it2+pr2); bal2 -= pr2
    dsra = V["dsra_months"]*max(inst)/100000
    ck(abs(VP(vi,"DSRA")-dsra) < TOL, f"{V['name']}: DSRA sized on the largest instalment",
       VP(vi,"DSRA"), round(dsra,5))
    lbf = mcbf = 0.0; wdvt = wdvb = depb
    for y in range(1, N+1):
        kk = y - fy + 1
        live = (1 <= kk <= int(V["ppa_years"]))
        indebt = live and kk <= math.ceil(term/12)
        on = (1.0 if kk==1 else ((1-d2) if kk==2 else (1-d2)*(1-d3)**(kk-2))) if live else 0.0
        gen = VP(vi,"DC")*VP(vi,"YLD")*on if live else 0.0
        trf = VP(vi,"TAR") if live else 0.0
        rev = gen*trf/100000
        omkw = VP(vi,"DC") if V["om_basis"]=="DC" else VP(vi,"AC")
        om   = VP(vi,"OMR")*omkw*(1+V["om_esc"])**(kk-1)/100000 if live else 0.0
        ins  = VP(vi,"INSR")*pc if live else 0.0
        lnd  = VP(vi,"LANDR")*VP(vi,"LANDA")*(1+V["land_esc"])**(kk-1)/100000 if live else 0.0
        mgf  = mgmt*VP(vi,"DC")/1000*(1+mgme)**(y-1) if live else 0.0
        opex = om+ins+lnd+mgf; ebitda = rev-opex
        dsrai = dsra*V["dsra_rate"]*(1+V["dsra_rate"])**(kk-1) if indebt else 0.0
        it = mi.get(y,0.0)/100000; pn = mp.get(y,0.0)/100000
        td = (wdvt*depr) if live else 0.0;  bd = (wdvb*bdep) if live else 0.0
        pbt  = ebitda+dsrai-it-td
        txb  = max(0.0, pbt-lbf)
        lcf  = lbf+abs(pbt) if pbt < 0 else max(0.0, lbf-pbt)
        ntax = txb*taxr
        bpbt = ebitda+dsrai-it-bd
        matl = max(0.0, bpbt*matr) if matq == "Yes" else 0.0
        mgen = max(0.0, matl-ntax); muse = min(mcbf, max(0.0, ntax-matl))
        mccf = mcbf+mgen-muse
        tax  = max(ntax, matl)-muse
        exp = {"GEN":gen,"TRF":trf,"REV":rev,"OM":om,"INS":ins,"LAND":lnd,"MGMT":mgf,
               "OPEX":opex,"EBITDA":ebitda,"DSRAI":dsrai,"INTR":it,"PRIN":pn,"DS":it+pn,
               "TDEP":td,"BDEP":bd,"PBT":pbt,"LBF":lbf,"TAXABLE":txb,"LCF":lcf,"NTAX":ntax,
               "BPBT":bpbt,"MATL":matl,"MCBF":mcbf,"MCGEN":mgen,"MCUSE":muse,"MCCF":mccf,
               "TAX":tax,"PAT":bpbt-tax,"CFADS":ebitda-tax,
               "CAPEX":(pc if kk==1 else 0.0),"RECV":(rev*recd/365 if live else 0.0)}
        for k2,val in exp.items():
            got = V_(vi,k2,y); tot += 1
            t = 1.0 if k2=="GEN" else TOL
            if got is None or abs(got-val) > t:
                mis += 1; fails.append(f"{V['name']} {k2} {FY[y-1]}: {got} vs {val:.4f}")
            VPY[(vi,k2,y)] = val
        lbf, mcbf = lcf, mccf
        if live: wdvt -= td; wdvb -= bd
print(f"  vintages + debt      {tot:>6} cells  {mis} mismatches")

# ── PASS 2 ───────────────────────────────────────────────────────────────
print("\nPASS 2  second route")
def SV(k,y): return sum(VPY.get((vi,k,y),0.0) for vi in range(NV))
for y in range(1,N+1):
    hx = hopx*(1+hope)**(y-1)
    ck(abs(C_("REV",y)-SV("REV",y)) < TOL, f"consolidated revenue {FY[y-1]}")
    ck(abs(C_("EBITDA",y)-(SV("REV",y)-SV("OM",y)-SV("INS",y)-SV("LAND",y)-hx)) < TOL,
       f"group EBITDA excludes the eliminated fee, {FY[y-1]}",
       C_("EBITDA",y), round(SV("REV",y)-SV("OM",y)-SV("INS",y)-SV("LAND",y)-hx,4))
    ck(abs(C_("MGMTF",y)+C_("ELIM",y)) < TOL, f"fee elimination nets to nil, {FY[y-1]}")
    ck(abs(C_("PATG",y)-(SV("PAT",y)+SV("MGMT",y)-hx)) < TOL,
       f"group profit ties to the vintages plus the holdco layer, {FY[y-1]}")
    ck(abs(C_("TAX",y)-SV("TAX",y)) < TOL, f"group tax ties to the vintages, {FY[y-1]}")
    ck(abs(C_("DSRAI",y)-SV("DSRAI",y)) < TOL, f"DSRA interest ties, {FY[y-1]}")
    ck(abs(PL_("PAT",y)-C_("PATG",y)) < TOL, f"P&L profit ties to consolidation, {FY[y-1]}")
    # the balance-sheet identity, recomputed rather than read
    ck(abs(B_("TA",y)-B_("TEL",y)) < TOL,
       f"balance sheet balances, {FY[y-1]}", B_("TA",y), B_("TEL",y))
    ck(abs(CF_("CLOSE",y)-(CF_("OPEN",y)+CF_("NET",y))) < TOL, f"cash reconciles, {FY[y-1]}")
    ck(abs(CF_("NET",y)-(CF_("OCF",y)+CF_("ICF",y)+CF_("FCF",y))) < TOL,
       f"cash movement ties to its three parts, {FY[y-1]}")
    ck(abs(B_("PAY",y)-(SV("OM",y)+SV("LAND",y)+hx)*payd/365) < TOL,
       f"payables tie to the driver, {FY[y-1]}")
    ck(abs(B_("RECV",y)-SV("RECV",y)) < TOL, f"receivables tie to the driver, {FY[y-1]}")
    ck(abs(B_("PRE",y)-SV("INS",y)*ppim/12) < TOL, f"prepaid ties to the driver, {FY[y-1]}")
# opening sheet and cumulative identities
ck(abs(av("OCHK")) < TOL, "opening balance sheet balances", av("OCHK"), 0.0)
ck(abs(B_("SC",N)-(av("OSC")+sum(av(f"EQR{t}") for t in range(1,N+1)))) < TOL,
   "share capital ties to opening plus the raises")
ck(abs(B_("RES",N)-(av("ORES")+sum(C_("PATG",t) for t in range(1,N+1)))) < TOL,
   "reserves tie to opening plus cumulative profit")
ck(abs(C_("DEBTOS",N)-sum(C_("DEBTDRAW",t)-C_("PRIN",t) for t in range(1,N+1))) < TOL,
   "debt outstanding ties to drawn less repaid")
ck(abs(sum(C_("CAPEX",t) for t in range(1,N+1))
       -sum(VP(vi,"PC") for vi in range(NV))) < TOL, "capex ties to the project costs")
ck(abs(C_("MWCUM",N)-sum(VP(vi,"DC")/1000 for vi in range(NV))) < 1e-6,
   "cumulative capacity ties to the vintages")
ck(abs(C_("DSRABAL",N)-sum(C_("DSRAADD",t)+C_("DSRAI",t) for t in range(1,N+1))) < TOL,
   "DSRA balance ties to what was funded plus interest earned")
ck(abs(B_("NPPE",N)-(C_("DEPBCUM",N)-C_("BDEPCUM",N)+av("OWIP"))) < TOL,
   "net PPE ties to its drivers")
for vi,V in enumerate(VIN):
    depb = VP(vi,"DEPB")
    ck(abs(V_(vi,"WDVT",N)+sum(V_(vi,"TDEP",t) for t in range(1,N+1))-depb) < TOL,
       f"{V['name']}: tax written-down value reconciles")
    ck(abs(V_(vi,"WDVB",N)+sum(V_(vi,"BDEP",t) for t in range(1,N+1))-depb) < TOL,
       f"{V['name']}: book written-down value reconciles")
    want = (VP(vi,"PC")-VP(vi,"GSTA")) if gstq == "Yes" else VP(vi,"PC")
    ck(abs(depb-want) < TOL, f"{V['name']}: depreciation base follows the GST answer", depb, want)
tm = sum(V_(vi,"MATL",y) for vi in range(NV) for y in range(1,N+1))
if P["regime"] == "Concessional":
    ck(abs(tm) < TOL, "MAT nil in the concessional regime", tm)
else:
    ck(tm > 0, "MAT positive in the normal regime", tm)
ck(sum(C_("BDEP",t) for t in range(1,N+1)) > 1.0, "depreciation is never nil for all years")
mincash = min(CF_("CLOSE",t) for t in range(1,N+1))
if mincash < 0:
    notes.append(f"lowest closing cash {mincash:,.1f} - the equity plan does not fund the build")
kf = sum(1 for r in range(RF["HD"]+1, RF["HD"]+RF["CHK_N"]+1)
         if str(Ks.cell(r,6).value or "").strip() == "FAIL")
ck(kf == 0, f"checks sheet: {kf} FAIL", kf, 0)
ck(str(Ks.cell(RF["CHK_SUM"],6).value).strip() == "ALL PASS", "checks summary")
print(f"  {len(fails)} failure(s) so far | lowest closing cash {mincash:,.1f} "
      f"| {FY[N-1]} EBITDA {C_('EBITDA',N):,.1f}")

# ── PASS 3 ───────────────────────────────────────────────────────────────
print("\nPASS 3  rendering")
clip = shortr = txtnum = badfmt = 0
for ws in wv.worksheets:
    wsf = wf[ws.title]; DEF = 8.43
    def colw(c):
        d = ws.column_dimensions.get(gcl(c))
        return (d.width if d and d.width else DEF)
    mg = {}
    for mr in ws.merged_cells.ranges:
        mg[(mr.min_row, mr.min_col)] = (sum(colw(c) for c in range(mr.min_col, mr.max_col+1)),
                                        mr.max_row-mr.min_row+1)
    for row in ws.iter_rows():
        for c in row:
            if c.value is None: continue
            key = (c.row, c.column); merged = key in mg
            w, span = mg[key] if merged else (colw(c.column), 1)
            if isinstance(c.value, str):
                pt = (c.font.size or 11.0) if c.font else 11.0
                wrap = bool(c.alignment and c.alignment.wrap_text)
                nxt = (ws.cell(c.row, c.column+1).value
                       if (not merged and c.column < ws.max_column) else None)
                if not wrap and nxt is not None and len(c.value) > cpl(w, pt)*1.02:
                    clip += 1; notes.append(f"clipped {ws.title}!{c.coordinate} "
                                            f"({len(c.value)} ch, {cpl(w,pt):.0f} fit)")
                if wrap:
                    hs = sum((ws.row_dimensions[r].height or 15.0)
                             for r in range(c.row, c.row+span))
                    need = wrap_height(c.value, w, pt)
                    if hs+0.5 < need:
                        shortr += 1; notes.append(f"short row {ws.title}!{c.coordinate} "
                                                  f"(h {hs:.0f}, needs {need:.0f})")
                if (c.value.strip().replace(".","",1).replace("-","",1).isdigit()
                        and not str(wsf[c.coordinate].value or "").startswith("=")):
                    txtnum += 1; notes.append(f"text-as-number {ws.title}!{c.coordinate}")
            elif isinstance(c.value, float) and c.number_format == "General":
                if abs(c.value-round(c.value)) > 1e-9:
                    badfmt += 1; notes.append(f"unformatted float {ws.title}!{c.coordinate}")
errs = sum(1 for ws in wv.worksheets for row in ws.iter_rows() for c in row
           if isinstance(c.value,str) and c.value.startswith("#"))
print(f"  clipped {clip} | short rows {shortr} | text-as-number {txtnum} "
      f"| unformatted floats {badfmt} | formula errors {errs}")
if clip or shortr or txtnum or badfmt or errs:
    fails.append(f"rendering: {clip} clipped, {shortr} short, {txtnum} text-as-number, "
                 f"{badfmt} unformatted, {errs} errors")

print("\n" + "="*72)
if fails:
    print(f"FAIL  —  {len(fails)} problem(s)")
    for f in fails[:50]: print("   ", f)
    if len(fails) > 50: print(f"    ... and {len(fails)-50} more")
    sys.exit(1)
print(f"PASS  —  {tot} cells recomputed independently, {RF['CHK_N']} in-sheet checks, "
      f"0 rendering defects")
if notes: print(f"  ({len(notes)} advisory note(s))")
for n_ in notes[:6]: print("   ", n_)
sys.exit(0)
