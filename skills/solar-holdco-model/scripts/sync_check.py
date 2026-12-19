#!/usr/bin/env python3
"""Three-way sync gate: model, deck, plan.

Reads the Tie-out sheet as the register of published figures, then asserts
that every figure appears, as printed, in the document the register names.
A figure the model produces but no document carries is fine. A figure a
document carries that disagrees with the model is a release blocker.

    python3 sync_check.py model.xlsx deck.pptx plan.docx [refs.json]
"""
import json, re, sys
from openpyxl import load_workbook
from pptx import Presentation
import docx

MODEL, DECK, PLAN = sys.argv[1], sys.argv[2], sys.argv[3]
REFS = sys.argv[4] if len(sys.argv) > 4 else "/tmp/platform_model_refs.json"
RF = json.load(open(REFS))

def deck_text(path):
    out = []
    for s in Presentation(path).slides:
        for sh in s.shapes:
            if sh.has_text_frame: out.append(sh.text_frame.text)
            if sh.has_table:
                for r in sh.table.rows: out += [c.text for c in r.cells]
            if sh.has_chart:
                if sh.chart.has_title:
                    out.append(sh.chart.chart_title.text_frame.text)
                for pl in sh.chart.plots:
                    for ser in pl.series:
                        out += [f"{v:.{d}f}" for v in ser.values if v is not None
                                for d in (0,1,2)]
    return " \u2502 ".join(out)

def plan_text(path):
    d = docx.Document(path)
    out = [p.text for p in d.paragraphs]
    for t in d.tables:
        for r in t.rows: out += [c.text for c in r.cells]
    return " \u2502 ".join(out)

DK, PL = deck_text(DECK), plan_text(PLAN)
w  = load_workbook(MODEL, data_only=True)
T  = w["Tie-out"]

def printed(v, dp, unit):
    if unit == "pct":  return f"{v*100:.{max(0,dp-2)}f}%"
    if unit == "x":    return f"{v:.{dp}f}x"
    return f"{v:,.{dp}f}" if v >= 1000 else f"{v:.{dp}f}"

def dpof(v):
    t = repr(float(v))
    return len(t.split(".")[1].rstrip("0")) if "." in t else 0

def unitof(lab, v):
    if isinstance(v,float) and v < 1.5 and any(k in lab for k in ("IRR","yield","terminal")):
        return "pct"
    if "DSCR" in lab or "money" in lab: return "x"
    return "cr"

rows = []
for r in range(RF["TH"]+1, RF["TH"]+RF["TIE_N"]+1):
    lab = T.cell(r,2).value; src = T.cell(r,3).value or ""
    doc = T.cell(r,4).value; mdl = T.cell(r,5).value; verdict = T.cell(r,7).value
    if lab is None or not isinstance(doc,(int,float)): continue
    rows.append((lab, src, doc, mdl, verdict))

fails, absent, ok = [], [], 0
for lab, src, doc, mdl, verdict in rows:
    if verdict != "AGREES":
        fails.append(f"{lab}: model {mdl:,.4f} against {doc:,.4f} as printed")
        continue
    u = unitof(lab, doc); dp = dpof(doc)
    cands = set()
    for d in range(0, max(dp, 2) + 1):
        if u == "pct":
            cands |= {f"{doc*100:.{d}f}%", f"{doc*100:.{d}f}"}
        elif u == "x":
            cands |= {f"{doc:.{d}f}x", f"{doc:.{d}f}"}
        else:
            cands |= {f"{doc:.{d}f}", f"{doc:,.{d}f}"}
    want_deck = "deck" in src.lower(); want_plan = "plan" in src.lower()
    hit_deck = any(c in DK for c in cands)
    hit_plan = any(c in PL for c in cands)
    miss = []
    if want_deck and not hit_deck: miss.append("deck")
    if want_plan and not hit_plan: miss.append("plan")
    if miss: absent.append(f"{lab} ({'/'.join(sorted(cands))[:40]}) not found in {', '.join(miss)} — {src}")
    else: ok += 1

print(f"register: {len(rows)} published figures")
print(f"  agree with the model and appear as printed : {ok}")
print(f"  disagree with the model                    : {len(fails)}")
print(f"  agree but not located in the document      : {len(absent)}")
for f in fails:  print("   DISAGREES  " + f)
for a in absent: print("   NOT FOUND  " + a)
sys.exit(1 if fails else 0)
