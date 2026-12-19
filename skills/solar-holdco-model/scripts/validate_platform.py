#!/usr/bin/env python3
"""
validate_platform.py  —  three-pass validation of a workbook built by
references/platform_builder.py

Pass 1  independent recomputation. Rebuilds every line in pure Python from the
        sheet's own inputs, month by month for debt and year by year for
        everything else, and compares every cell.
Pass 2  second route. Consolidation, the three statements, the balance-sheet
        identity, the exit bridge and the equity return, each by a different
        method from the one the workbook uses.
Pass 3  rendering. Clipped text, short rows, text where a number belongs,
        unformatted floats, formula errors.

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
def cpl(wu, pt): return max(8.0, wu*(11.0/pt)*0.95)
def wrap_height(t, wu, pt, pad=0.0): return math.ceil(len(str(t))/cpl(wu,pt))*(pt*1.35)+pad
def irr(cf, lo=-0.95, hi=10.0):
    def npv(r): return sum(c/(1+r)**i for i,c in enumerate(cf))
    if npv(lo)*npv(hi) > 0: return None
    for _ in range(300):
        m=(lo+hi)/2
        if npv(lo)*npv(m) <= 0: hi=m
        else: lo=m
    return (lo+hi)/2

wbf = sys.argv[1]
refs = "/tmp/platform_model_refs.json"
for i,arg in enumerate(sys.argv):
    if arg == "--refs": refs = sys.argv[i+1]
RF = json.load(open(refs))
R, CR, PL, CF, BS, RT = RF["R"], RF["CR"], RF["PL"], RF["CF"], RF["BS"], RF["RT"]
K  = {int(k):v for k,v in RF["K"].items()}
LRm= {int(k):v for k,v in RF["LR"].items()}
DB = {int(k):v for k,v in RF["DB"].items()}
N, NL, FY, YC0 = RF["N"], RF["NL"], RF["FY"], RF["YCOL0"]
P = RF["P"]; LINES = P["lines"]

wv = load_workbook(wbf, data_only=True)
wf = load_workbook(wbf, data_only=False)
As, Ls, Ds, Cs, Ps, Fs, Bs_, Rs_, Ks, Ts = (wv["Assumptions"], wv["Lines"], wv["Debt"],
    wv["Consolidation"], wv["P&L"], wv["Cash Flow"], wv["Balance Sheet"], wv["Returns"],
    wv["Reconciliation"], wv["Tie-out"])
LRs = wv["Line Returns"]
def av(k): return As.cell(R[k],4).value
def col(y): return YC0+y-1
def LP(i,k): return Ls.cell(K[i][k],4).value
def LY(i,k,y): return Ls.cell(K[i][k],col(y)).value
def C_(k,y): return Cs.cell(CR[k],col(y)).value
def PL_(k,y): return Ps.cell(PL[k],col(y)).value
def CF_(k,y): return Fs.cell(CF[k],col(y)).value
def B_(k,y): return Bs_.cell(BS[k],col(y)).value
def RTv(k): return Rs_.cell(RT[k],4).value

taxr, matq, matr = av("TAXR"), av("MATQ"), av("MATR")
gstq, gst, bdep_pct = av("GSTQ"), av("GST"), av("BDEP")
deg, rate, dsrm, dsrr = av("DEG"), av("INT"), av("DSRM"), av("DSRR")
mgmt, mgme = av("MGMT"), av("MGME")
cpay, cesc, cins = av("CPAY"), av("CESC"), av("CINS")
payd, ppim, wcd, wcr = av("PAYD"), av("PPIM"), av("WCD"), av("WCR")
gapp, ggst = av("GAPP"), av("GGST")
hbuf, exitm = av("HBUF"), av("EXIT")

print(f"file      {wbf}")
print(f"platform  {NL} lines | horizon {N}y | basis {av('BASIS')} | tax {taxr:.5%} "
      f"| MAT {matq} | guarantee {av('GCASE')}")

# ── PASS 1 ───────────────────────────────────────────────────────────────
print("\nPASS 1  independent recomputation, line by line")
tot = mis = 0
V = {}
for i,L in enumerate(LINES):
    kind = L["kind"]
    capx = LP(i,"CAPX"); txna = LP(i,"TXNA")
    gearl = LP(i,"GEARL"); term = int(LP(i,"TERM")); mor = int(Ds.cell(DB[i]["MOR"],7).value) \
            if i in DB else 0
    # a BESS line also capitalises the input tax it cannot recover and the carry on
    # the credit it recovers late, and it uses its own GST rate, not the solar one
    itc = (LP(i,"ITCB")+LP(i,"ITCC")) if kind == "BESS" else 0.0
    base = capx+txna+itc
    pc = base + base*gearl*gapp*term/12*ggst
    debt = pc*gearl; eq = pc-debt
    gst_i = LP(i,"GSTR") if kind == "BESS" else gst
    depb = pc/(1+gst_i) if gstq=="Yes" else pc
    ck(abs(LP(i,"PC")-pc) < TOL, f"{L['short']}: project cost", LP(i,"PC"), round(pc,5))
    ck(abs(LP(i,"DEBT")-debt) < TOL, f"{L['short']}: debt")
    ck(abs(LP(i,"DEPBASE")-depb) < TOL, f"{L['short']}: depreciation base")
    # monthly debt, recomputed
    mi = {}; mp = {}; inst = []
    if i in DB:
        bal = debt; r_ = rate/12; n_ = term-mor
        EMI = bal*r_/(1-(1+r_)**-n_)
        ck(abs((Ds.cell(DB[i]["EMIR"],5).value or 0)-EMI) < 1e-4,
           f"{L['short']}: instalment recomputed from rate and tenor")
        for m in range(1, term+1):
            it = bal*rate/12
            pr = 0.0 if m <= mor else min(EMI-it, bal)
            inst.append(it+pr)
            yr = 1+(m-1)//12
            mi[yr] = mi.get(yr,0.0)+it; mp[yr] = mp.get(yr,0.0)+pr
            rw = DB[i]["m0"]+m-1
            for c_,val in ((6,it),(7,pr),(8,bal-pr)):
                got = Ds.cell(rw,c_).value; tot += 1
                if got is None or abs(got-val) > 1e-4:
                    mis += 1; fails.append(f"{L['short']} debt m{m} c{c_}: {got} vs {val:.5f}")
            bal -= pr
        dsra = 0.0 if int(L.get("dsra_months",-1))==0 else dsrm*max(inst)
    elif "working_capital_cr" in L:
        # unlevered platform: no debt service reserve, but a DISCOM performance
        # security and deviation buffer held on the same restricted-cash basis
        dsra = float(L["working_capital_cr"])
    else:
        dsra = 0.0
    ck(abs(LP(i,"DSRA")-dsra) < TOL, f"{L['short']}: DSRA", LP(i,"DSRA"), round(dsra,5))
    pten = int(LP(i,"PTEN"))
    lbf = mcbf = 0.0; wdvt = wdvb = depb
    for y in range(1,N+1):
        f = LY(i,"OPFRAC",y) or 0.0
        live = f > 0
        indebt = (i in DB) and y <= math.ceil(term/12)
        first = (LY(i,"CAPEX",y) or 0) > 0
        dgf = (1-deg)**(y-1) if kind in ("Solar","Acquired") else 1.0
        if kind in ("Solar","Acquired"):
            mw = LP(i,"MWDC") if live else 0.0
            vol = LP(i,"MWDC")*8760*LP(i,"CUF")*dgf*f/1000 if live else 0.0
            trf = LP(i,"TAR")*(1+LP(i,"TESC"))**(y-1) if live else 0.0
            gross = vol*trf/10
            om  = LP(i,"OMR")*LP(i,"MWDC")/100*(1+LP(i,"OME"))**(y-1)*f if live else 0.0
            oth = LP(i,"OTHD")*(1+LP(i,"OME"))**(y-1)*f if live else 0.0
            chg = 0.0
        elif kind == "BESS":
            mw = LP(i,"MWH") if live else 0.0
            vol = LP(i,"MWH")*LP(i,"CYC")*LP(i,"DOD")*f/1000 if live else 0.0
            # the savings stack, rebuilt from its drivers
            # The clip cannot exceed the power the evening duty sustains across the
            # billed block, and it only earns where the billed peak falls in that
            # window. Both caps are read from the sheet's own inputs.
            dmd = (min(LP(i,"MWH")/LP(i,"CRATE")*1000*LP(i,"SHAVE"),
                       LP(i,"MWH")*LP(i,"DOD")/LP(i,"DHRS")*1000)
                   *LP(i,"DCRG")*12*LP(i,"COINC")/1e7*f) if live else 0.0
            tod = ((LP(i,"MWH")*LP(i,"CYCS")*LP(i,"DOD")
                      *(LP(i,"PKTAR")-LP(i,"SCHG")/LP(i,"RTE"))
                    + LP(i,"MWH")*LP(i,"CYCG")*LP(i,"DOD")
                      *(LP(i,"PKTAR")-LP(i,"NTTAR")/LP(i,"RTE")))
                   *(1-LP(i,"SOCR"))/1e4*f) if live else 0.0
            dsl = LP(i,"DGROSS")-LP(i,"DCHG")
            gross = (((dmd+tod+dsl)*LP(i,"SHARE")*(1+LP(i,"SESC"))**(y-1)
                      + LP(i,"ARB")) if live else 0.0)
            trf = gross*10/vol if (live and vol) else 0.0
            om  = LP(i,"OMAUG")*(1+LP(i,"OME"))**(y-1)*f if live else 0.0
            import math
            augyr = math.ceil(LP(i,"WARR")/LP(i,"CYC"))
            oth = LP(i,"AUGC") if (live and augyr == y) else 0.0
            chg = 0.0
            extra = {"DMDSAV":dmd,"TODSAV":tod}
        else:
            mw = 0.0
            # three streams, each rebuilt from its own driver rather than read back
            esc = (1+LP(i,"RESC"))**(y-1)
            bmw = LP(i,"BFREE")*min(1.0, y/LP(i,"BRAMP"))
            lmw = (LP(i,"NCUST")*LP(i,"AVGLD")*LP(i,"INTPCT")
                   *LP(i,"PARTMX")*min(1.0, y/LP(i,"PRAMP")))
            flexmw = (bmw+lmw)*f if live else 0.0
            vol = ((LP(i,"OAOWN")*min(1.0, y/LP(i,"PRAMP"))
                    + LP(i,"OATHR")*min(1.0, y/LP(i,"OARMP")))*f) if live else 0.0
            trf = 0.0
            flexrev = flexmw*LP(i,"FLXP")/100*esc if live else 0.0
            oarev   = vol*LP(i,"OAFEE")/10*esc if live else 0.0
            camprev = (round(LP(i,"CAMPMX")*min(1.0, y/LP(i,"CRAMP")), 0)
                       *LP(i,"CAMPR")*esc*f) if live else 0.0
            gross = (flexrev+oarev+camprev+LP(i,"P2P")) if live else 0.0
            om  = LP(i,"POPX")*(1+LP(i,"OESC"))**(y-1)*f if live else 0.0
            oth = ((bmw*LP(i,"BSHR")+lmw*LP(i,"LSHR"))*LP(i,"FLXP")/100*esc*f
                   if live else 0.0)
            chg = 0.0
            extra = {"FLEXMW":flexmw,"FLEXREV":flexrev,"OAREV":oarev,"CAMPREV":camprev,
                     "DMDSAV":0.0,"TODSAV":0.0}
        closs = -gross*LP(i,"CLOSS")
        rev = gross+closs
        mgf = mgmt*mw*(1+mgme)**(y-1) if (live and kind!="Platform") else 0.0
        opex = om+oth+chg+mgf
        ebitda = rev-opex
        it = mi.get(y,0.0) if indebt else 0.0
        pn = mp.get(y,0.0) if indebt else 0.0
        td = wdvt*LP(i,"DEPRT") if y <= pten else 0.0
        bd = min(depb*bdep_pct, (depb if y==1 else wdvb)) if y <= pten else 0.0
        pbt = ebitda-it-td
        txb = max(0.0, pbt-lbf)
        lcf = lbf+abs(pbt) if pbt < 0 else max(0.0, lbf-pbt)
        ntax = txb*taxr
        bpbt = ebitda-it-bd
        matl = max(0.0, bpbt*matr) if matq=="Yes" else 0.0
        mgen = max(0.0, matl-ntax); muse = min(mcbf, max(0.0, ntax-matl))
        mccf = mcbf+mgen-muse
        tax = max(ntax, matl)-muse
        exp = {"FLEXMW":0.0,"FLEXREV":0.0,"OAREV":0.0,"CAMPREV":0.0,
               "DMDSAV":0.0,"TODSAV":0.0,
               "MW":mw,"GWH":vol,"TARIFF":trf,"GROSSREV":gross,"COLLLOSS":closs,"REV":rev,
               "OM":om,"OTHDIR":oth,"CHARGE":chg,"MGMT":mgf,"OPEX":opex,"EBITDA":ebitda,
               "INTR":it,"PRIN":pn,"DS":it+pn,"TDEP":td,"BDEP":bd,"PBT":pbt,"LBF":lbf,
               "TAXABLE":txb,"LCF":lcf,"NTAX":ntax,"BPBT":bpbt,"MATL":matl,"MCBF":mcbf,
               "MCGEN":mgen,"MCUSE":muse,"MCCF":mccf,"TAX":tax,"PAT":bpbt-tax,
               "CFADS":ebitda-tax,"CAPEX":(pc if first else 0.0),
               "DEBTDRAW":(debt if first else 0.0),"EQIN":(eq+dsra if first else 0.0),
               "RECV":rev*LP(i,"RECVD")/365,
               "PAYABLE":(om+oth+chg)*payd/365}
        if kind in ("Platform","BESS"): exp.update(extra)
        for k2,val in exp.items():
            got = LY(i,k2,y); tot += 1
            t = 1.0 if k2=="GWH" else TOL
            if got is None or abs(got-val) > t:
                mis += 1; fails.append(f"{L['short']} {k2} {FY[y-1]}: {got} vs {val:.5f}")
            V[(i,k2,y)] = val
        lbf, mcbf = lcf, mccf
        if y <= pten: wdvt -= td; wdvb -= bd
print(f"  lines + debt         {tot:>6} cells  {mis} mismatches")

# ── PASS 2 ───────────────────────────────────────────────────────────────
print("\nPASS 2  second route")
def SV(k,y,kinds=None):
    return sum(V.get((i,k,y),0.0) for i,L in enumerate(LINES)
               if kinds is None or L["kind"] in kinds)
gross_block = sum(LP(i,"CAPX") for i in range(NL))
for y in range(1,N+1):
    cp = cpay*(1+cesc)**(y-1)
    cmt = sum(LP(i,"CAPX") for i in range(NL)
              if any((LY(i,"CAPEX",t) or 0) > 0 for t in range(1,y+1)))
    ci = cins*cmt
    ck(abs(C_("REV",y)-SV("REV",y)) < TOL, f"consolidated revenue {FY[y-1]}")
    ck(abs(C_("CORPPAY",y)-cp) < TOL, f"corporate payroll {FY[y-1]}")
    ck(abs(C_("CORPINS",y)-ci) < TOL, f"corporate insurance {FY[y-1]}", C_("CORPINS",y), round(ci,5))
    eb = SV("REV",y)-SV("OM",y)-SV("OTHDIR",y)-SV("CHARGE",y)-cp-ci
    ck(abs(C_("EBITDA",y)-eb) < TOL, f"group EBITDA excludes the eliminated fee, {FY[y-1]}",
       C_("EBITDA",y), round(eb,5))
    ck(abs(C_("MGMTF",y)+C_("ELIM",y)) < TOL, f"fee elimination nets to nil, {FY[y-1]}")
    ck(abs(C_("TAX",y)-SV("TAX",y)) < TOL, f"group tax ties to the lines, {FY[y-1]}")
    ck(abs(C_("WCINT",y)-wcd*wcr) < TOL, f"working capital interest {FY[y-1]}")
    ck(abs(B_("TA",y)-B_("TEL",y)) < TOL, f"balance sheet balances, {FY[y-1]}",
       B_("TA",y), B_("TEL",y))
    ck(abs(CF_("CLOSE",y)-(CF_("OPEN",y)+CF_("NET",y))) < TOL, f"cash reconciles, {FY[y-1]}")
    ck(abs(CF_("NET",y)-(CF_("OCF",y)+CF_("ICF",y)+CF_("FCF",y)+CF_("DIST",y))) < TOL,
       f"cash movement ties to its parts, {FY[y-1]}")
    ck(CF_("CLOSE",y) >= -TOL, f"cash non-negative, {FY[y-1]}", CF_("CLOSE",y))
    ck(abs(B_("RECV",y)-SV("RECV",y)) < TOL, f"receivables tie to the driver, {FY[y-1]}")
    ck(abs(B_("PRE",y)-ci*ppim/12) < TOL, f"prepaid ties to the driver, {FY[y-1]}")
ck(abs(C_("DEBTOS",N)-sum(C_("DEBTDRAW",t)-C_("PRIN",t) for t in range(1,N+1))) < TOL,
   "debt outstanding ties to drawn less repaid")
ck(abs(sum(C_("CAPEX",t) for t in range(1,N+1))-sum(LP(i,"PC") for i in range(NL))) < TOL,
   "capex ties to the line project costs")
ck(abs(RTv("EQR")-(sum(LP(i,"EQ")+LP(i,"DSRA") for i in range(NL))+hbuf)) < TOL,
   "equity required ties to the line equity, DSRA and buffer")
# exit bridge and equity return, recomputed
ev = exitm*C_("EBITDA",N)
nd = C_("DEBTOS",N)+wcd-B_("CASH",N)
proc = ev-nd+C_("DSRABAL",N)
ck(abs(RTv("EV")-ev) < TOL, "enterprise value", RTv("EV"), round(ev,4))
ck(abs(RTv("PROC")-proc) < TOL, "equity proceeds", RTv("PROC"), round(proc,4))
flow = [-RTv("EQR")] + [CF_("FCFE",y) for y in range(1,N+1)]
flow[N] += proc
ir = irr(flow)
ck(ir is not None and abs(RTv("IRR")-ir) < 5e-5, "equity IRR",
   RTv("IRR"), None if ir is None else round(ir,6))
mom = sum(flow[1:])/-flow[0]
ck(abs(RTv("MOM")-mom) < 1e-4, "money-on-money", RTv("MOM"), round(mom,4))
tm = sum(V.get((i,"MATL",y),0.0) for i in range(NL) for y in range(1,N+1))
if P["regime"] == "Concessional":
    ck(abs(tm) < TOL, "MAT nil in the concessional regime", tm)
gfee = sum(LP(i,"PC")-LP(i,"CAPX")-LP(i,"TXNA")
           - ((LP(i,"ITCB")+LP(i,"ITCC")) if LINES[i]["kind"]=="BESS" else 0.0)
           for i in range(NL))
if P["guarantee_gst_case"] == "Bombay":
    ck(abs(gfee) < TOL, "guarantee GST nil under the base case", gfee)
kf = sum(1 for r in range(RF["HD"]+1, RF["HD"]+RF["CHK_N"]+1)
         if str(Ks.cell(r,6).value or "").strip() == "FAIL")
ck(kf == 0, f"reconciliation sheet: {kf} FAIL", kf, 0)
print(f"  {len(fails)} failure(s) so far | equity IRR {RTv('IRR'):.4%} "
      f"| min DSCR group {RTv('MING'):.3f}x | equity {RTv('EQR'):,.2f}")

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
                if not wrap and nxt is not None and len(c.value) > cpl(w,pt)*1.02:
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

# ── PASS 4 ───────────────────────────────────────────────────────────────
print("\nPASS 4  traceability")
STRUCT = RF.get("STRUCT", {})
ALLOW_SHEET = {"Tie-out", "Reconciliation"}
def _marked(c):
    col = c.font.color.rgb if (c.font and c.font.color and c.font.color.rgb) else ""
    fil = c.fill.start_color.rgb if (c.fill and c.fill.start_color) else ""
    return ("0000FF" in str(col)) or (str(fil) not in ("00000000", "FFFFFFFF", "None", ""))
nform = ninp = stray = 0; strays = []
for ws in wf.worksheets:
    for row in ws.iter_rows():
        for c in row:
            v = c.value
            if isinstance(v, str) and v.startswith("="): nform += 1
            elif isinstance(v, (int, float)) and not isinstance(v, bool):
                if (ws.title in ALLOW_SHEET
                        or f"{ws.title}!{c.coordinate}" in STRUCT or _marked(c)):
                    ninp += 1
                else:
                    stray += 1
                    if len(strays) < 12: strays.append(f"{ws.title}!{c.coordinate}={v}")
print(f"  formulas {nform} | inputs, transcriptions and {len(STRUCT)} declared "
      f"structural constants {ninp} | stray literals {stray}")
if stray:
    fails.append(f"traceability: {stray} typed number(s) that are neither a marked input "
                 f"nor a declared structural constant: {', '.join(strays)}")

print("\n" + "="*72)
if fails:
    print(f"FAIL  —  {len(fails)} problem(s)")
    for f in fails[:40]: print("   ", f)
    if len(fails) > 40: print(f"    ... and {len(fails)-40} more")
    sys.exit(1)
print(f"PASS  —  {tot} cells recomputed independently, {RF['CHK_N']} in-sheet checks, "
      f"{RF['TIE_N']} figures tied, 0 rendering defects, 0 stray literals")
if notes: print(f"  ({len(notes)} advisory note(s))")
for n_ in notes[:8]: print("   ", n_)
sys.exit(0)
