#!/usr/bin/env python3
"""
run_tests.py  —  regression and variant suite for the holdco builder.

    python3 scripts/run_tests.py            # all cases
    python3 scripts/run_tests.py cross-engine

Each case builds a workbook from references/builder_template.py with an
override applied to P, recalculates it, runs scripts/validate.py over it, and
asserts the behaviour that case exists to prove.

The first case is the one that matters: a single-vintage portfolio holding only
SPV Alpha is compared line by line against the standalone solar-model
workbook for the same SPV. Two engines written independently, one answer.
"""
import json, os, subprocess, sys, tempfile, pathlib
from openpyxl import load_workbook

HERE  = pathlib.Path(__file__).resolve().parent.parent
BUILD = HERE/"references"/"builder_template.py"
VALID = HERE/"scripts"/"validate.py"
RECALC = "/mnt/skills/public/xlsx/scripts/recalc.py"
OUT = pathlib.Path(tempfile.mkdtemp(prefix="holdco_tests_"))
STANDALONE = "/mnt/user-data/outputs/UnifiedSolar01_FinancialModel_v1.0.xlsx"
SM_REFS    = "/tmp/us01_sm_refs.json"

def load(path):
    wv = load_workbook(path, data_only=True)
    RF = json.load(open("/tmp/holdco_model_refs.json"))
    return wv, RF
def V_(wv,RF,vi,k,y): return wv["Vintages"].cell(RF["VR"][str(vi)][k], RF["YCOL0"]+y-1).value
def VP(wv,RF,vi,k):   return wv["Vintages"].cell(RF["VR"][str(vi)][k], 4).value
def C_(wv,RF,k,y):    return wv["Consolidation"].cell(RF["CR"][k], RF["YCOL0"]+y-1).value
def B_(wv,RF,k,y):    return wv["Balance Sheet"].cell(RF["BS"][k], RF["YCOL0"]+y-1).value

US01 = json.load(open("/tmp/us01.json"))
def us01_vintage():
    return {"name":"SPV Alpha","cls":"DISCOM","fy":1,
            "dc_kw":US01["dc_kw"],"dc_ac_ratio":US01["dc_ac_ratio"],
            "yield":US01["yield_kwh"],"tariff":US01["tariff"],"ppa_years":US01["ppa_years"],
            "epc_ex_gst_l":US01["epc_ex_gst_l"],
            "fees_l":US01["fee_origination_l"]+US01["fee_security_l"],
            "debt_l":US01["debt_l"],"equity_pct":None,"interest":US01["interest"],
            "term_months":US01["term_months"],"moratorium_months":US01["moratorium_months"],
            "repay":US01["repay_blocks"],
            "dsra_months":US01["dsra_months"],"dsra_rate":US01["dsra_rate"],
            "om_rate":US01["om_rate"],"om_basis":US01["om_basis"],"om_esc":US01["om_esc"],
            "ins_rate":US01["ins_rate"],"land_acres":US01["land_acres"],
            "land_rate":US01["land_rate"],"land_esc":US01["land_esc"],"note":"cross-engine case"}

def a_cross(wv, RF, rep):
    """Compare the portfolio engine against the standalone solar-model engine."""
    sw = load_workbook(STANDALONE, data_only=True)
    SR = json.load(open(SM_REFS))
    def S_(k,y): return sw["Cash Flow"].cell(SR["Y0"]+y, SR["CIDX"][k]).value
    rep("project cost", VP(wv,RF,0,"PC"), sw["Assumptions"].cell(SR["R"]["PC"],4).value, 1e-6)
    rep("term loan",    VP(wv,RF,0,"DEBT"), sw["Assumptions"].cell(SR["R"]["DEBT"],4).value, 1e-6)
    rep("DSRA",         VP(wv,RF,0,"DSRA"), sw["Debt"]["M" +
        SR["DSRA_CELL"].split("$")[-1]].value, 1e-4)
    pairs = [("GEN","GEN"),("REV","REV"),("OM","OM"),("INS","INS"),("LAND","LAND"),
             ("EBITDA","EBITDA"),("DSRAI","DSRAI"),("INTR","INT"),("PRIN","PRIN"),
             ("TDEP","TDEP"),("BDEP","BDEP"),("PBT","PBT"),("LBF","LBF"),
             ("TAXABLE","TAXABLE"),("LCF","LCF"),("NTAX","NTAX"),("MATL","MATL"),
             ("TAX","TAX"),("CFADS","CFADS"),("DS","DS"),("DSCR","DSCR")]
    bad = 0
    for y in range(1, RF["N"]+1):
        for hk, sk in pairs:
            g, w = V_(wv,RF,0,hk,y), S_(sk,y)
            t = 1.0 if hk == "GEN" else 0.01
            if g is None or w is None or abs(g-w) > t:
                bad += 1
                if bad <= 6: rep(f"{hk} year {y}", g, w, t)
    rep("every line of every year agrees with the standalone engine", bad, 0)

def a_normal(wv, RF, rep):
    rep("tax rate", wv["Assumptions"].cell(RF["R"]["TAXR"],4).value, 0.26, 1e-9)
    rep("MAT applies", wv["Assumptions"].cell(RF["R"]["MATQ"],4).value, "Yes")
    tm  = sum(V_(wv,RF,vi,"MATL",y) for vi in range(RF["NV"]) for y in range(1,RF["N"]+1))
    gen = sum(V_(wv,RF,vi,"MCGEN",y) for vi in range(RF["NV"]) for y in range(1,RF["N"]+1))
    rep("MAT charged somewhere", tm > 0, True)
    rep("MAT credit generated", gen > 0, True)

def a_noad(wv, RF, rep):
    rep("depreciation rate", wv["Assumptions"].cell(RF["R"]["DEPR"],4).value, 0.20, 1e-9)
    d = [V_(wv,RF,0,"TDEP",y) for y in range(1,RF["N"]+1)]
    rep("depreciation nil in no operating year", min(d) > 0, True)
    rep("year 1 at the normal rate", d[0], VP(wv,RF,0,"DEPB")*0.20, 0.01)

def a_gst(wv, RF, rep):
    rep("GST creditable", wv["Assumptions"].cell(RF["R"]["GSTQ"],4).value, "Yes")
    rep("depreciation base excludes the tax",
        VP(wv,RF,0,"DEPB"), VP(wv,RF,0,"PC")-VP(wv,RF,0,"GSTA"), 0.01)
    rep("GST carried as an asset", C_(wv,RF,"GSTCR",RF["N"]) > 0, True)
    rep("balance sheet still balances",
        abs(B_(wv,RF,"TA",RF["N"])-B_(wv,RF,"TEL",RF["N"])) < 0.01, True)

def a_annuity(wv, RF, rep):
    rep("balance sheet balances", abs(B_(wv,RF,"CHK",RF["N"])) < 0.01, True)
    ds = [V_(wv,RF,0,"DS",y) for y in range(2,RF["N"]+1)]
    rep("debt service is level once amortising", max(ds)-min(ds) < 0.5, True)

def a_stress(wv, RF, rep):
    for y in range(1, RF["N"]+1):
        if abs(B_(wv,RF,"CHK",y)) > 0.01:
            rep(f"balance sheet balances, year {y}", B_(wv,RF,"CHK",y), 0.0); return
    rep("balance sheet balances on every year under stressed drivers", True, True)
    rep("payables moved with the driver", B_(wv,RF,"PAY",RF["N"]) > 0, True)
    rep("receivables moved with the driver", B_(wv,RF,"RECV",RF["N"]) > 0, True)

SOLO = dict(vintages=[us01_vintage()], mgmt_fee_per_mw_l=0.0, holdco_opex_y1_l=0.0,
            equity_raises_l=[300,0,0,0,0,0,0])
CASES = {
 "cross-engine": (dict(SOLO, outfile=str(OUT/"cross.xlsx")), a_cross,
   "SPV Alpha alone, measured against the standalone solar-model workbook"),
 "normal-regime": (dict(regime="Normal", outfile=str(OUT/"normal.xlsx")), a_normal,
   "Normal regime: 26% rate, MAT applies, credit generated"),
 "no-accel-dep": (dict(ad_claimed="No", outfile=str(OUT/"noad.xlsx")), a_noad,
   "Accelerated depreciation surrendered: 20% written-down value, never nil"),
 "gst-creditable": (dict(gst_creditable="Yes", outfile=str(OUT/"gst.xlsx")), a_gst,
   "GST creditable: base excludes the tax, which is carried as an asset instead"),
 "annuity-only": (dict(SOLO, vintages=[dict(us01_vintage(), repay=[])],
                       outfile=str(OUT/"annuity.xlsx")), a_annuity,
   "No lender schedule: level instalment after the moratorium"),
 "wc-stress": (dict(receivable_days=120, payable_days=90, prepaid_insurance_months=12,
                    holdco_opex_y1_l=250.0, holdco_opex_esc=0.20,
                    outfile=str(OUT/"stress.xlsx")), a_stress,
   "Working capital and holdco cost moved hard: the balance sheet must still tie"),
}

def run(name):
    ov, assertion, desc = CASES[name]
    print(f"\n{'='*74}\nCASE  {name}\n      {desc}\n{'='*74}")
    ovp = OUT/f"{name}.json"; ovp.write_text(json.dumps(ov))
    env = dict(os.environ, HOLDCO_MODEL_OVERRIDE=str(ovp))
    b = subprocess.run([sys.executable,"-I",str(BUILD)],cwd=BUILD.parent,
                       env=env,capture_output=True,text=True)
    if b.returncode:
        print("BUILD FAILED\n"+b.stdout[-1500:]+b.stderr[-1500:]); return False
    out = ov["outfile"]
    print("  build   "+b.stdout.strip().replace("\n","\n  "))
    rc = subprocess.run([sys.executable,RECALC,out,"400"],capture_output=True,text=True)
    j = json.loads(rc.stdout)
    print(f"  recalc  {j.get('status')} | {j.get('total_formulas')} formulas "
          f"| {j.get('total_errors')} errors")
    if j.get("status") != "success" or j.get("total_errors"):
        print("  "+rc.stdout[:1200]); return False
    v = subprocess.run([sys.executable,"-I",str(VALID),out],capture_output=True,text=True)
    print("  "+"\n  ".join([l for l in v.stdout.split("\n") if l.strip()][-10:]))
    ok = v.returncode == 0
    wv, RF = load(out); bad = []
    def rep(label, got, want, tol=0.0):
        if isinstance(want,bool) or isinstance(got,bool) or isinstance(want,str):
            good = (got == want)
        elif got is None: good = False
        elif tol: good = abs(got-want) <= tol
        else: good = (got == want) if isinstance(want,int) else abs(got-want) <= 0.01
        print(f"    {'ok  ' if good else 'FAIL'}  {label:<52} {got}"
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
