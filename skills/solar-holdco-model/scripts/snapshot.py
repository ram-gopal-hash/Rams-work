#!/usr/bin/env python3
"""Capture every computed figure in the platform model, for a before/after diff."""
import json, sys
from openpyxl import load_workbook

wbf  = sys.argv[1]
refs = sys.argv[2] if len(sys.argv) > 2 else "/tmp/platform_model_refs.json"
RF = json.load(open(refs))
w  = load_workbook(wbf, data_only=True)
out = {}
# every computed cell on every output sheet, by sheet and coordinate
for name in ("Summary","Consolidation","P&L","Cash Flow","Balance Sheet","Returns",
             "Line Returns","Cost Build","Scenarios","Lines","Debt"):
    ws = w[name]
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value,(int,float)) and not isinstance(c.value,bool):
                out[f"{name}!{c.coordinate}"] = round(float(c.value), 6)
json.dump(out, open(sys.argv[3] if len(sys.argv)>3 else "/tmp/snap.json","w"), indent=0)
print(f"{len(out)} numeric cells captured from {wbf}")
