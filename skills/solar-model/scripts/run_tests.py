#!/usr/bin/env python3
"""
run_tests.py  —  regression and variant suite for the solar-model builder.

    python3 scripts/run_tests.py            # all cases
    python3 scripts/run_tests.py regression # one case

Each case builds a workbook from references/builder_template.py with an
override applied to P, recalculates it, runs scripts/validate.py over it, and
then asserts the behaviour that case exists to prove. The regression case
must reproduce the SPV Beta model figure for figure.
"""
import json, os, subprocess, sys, tempfile, pathlib
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter as gcl

HERE = pathlib.Path(__file__).resolve().parent.parent
BUILD = HERE/"references"/"builder_template.py"
VALID = HERE/"scripts"/"validate.py"
RECALC = "/mnt/skills/public/xlsx/scripts/recalc.py"
OUT = pathlib.Path(tempfile.mkdtemp(prefix="solar_model_tests_"))

def read(path):
    wv = load_workbook(path, data_only=True)
    RF = json.load(open("/tmp/solar_model_refs.json"))
    return wv, RF
def av(wv, RF, k): return wv["Assumptions"].cell(RF["R"][k], 4).value
def cf(wv, RF, k, y): return wv["Cash Flow"].cell(RF["Y0"]+y, RF["CIDX"][k]).value
def rt(wv, RF, k): return wv["Returns"].cell(RF["RR"][k], 4).value

# ── assertions, one function per case ────────────────────────────────────
def a_regression(wv, RF, rep):
    rep("project cost", av(wv,RF,"PC"), 759.24879)
    rep("equity IRR",   rt(wv,RF,"EIRR"), 0.157809, 5e-5)
    # Rebaselined December 2026, when the project return stopped reusing CFADS and
    # took its own tax struck without an interest deduction. The old 12.6851% carried
    # the interest tax shield inside a figure labelled unlevered; 11.9650% does not.
    rep("project IRR",  rt(wv,RF,"PIRR"), 0.119650, 5e-5)
    rep("min DSCR",     rt(wv,RF,"MINDSCR"), 1.119472, 1e-5)
    rep("year of min",  rt(wv,RF,"MINYR"), 11)
    rep("year 1 EBITDA",cf(wv,RF,"EBITDA",1), 112.8977, 1e-3)
    rep("MAT total",    sum(cf(wv,RF,"MATL",y) for y in range(1,26)), 0.0)

def a_normal(wv, RF, rep):
    rep("tax rate", av(wv,RF,"TAXR"), 0.26)
    rep("MAT applies", av(wv,RF,"MATQ"), "Yes")
    tm = sum(cf(wv,RF,"MATL",y) for y in range(1,26))
    rep("MAT charged in some year", tm > 0, True)
    gen = sum(cf(wv,RF,"MCGEN",y) for y in range(1,26))
    use = sum(cf(wv,RF,"MCUSE",y) for y in range(1,26))
    rep("MAT credit generated", gen > 0, True)
    rep("MAT credit utilised, not stranded", use > 0, True)
    rep("credit utilised never exceeds generated", use <= gen+0.01, True)
    for y in range(1,26):
        t = cf(wv,RF,"TAX",y); n = cf(wv,RF,"NTAX",y); m = cf(wv,RF,"MATL",y)
        u = cf(wv,RF,"MCUSE",y)
        if abs(t-(max(n,m)-u)) > 0.01:
            rep(f"tax = max(normal,MAT) less credit, year {y}", t, max(n,m)-u); return
    rep("tax = max(normal,MAT) less credit, all years", True, True)

def a_noad(wv, RF, rep):
    rep("depreciation rate", av(wv,RF,"DEPR"), 0.20)
    d = [cf(wv,RF,"TDEP",y) for y in range(1,26)]
    rep("depreciation nil in no year", min(d) > 0, True)
    rep("year 1 depreciation", d[0], av(wv,RF,"DEPB")*0.20, 0.01)
    rep("cumulative depreciation under the base", sum(d) < av(wv,RF,"DEPB"), True)

def a_gst(wv, RF, rep):
    rep("GST creditable", av(wv,RF,"GSTQ"), "Yes")
    rep("depreciation base excludes GST",
        av(wv,RF,"DEPB"), av(wv,RF,"PC")-av(wv,RF,"GSTA"), 0.01)
    rep("base below project cost", av(wv,RF,"DEPB") < av(wv,RF,"PC"), True)

def a_annuity(wv, RF, rep):
    Db = wv["Debt"]; M0, M1 = RF["M0"], RF["M1"]
    pr = [Db.cell(r,5).value or 0 for r in range(M0,M1+1)]
    mor = 6
    rep("no principal in the moratorium", max(pr[:mor]), 0.0)
    pay = [(Db.cell(r,5).value or 0)+(Db.cell(r,6).value or 0)
           for r in range(M0+mor, M1+1)]
    rep("instalment is level", max(pay[:-1])-min(pay[:-1]) < 1.0, True)
    rep("amortises to nil", abs(Db.cell(M1,8).value or 0) < 100, True)
    rep("principal totals the loan", sum(pr)/100000, av(wv,RF,"DEBT"), 0.05)

def a_rooftop(wv, RF, rep):
    pc, debt, eq = av(wv,RF,"PC"), av(wv,RF,"DEBT"), av(wv,RF,"EQ")
    rep("debt set by gearing", debt, pc*0.70, 0.01)
    rep("equity is the balance", eq, pc-debt, 0.01)
    rep("margin equals the stated share", av(wv,RF,"MARGA"), 0.30, 1e-6)
    rep("sources equal uses", eq+debt, pc, 0.01)
    rep("equity IRR is finite", 0 < rt(wv,RF,"EIRR") < 1.0, True)

CASES = {
 "regression": ({}, a_regression,
   "SPV Beta exactly as validated on 17 December 2026"),
 "normal-regime": ({"regime":"Normal","outfile":str(OUT/"normal.xlsx")}, a_normal,
   "Normal regime: 26% rate, MAT applies, credit generated and used"),
 "no-accel-dep": ({"ad_claimed":"No","outfile":str(OUT/"noad.xlsx")}, a_noad,
   "Accelerated depreciation surrendered: 20% WDV, never nil"),
 "gst-creditable": ({"gst_creditable":"Yes","outfile":str(OUT/"gst.xlsx")}, a_gst,
   "GST creditable: depreciation base excludes the tax"),
 "level-annuity": ({"repay_blocks":[], "outfile":str(OUT/"annuity.xlsx")}, a_annuity,
   "No lender schedule: level EMI after the moratorium"),
 "rooftop-ci": ({"spv":"Test Rooftop SPV Private Limited","project_type":"Rooftop",
   "offtaker":"C&I client","offtaker_type":"C&I","scheme":"RESCO OPEX",
   "site":"Test site","dc_kw":500,"dc_ac_ratio":1.25,"yield_kwh":1450,
   "tariff":5.60,"tariff_esc":"Yes","esc_rate":0.03,"esc_start":2,"esc_end":25,
   "ppa_years":20,"epc_ex_gst_l":175.0,"fee_origination_l":1.3125,
   "fee_security_l":0.25,"debt_l":None,"equity_pct":0.30,"margin_min":0.25,
   "interest":0.1050,"term_months":84,"moratorium_months":3,"repay_blocks":[],
   "land_acres":0.0,"land_rate":0,"om_rate":900,"om_basis":"DC",
   "security_deposit_l":5.0,"return_deposit":"Yes","dsra_months":2,
   "outfile":str(OUT/"rooftop.xlsx")}, a_rooftop,
   "Rooftop C&I: gearing-driven debt, escalating tariff, 20-year PPA, 500 kW"),
}

def run(name):
    ov, assertion, desc = CASES[name]
    print(f"\n{'='*74}\nCASE  {name}\n      {desc}\n{'='*74}")
    ovp = OUT/f"{name}.json"; ovp.write_text(json.dumps(ov))
    env = dict(os.environ, SOLAR_MODEL_OVERRIDE=str(ovp))
    b = subprocess.run([sys.executable,"-I",str(BUILD)],cwd=BUILD.parent,
                       env=env,capture_output=True,text=True)
    if b.returncode:
        print("BUILD FAILED\n"+b.stdout[-2000:]+b.stderr[-2000:]); return False
    out = ov.get("outfile") or json.load(open("/tmp/solar_model_refs.json"))["outfile"]
    print("  build   "+b.stdout.strip().replace("\n","\n  "))
    rc = subprocess.run([sys.executable,RECALC,out,"240"],capture_output=True,text=True)
    j = json.loads(rc.stdout)
    print(f"  recalc  {j.get('status')} | {j.get('total_formulas')} formulas "
          f"| {j.get('total_errors')} errors")
    if j.get("status") != "success" or j.get("total_errors"):
        print("  "+rc.stdout[:1500]); return False
    v = subprocess.run([sys.executable,"-I",str(VALID),out],capture_output=True,text=True)
    tail = [l for l in v.stdout.split("\n") if l.strip()][-14:]
    print("  "+"\n  ".join(tail))
    ok = v.returncode == 0
    wv, RF = read(out)
    bad = []
    def rep(label, got, want, tol=0.0):
        if isinstance(want, bool) or isinstance(got, bool) or isinstance(want, str):
            good = (got == want)
        elif got is None:
            good = False
        elif tol:
            good = abs(got-want) <= tol
        else:
            good = abs(got-want) <= 0.01 if isinstance(want,float) else got == want
        print(f"    {'ok  ' if good else 'FAIL'}  {label:<48} {got}"
              + ("" if good else f"  expected {want}"))
        if not good: bad.append(label)
    print("  case assertions")
    assertion(wv, RF, rep)
    return ok and not bad

if __name__ == "__main__":
    names = sys.argv[1:] or list(CASES)
    res = {n: run(n) for n in names}
    print(f"\n{'='*74}")
    for n,v in res.items(): print(f"  {'PASS' if v else 'FAIL'}  {n}")
    print(f"  artefacts in {OUT}")
    sys.exit(0 if all(res.values()) else 1)
