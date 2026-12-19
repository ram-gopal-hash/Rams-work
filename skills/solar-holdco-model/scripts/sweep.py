#!/usr/bin/env python3
"""Re-run every sensitivity the deck and the plan publish, against this model.

The sensitivity table and the tornado are solver outputs, so they go stale the
moment any assumption moves and nothing in the workbook will tell you. Run this
after any change that moves a return, then restate.py picks the results up.

    python3 sweep.py            # writes /tmp/sweep_all.json and /tmp/scen.json

A full pass is about twenty builds and runs in roughly ninety seconds. Measure
before you decide it is too slow to bother with: the first estimate made of this
job was forty minutes, and it was wrong by a factor of twenty-five.
"""
import json, os, subprocess, sys, tempfile
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "..", "references", "platform_builder.py")
OUT = "/tmp/sweep_model.xlsx"
RECALC = "/mnt/skills/public/xlsx/scripts/recalc.py"

# Base values every variant is expressed against. Keep these in step with the
# line definitions in the builder: a wrong base here produced a capex scenario
# that disagreed with the published one by Rs 3 Cr of equity.
TARIFF = {0: 5.25, 1: 4.35, 2: 3.10, 3: 4.00}
CAPEX  = {0: 4.00, 1: 3.60, 2: 3.20, 3: 3.80}
BESS_E, BESS_P = 1.589, 1.122

def lp(d): return {"lines_patch": {str(k): v for k, v in d.items()}}

def run(ov):
    fd, p = tempfile.mkstemp(suffix=".json"); os.close(fd)
    json.dump(ov, open(p, "w"))
    env = dict(os.environ, PLATFORM_MODEL_OVERRIDE=p,
               PLATFORM_MODEL_OUT=OUT, PLATFORM_MODEL_OVERWRITE="1")
    subprocess.run([sys.executable, "-I", BUILD], env=env, check=True,
                   capture_output=True)
    subprocess.run([sys.executable, RECALC, OUT, "300"], check=True,
                   capture_output=True)
    R = load_workbook(OUT, data_only=True)["Returns"]; g = {}
    for r in range(1, R.max_row + 1):
        lb = R.cell(r, 2).value
        if not isinstance(lb, str): continue
        s = lb.strip().lower()
        for key, lab in (("irr", "equity irr"), ("mom", "money-on-money"),
                         ("eq", "equity required"),
                         ("ming", "minimum dscr, group"),
                         ("mins", "minimum dscr, aggregate")):
            if s.startswith(lab):
                for c in range(3, 16):
                    x = R.cell(r, c).value
                    if isinstance(x, (int, float)): g.setdefault(key, x); break
    os.unlink(p)
    missing = {"irr", "mom", "eq", "ming", "mins"} - set(g)
    if missing: raise SystemExit(f"Returns sheet gave no {sorted(missing)}")
    return g

# ── the plan's sensitivity table, one variable at a time ─────────────────
SWEEP = {
 "C&I tariff Rs 4.50":   lp({0: {"tariff": 4.50}}),
 "C&I tariff Rs 5.50":   lp({0: {"tariff": 5.50}}),
 "Open access Rs 3.75":  lp({1: {"tariff": 3.75}}),
 "Open access Rs 4.60":  lp({1: {"tariff": 4.60}}),
 "DISCOM tariff Rs 2.50":lp({2: {"tariff": 2.50}}),
 "DISCOM tariff Rs 3.30":lp({2: {"tariff": 3.30}}),
 "Interest 8.75%":       {"interest": 0.0875},
 "Interest 10.75%":      {"interest": 0.1075},
 "Gearing 60%":          {"gearing": 0.60},
 "Gearing 75%":          {"gearing": 0.75},
 "Tax depreciation 5.28% SLM": {"dep_tax_solar": 0.0528, "dep_tax_bess": 0.0528,
                                "dep_tax_sw": 0.0528},
 "Exit 7.0x":            {"exit_multiple": 7.00},
 "Exit 11.0x":           {"exit_multiple": 11.00},
 "Diesel runtime 150 h, urban sites": lp({4: {"genset_hours": 150}}),
 "Diesel runtime 1500 h, weak grid":  lp({4: {"genset_hours": 1500}}),
 # charts.py looks this one up by name for the tornado
 "No diesel: tariff savings only":    lp({4: {"genset_hours": 0}}),
}
# ── the stacked cases the tornado and plan section 14 report ─────────────
_cx10 = {i: {"capex_cr_per_mw": round(c * 1.10, 4)} for i, c in CAPEX.items()}
_cx10[4] = {"capex_cr_per_mwh": round(BESS_E * 1.10, 4),
            "capex_cr_per_mw":  round(BESS_P * 1.10, 4)}
SCEN = {
 "Base": {},
 "Tariff down 10%":     lp({i: {"tariff": round(t * 0.9, 4)} for i, t in TARIFF.items()}),
 "Generation down 10%": lp({i: {"cuf": round(c, 5)} for i, c in
                            ((0, 0.175*0.9), (1, 0.21*0.9), (2, 0.20*0.9), (3, 0.19*0.9))}),
 "Capex up 10%":        lp(_cx10),
 "Rate up 200bp":       {"interest": 0.115},
 # plan section 14, word for word: C&I at Rs 4.75, open access at Rs 4.00,
 # DISCOM at Rs 2.80, a storage host with no diesel, debt at 10.25%,
 # capex 5% over budget, and an 8.0x exit.
 "Plan downside": {**lp({0: {"tariff": 4.75, "capex_cr_per_mw": round(CAPEX[0]*1.05, 4)},
                         1: {"tariff": 4.00, "capex_cr_per_mw": round(CAPEX[1]*1.05, 4)},
                         2: {"tariff": 2.80, "capex_cr_per_mw": round(CAPEX[2]*1.05, 4)},
                         3: {"capex_cr_per_mw": round(CAPEX[3]*1.05, 4)},
                         4: {"genset_hours": 0,
                             "capex_cr_per_mwh": round(BESS_E*1.05, 4),
                             "capex_cr_per_mw":  round(BESS_P*1.05, 4)}}),
                   "interest": 0.1025, "exit_multiple": 8.00},
}
if __name__ == "__main__":
    sw = {k: run(v) for k, v in SWEEP.items()}
    sc = {k: run(v) for k, v in SCEN.items()}
    json.dump(sw, open("/tmp/sweep_all.json", "w"), indent=1)
    json.dump({"scen": sc, "base_irr": sc["Base"]["irr"],
               "base_dscr": sc["Base"]["ming"]}, open("/tmp/scen.json", "w"), indent=1)
    for t, d in (("sweep", sw), ("scenarios", sc)):
        print(f"\n{t}")
        for k, v in d.items():
            print(f"  {k:36s} irr {v['irr']:7.4%}  dscr {v['ming']:.3f}x  "
                  f"eq {v['eq']:7.2f}")
    print("\nwritten: /tmp/sweep_all.json and /tmp/scen.json")
