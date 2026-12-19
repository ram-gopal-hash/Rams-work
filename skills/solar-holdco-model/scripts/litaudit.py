#!/usr/bin/env python3
"""Every typed number in the workbook, classified. A number that is neither a
designated input nor a document transcription is a traceability defect."""
import json, sys
from openpyxl import load_workbook
from collections import defaultdict

f = load_workbook(sys.argv[1], data_only=False)
# a cell is a designated input if it is marked: blue font, or an input fill
def marked(c):
    col = c.font.color.rgb if (c.font and c.font.color and c.font.color.rgb) else ""
    fil = c.fill.start_color.rgb if (c.fill and c.fill.start_color) else ""
    return ("0000FF" in str(col)) or (str(fil) not in ("00000000","FFFFFFFF","None",""))
ALLOW = {"Tie-out": "document transcription", "Reconciliation": "expected-value constant"}
REFS = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "/tmp/platform_model_refs.json"))
STRUCT = REFS.get("STRUCT", {})
rows = defaultdict(list); nform = nlit = ninput = 0
for ws in f.worksheets:
    for row in ws.iter_rows():
        for c in row:
            v = c.value
            if isinstance(v,str) and v.startswith("="): nform += 1
            elif isinstance(v,(int,float)) and not isinstance(v,bool):
                key = f"{ws.title}!{c.coordinate}"
                if ws.title in ALLOW: ninput += 1
                elif key in STRUCT: ninput += 1
                elif marked(c): ninput += 1
                else: nlit += 1; rows[ws.title].append((c.coordinate, v))
print(f"formulas {nform} | inputs and transcriptions {ninput} "
      f"(of which {len(STRUCT)} declared structural constants) | STRAY LITERALS {nlit}")
for sh, cs in sorted(rows.items(), key=lambda x: -len(x[1])):
    print(f"  {sh:<16}{len(cs):>5}   " + ", ".join(f"{a}={b}" for a,b in cs[:8]) +
          (" ..." if len(cs) > 8 else ""))
sys.exit(1 if nlit else 0)
