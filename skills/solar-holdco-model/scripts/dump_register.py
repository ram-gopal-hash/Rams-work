import json, sys
from openpyxl import load_workbook
RF = json.load(open("/tmp/platform_model_refs.json"))
T = load_workbook(sys.argv[1], data_only=True)["Tie-out"]
rows=[]
for r in range(RF["TH"]+1, RF["TH"]+RF["TIE_N"]+1):
    lab=T.cell(r,2).value; src=T.cell(r,3).value or ""
    doc=T.cell(r,4).value; mdl=T.cell(r,5).value
    if lab is None or not isinstance(doc,(int,float)): continue
    rows.append({"lab":lab,"src":src,"doc":doc,"mdl":mdl,
                 "same":abs(doc-mdl)<=max(0.005,abs(mdl)*0.0005)})
json.dump(rows, open("/tmp/register.json","w"), indent=0)
print(len(rows),"entries,", sum(1 for x in rows if not x["same"]),"need restating")
