#!/usr/bin/env python3
"""No-unexplained-number gate across model, deck and plan.

Extracts every numeric token from the deck and the plan and requires each to be
reproducible from the model: equal, at the precision printed, to some computed
cell in the workbook, to a published register figure, or to an entry in the
declared allow-list of numbers that are not model outputs.

An existence check is not enough. A stale figure sitting beside a correct one
passes an existence check, because the correct one is found. This gate reads the
other way: every number printed must be explainable.
"""
import json, re, sys
from openpyxl import load_workbook
from pptx import Presentation
import docx

MODEL, DECK, PLAN = sys.argv[1], sys.argv[2], sys.argv[3]
REFS  = sys.argv[4] if len(sys.argv) > 4 else "/tmp/platform_model_refs.json"
import os
_default = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "references", "published_allowlist.json")
_alpath = sys.argv[5] if len(sys.argv) > 5 else (_default if os.path.exists(_default) else None)
ALLOW = {k: v for k, v in json.load(open(_alpath)).items()
         if not k.startswith("_")} if _alpath else {}
RF = json.load(open(REFS))

def frags(path):
    out = []
    if path.endswith(".pptx"):
        for i, s in enumerate(Presentation(path).slides, 1):
            for sh in s.shapes:
                if sh.has_text_frame and sh.text_frame.text.strip():
                    out.append((f"deck s{i}", sh.text_frame.text))
                if sh.has_table:
                    for r in sh.table.rows:
                        out.append((f"deck s{i}", " | ".join(c.text for c in r.cells)))
                if sh.has_chart:
                    if sh.chart.has_title:
                        out.append((f"deck s{i}", sh.chart.chart_title.text_frame.text))
                    for pl in sh.chart.plots:
                        for ser in pl.series:
                            out.append((f"deck s{i} chart",
                                        " ".join(f"{v:.2f}" for v in ser.values if v is not None)))
    else:
        d = docx.Document(path)
        for j, p in enumerate(d.paragraphs):
            if p.text.strip(): out.append((f"plan P{j:03d}", p.text))
        for ti, t in enumerate(d.tables):
            for ri, r in enumerate(t.rows):
                out.append((f"plan T{ti}r{ri}", " | ".join(c.text for c in r.cells)))
    return out

# Only the register counts. Matching a published number against any cell in an
# 11,000-cell workbook finds a match by coincidence for almost any three-digit
# figure, which is false confidence rather than traceability.
w = load_workbook(MODEL, data_only=True)
T = w["Tie-out"]
MODELVALS = set()
def _index(v):
    for dp in range(5):
        MODELVALS.add(f"{round(float(v),dp):.{dp}f}")
        MODELVALS.add(f"{round(float(v)*100,dp):.{dp}f}")
for r in range(RF["TH"]+1, RF["TH"]+RF["TIE_N"]+1):
    v = T.cell(r,5).value
    if isinstance(v,(int,float)) and not isinstance(v,bool): _index(v)
# A figure the documents quote may be an assumption rather than an output. The
# inputs are a named, labelled set of ~134 cells, so matching against them is
# a real trace, unlike matching against every cell in the workbook.
for ref in RF.get("INPUTS", {}):
    sh, coord = ref.split("!")
    v = w[sh][coord].value
    if isinstance(v,(int,float)) and not isinstance(v,bool): _index(v)
ALLOWSET = set()
for k in ALLOW:
    try: fv = float(k)
    except ValueError: continue
    for dp in range(5): ALLOWSET.add(f"{round(fv,dp):.{dp}f}")

NUM = re.compile(r"(?<![\w/.-])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?(?![\w/-])")
unexplained, checked = [], 0
for where, text in frags(DECK) + frags(PLAN):
    for m in NUM.finditer(text):
        whole = m.group(1).replace(",", ""); frac = m.group(2) or ""
        tok = f"{whole}.{frac}" if frac else whole
        try: val = float(tok)
        except ValueError: continue
        checked += 1
        dp = len(frac)
        forms = {f"{val:.{dp}f}", f"{val:.{max(0,dp)}f}"}
        if forms & MODELVALS or forms & ALLOWSET: continue
        # A bare four-digit integer between 1900 and 2100 is a calendar year or a
        # statute year, never a quantity in these documents. Declared, not assumed.
        if dp == 0 and val == int(val) and 1900 <= val <= 2100: continue
        ctx = text[max(0,m.start()-45):m.end()+35].replace("\n", " ")
        unexplained.append((where, tok, ctx.strip()))

print(f"numeric tokens read from the two documents : {checked}")
print(f"reproducible from the model or allow-listed: {checked-len(unexplained)}")
print(f"UNEXPLAINED                                : {len(unexplained)}")
from collections import Counter
import re as _re
d = Counter(t for _,t,_ in unexplained)
ctxof0 = {t: c for _,t,c in unexplained}
yrs   = {v for v in d if _re.fullmatch(r"(19|20)\d\d", v)}
ident = {v for v in d if len(v) >= 6 and "." not in v}
small = {v for v in d if _re.fullmatch(r"\d{1,2}", v)}
rest  = [v for v in d if v not in yrs and v not in ident and v not in small]
for grp,nm in ((yrs,"year"),(ident,"identifier"),(small,"small integer")):
    for v in sorted(grp, key=lambda x: -d[x])[:12]:
        print(f"   [{nm}] {v:>8} x{d[v]:<3} ...{ctxof0.get(v,'')[:66]}...")
print(f"  distinct values {len(d)}: calendar years {len(yrs)}, "
      f"identifiers {len(ident)}, small integers {len(small)}, other {len(rest)}")
ctxof = {t: c for _,t,c in unexplained}
ctxof0 = ctxof
for v in sorted(rest, key=lambda x: -d[x]):
    print(f"   {v:>10} x{d[v]:<3} ...{ctxof[v][:78]}...")
sys.exit(1 if unexplained else 0)
