#!/usr/bin/env python3
"""
solar-holdco-model  —  consolidated holdco + SPV portfolio model builder.

    Edit ONLY the P dictionary below. Nothing beneath the line marked
    "ENGINE - DO NOT EDIT" needs changing for a normal portfolio. Every sheet,
    formula and reference is generated from P, and every row and column inside
    a vintage block is addressed by key, so inserting a line item cannot leave
    a formula pointing at the wrong row.

    python3 -I builder_template.py
    python3 /mnt/skills/public/xlsx/scripts/recalc.py <outfile> 300
    python3 -I ../scripts/validate.py <outfile>
"""

# ══════════════════════════════════════════════════════════════════════════
#  P  —  THE ONLY BLOCK TO EDIT
# ══════════════════════════════════════════════════════════════════════════
P = {
    # ---- identity --------------------------------------------------------
    "platform":      "Kaamyabi",
    "holdco":        "Green2Green Enterprises Private Limited",
    "version":       "v1.0",
    "model_date":    "17 December 2026",
    "horizon_years": 7,
    "fy_labels":     ["FY27","FY28","FY29","FY30","FY31","FY32","FY33"],

    # ---- opening balance sheet of the holdco -----------------------------
    "open_share_capital_l":  1.00,
    "open_reserves_l":     -38.02,
    "open_promoter_loans_l": 89.89,   # quasi-equity, held constant
    "open_cash_l":            9.53,
    "open_wip_l":            20.29,
    "open_other_ca_l":       25.31,
    "open_other_cl_l":        2.26,   # the opening sheet as recorded does not balance
                                      # without it; take it from the trial balance

    # ---- holdco layer ----------------------------------------------------
    "holdco_opex_y1_l":   75.00,
    "holdco_opex_esc":     0.11,      # no external source; management estimate
    "mgmt_fee_per_mw_l":   5.00,      # SPV expense, holdco income, eliminated
    "mgmt_fee_esc":        0.05,

    # ---- shared technical ------------------------------------------------
    "deg_y2":  0.003,
    "deg_y3":  0.004,

    # ---- tax -------------------------------------------------------------
    "regime":        "Concessional",  # "Concessional" | "Normal"
    "rate_concess":  0.25168,         # 22% + 10% surcharge + 4% cess
    "rate_normal":   0.26,
    "mat_rate":      0.156,
    "ad_claimed":    "Yes",
    "dep_accel":     0.40,
    "dep_normal":    0.20,
    "book_dep":      0.20,

    # ---- GST -------------------------------------------------------------
    "gst_rate":        0.089,
    "gst_creditable":  "No",          # electricity is exempt: s.17(2) blocks it,
                                      # so the GST is capitalised and depreciated

    # ---- working capital drivers (so the balance sheet is not plugged) ---
    "receivable_days":          60,   # DISCOM billing and settlement lag
    "payable_days":             30,
    "prepaid_insurance_months":  6,

    # ---- evaluation ------------------------------------------------------
    "dscr_benchmark":    1.10,
    "dscr_is_covenant":  "No",
    "hurdle":            0.15,

    # ---- equity raised each year, Rs. Lakhs (an input, not a formula) ----
    "equity_raises_l": [550, 1700, 2150, 0, 0, 0, 0],

    # ---- the portfolio ---------------------------------------------------
    # fy is the 1-based year of commissioning within the horizon.
    # repay: [] gives a level annuity; otherwise the lender's own block table
    # as [[from_inst, to_inst, monthly_principal_rupees], ...] numbered from
    # first disbursement, so a table the bank numbers from the end of a
    # moratorium must be shifted by the moratorium months.
    "vintages": [
      {"name":"SPV Alpha", "cls":"DISCOM", "fy":1, "dc_kw":2400,
       "dc_ac_ratio":1.2, "yield":1689, "tariff":2.690, "ppa_years":25,
       "epc_ex_gst_l":676.20, "fees_l":7.40059,
       "debt_l":500.00, "equity_pct":None, "interest":0.0975,
       "term_months":162, "moratorium_months":6,
       "repay":[[1,6,0],[7,18,191667],[19,30,200000],[31,42,216667],
                [43,54,233333],[55,66,250000],[67,78,275000],[79,90,300000],
                [91,102,325000],[103,114,350000],[115,126,383333],
                [127,138,416667],[139,150,458333],[151,162,566667]],
       "dsra_months":3, "dsra_rate":0.065,
       "om_rate":250, "om_basis":"DC", "om_esc":0.03,
       "ins_rate":0.00156, "land_acres":6.402, "land_rate":33750, "land_esc":0.03,
       "note":"AU sanction 03 Mar 2026, account <account number>"},

      {"name":"SPV Beta", "cls":"DISCOM", "fy":1, "dc_kw":2400,
       "dc_ac_ratio":1.2, "yield":1689, "tariff":3.019, "ppa_years":25,
       "epc_ex_gst_l":690.00, "fees_l":7.83879,
       "debt_l":540.00, "equity_pct":None, "interest":0.0975,
       "term_months":144, "moratorium_months":6,
       "repay":[[1,6,0],[7,18,258333],[19,30,275000],[31,42,291667],
                [43,54,325000],[55,66,350000],[67,78,383333],[79,90,416667],
                [91,102,450000],[103,114,491667],[115,126,541667],
                [127,138,591667],[139,144,250000]],
       "dsra_months":3, "dsra_rate":0.065,
       "om_rate":250, "om_basis":"DC", "om_esc":0.03,
       "ins_rate":0.00156, "land_acres":6.803, "land_rate":33750, "land_esc":0.03,
       "note":"Lender A sanction `<ref>` dated `<date>`"},

      {"name":"DISCOM FY28", "cls":"DISCOM", "fy":2, "dc_kw":10000,
       "dc_ac_ratio":1.2, "yield":1689, "tariff":3.00, "ppa_years":25,
       "epc_ex_gst_l":2900.0, "fees_l":30.0,
       "debt_l":None, "equity_pct":0.30, "interest":0.095,
       "term_months":156, "moratorium_months":6, "repay":[],
       "dsra_months":3, "dsra_rate":0.065,
       "om_rate":300, "om_basis":"DC", "om_esc":0.03,
       "ins_rate":0.0016, "land_acres":26.0, "land_rate":33750, "land_esc":0.03,
       "note":"Generic ground-mount vintage"},

      {"name":"SME FY28", "cls":"SME", "fy":2, "dc_kw":5000,
       "dc_ac_ratio":1.25, "yield":1450, "tariff":4.50, "ppa_years":15,
       "epc_ex_gst_l":1750.0, "fees_l":18.0,
       "debt_l":None, "equity_pct":0.30, "interest":0.105,
       "term_months":96, "moratorium_months":3, "repay":[],
       "dsra_months":2, "dsra_rate":0.065,
       "om_rate":650, "om_basis":"DC", "om_esc":0.03,
       "ins_rate":0.0018, "land_acres":0.0, "land_rate":0, "land_esc":0.0,
       "note":"Generic rooftop C&I vintage"},

      {"name":"DISCOM FY29", "cls":"DISCOM", "fy":3, "dc_kw":15000,
       "dc_ac_ratio":1.2, "yield":1689, "tariff":3.00, "ppa_years":25,
       "epc_ex_gst_l":4275.0, "fees_l":44.0,
       "debt_l":None, "equity_pct":0.25, "interest":0.095,
       "term_months":156, "moratorium_months":6, "repay":[],
       "dsra_months":3, "dsra_rate":0.065,
       "om_rate":300, "om_basis":"DC", "om_esc":0.03,
       "ins_rate":0.0016, "land_acres":39.0, "land_rate":33750, "land_esc":0.03,
       "note":"Generic ground-mount vintage"},

      {"name":"SME FY29", "cls":"SME", "fy":3, "dc_kw":8000,
       "dc_ac_ratio":1.25, "yield":1450, "tariff":4.50, "ppa_years":15,
       "epc_ex_gst_l":2760.0, "fees_l":28.0,
       "debt_l":None, "equity_pct":0.25, "interest":0.105,
       "term_months":96, "moratorium_months":3, "repay":[],
       "dsra_months":2, "dsra_rate":0.065,
       "om_rate":650, "om_basis":"DC", "om_esc":0.03,
       "ins_rate":0.0018, "land_acres":0.0, "land_rate":0, "land_esc":0.0,
       "note":"Generic rooftop C&I vintage"},
    ],

    "outfile": "/mnt/user-data/outputs/Kaamyabi_PortfolioModel_v1.0.xlsx",
}

# ─────────────────────────────────────────────────────────────────────────
#  ENGINE  —  DO NOT EDIT BELOW THIS LINE
# ─────────────────────────────────────────────────────────────────────────
import os as _os, json as _json
if _os.environ.get("HOLDCO_MODEL_OVERRIDE"):
    with open(_os.environ["HOLDCO_MODEL_OVERRIDE"]) as _f:
        _ov = _json.load(_f)
    _bad = set(_ov) - set(P)
    if _bad: raise SystemExit(f"override has unknown keys: {sorted(_bad)}")
    P.update(_ov)
import json, math
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as gcl
from openpyxl.worksheet.properties import PageSetupProperties

NAVY="12314E"; PANEL="F2F5F8"; BORDC="D3DCE4"; BLUE="0000FF"; GREEN="008000"
GREY="5B6B7B"; YELL="FFF6DC"; LGRN="E2EFDA"; LPUR="EDE7F6"; FONT="Arial"
M_RS='#,##0.0;(#,##0.0);"-"'; M_RS2='#,##0.00;(#,##0.00);"-"'
M_INT='#,##0;(#,##0);"-"'; M_PC='0.0%'; M_PC2='0.00%'; M_PC3='0.000%'
M_X='0.000"x";(0.000)"x";"-"'; M_RT='#,##0.000'; M_RU='#,##0'
THIN=Side(style="thin",color=BORDC)
BOX=Border(left=THIN,right=THIN,top=THIN,bottom=THIN)
TOPB=Border(top=Side(style="thin",color=NAVY))

N    = int(P["horizon_years"])
FY   = P["fy_labels"][:N]
VIN  = P["vintages"]
NV   = len(VIN)
A    = "Assumptions"
R = {}                     # assumption name -> row on the Assumptions sheet
def a(k): return f"{A}!$D${R[k]}"

wb = openpyxl.Workbook(); wb.remove(wb.active)

# ── text metrics ─────────────────────────────────────────────────────────
# scripts/validate.py uses these same two functions. Any change here must be
# mirrored there, or the renderer check stops being independent of the builder.
def cpl(width_units, pt):
    """Characters that fit on one line of a cell this wide at this point size."""
    return max(8.0, width_units * (11.0/pt) * 0.95)
def wrap_height(text, width_units, pt, pad=4.0):
    """Row height a wrapped string needs."""
    import math as _m
    return _m.ceil(len(str(text))/cpl(width_units, pt))*(pt*1.35) + pad

def sheet(name, widths):
    ws = wb.create_sheet(name); ws.sheet_properties.tabColor = NAVY
    for c,w in widths.items(): ws.column_dimensions[c].width = w
    ws.sheet_view.showGridLines = False
    return ws

def title(ws, text, sub, span):
    ws["B1"] = text; ws["B1"].font = Font(name=FONT,size=13,bold=True,color=NAVY)
    ws["B2"] = sub;  ws["B2"].font = Font(name=FONT,size=8.5,color=GREY)
    ws["B2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(f"B1:{span}1"); ws.merge_cells(f"B2:{span}2")
    ws.row_dimensions[1].height = 20
    span_w = sum((ws.column_dimensions[gcl(c)].width or 8.43)
                 for c in range(2, openpyxl.utils.column_index_from_string(span)+1))
    ws.row_dimensions[2].height = wrap_height(sub, span_w, 8.5)

def band(ws, row, text, span):
    ws.cell(row,2,text).font = Font(name=FONT,size=9.5,bold=True,color="FFFFFF")
    for c in range(2,span+1): ws.cell(row,c).fill = PatternFill("solid",fgColor=NAVY)
    ws.row_dimensions[row].height = 16

def hdr(ws, row, labels, startcol=2, height=30, fills=None):
    for i,t in enumerate(labels):
        c = ws.cell(row, startcol+i, t)
        c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
        c.fill = PatternFill("solid",fgColor=(fills or {}).get(i, NAVY))
        c.alignment = Alignment(horizontal="center",vertical="center",wrap_text=True)
        c.border = BOX
    need = max([wrap_height(t, (ws.column_dimensions.get(gcl(startcol+i)).width
                                if ws.column_dimensions.get(gcl(startcol+i))
                                   and ws.column_dimensions[gcl(startcol+i)].width else 8.43),
                            8.5, pad=4.0)
                for i,t in enumerate(labels) if t] or [height])
    ws.row_dimensions[row].height = max(height, need)

def wrapnote(ws, row, col, text, width_units=None, size=8):
    """Write a grey note and size the row to the lines it actually needs.

    The width comes from the worksheet, not from the caller. A hand-passed
    width that disagreed with the column was the source of every clipped
    note in the model this builder replaces.
    """
    if not text: return
    c = ws.cell(row, col, text)
    c.font = Font(name=FONT,size=size,color=GREY)
    c.alignment = Alignment(wrap_text=True, vertical="center")
    d = ws.column_dimensions.get(gcl(col))
    w = d.width if (d and d.width) else (width_units or 8.43)
    need = wrap_height(text, w, size, pad=3.0)
    cur = ws.row_dimensions[row].height or 0
    if need > cur: ws.row_dimensions[row].height = need

def put(ws, row, label, unit, value, fmt=None, kind="input", note=None, notew=64):
    """One assumption row: label | unit | value | note. Returns the row number."""
    ws.cell(row,2,label).font = Font(name=FONT,size=9.5)
    ws.cell(row,3,unit).font  = Font(name=FONT,size=8.5,color=GREY)
    c = ws.cell(row,4,value)
    c.font = Font(name=FONT,size=9.5,bold=(kind!="calc"),
                  color={"input":BLUE,"calc":"000000","link":GREEN}[kind])
    if fmt: c.number_format = fmt
    if kind=="input": c.fill = PatternFill("solid",fgColor=YELL)
    c.border = BOX
    wrapnote(ws, row, 5, note, notew)
    return row

def line(ws, row, label, formula, fmt, note=None, bold=False, notew=64):
    ws.cell(row,2,label).font = Font(name=FONT,size=9.5,bold=bold)
    c = ws.cell(row,4,formula)
    if fmt: c.number_format = fmt
    c.font = Font(name=FONT,size=10.5 if bold else 9.5,bold=True,color=NAVY)
    c.alignment = Alignment(horizontal="right"); c.border = BOX
    if bold: c.fill = PatternFill("solid",fgColor=YELL)
    wrapnote(ws, row, 5, note, notew)
    return c

def num(ws, row, col, formula, fmt=M_RS, size=9, color=None, shade=False):
    fmt = fmt or "General"
    c = ws.cell(row, col, formula)
    c.number_format = fmt
    c.font = Font(name=FONT, size=size, color=color) if color else Font(name=FONT,size=size)
    c.border = BOX
    if shade: c.fill = PatternFill("solid", fgColor=PANEL)
    return c

# Year columns are declared once. Everything downstream asks YC(y) for a letter,
# so the horizon can change without a single formula being rewritten.
YCOL0 = 5                                   # year 1 sits in column E; D holds single-value inputs
def YC(y):  return gcl(YCOL0 + y - 1)
def YCn(y): return YCOL0 + y - 1
LASTY = gcl(YCn(N))

# ───────────────────────────────── 1. ASSUMPTIONS ────────────────────────
ws = sheet(A, {"A":2,"B":44,"C":22,"D":16,"E":74})
title(ws, f"{P['platform'].upper()}   \u00b7   PORTFOLIO ASSUMPTIONS",
  f"Every input to the model. Blue on cream is an input; black is calculated from the inputs above "
  f"it. {NV} vintages over a {N}-year horizon. All money in Rs. Lakhs unless the row says otherwise.","E")
r = 4
band(ws,r,"A.  PLATFORM",5); r+=1
R['HOLD'] = put(ws,r,"Holdco","",P["holdco"],None,"input"); r+=1
R['HORZ'] = put(ws,r,"Horizon","years",N,M_INT,"input"); r+=1
R['NVIN'] = put(ws,r,"Vintages","number",NV,M_INT,"input"); r+=1
R['HOPX'] = put(ws,r,"Holdco opex, year 1","Rs. Lakhs",P["holdco_opex_y1_l"],M_RS,"input",
                "Platform cost. It does not scale with megawatts"); r+=1
R['HOPE'] = put(ws,r,"Holdco opex escalation","%",P["holdco_opex_esc"],M_PC,"input",
                "Management estimate. No external source"); r+=1
R['MGMT'] = put(ws,r,"Management fee","Rs. Lakhs per MW",P["mgmt_fee_per_mw_l"],M_RS2,"input",
                "SPV expense and holdco income. Eliminated on consolidation, so it is "
                "neutral to group profit and affects only the SPV-level cover ratio"); r+=1
R['MGME'] = put(ws,r,"Management fee escalation","%",P["mgmt_fee_esc"],M_PC,"input"); r+=1
r+=1
band(ws,r,"B.  OPENING BALANCE SHEET",5); r+=1
R['OSC']  = put(ws,r,"Share capital","Rs. Lakhs",P["open_share_capital_l"],M_RS2,"input"); r+=1
R['ORES'] = put(ws,r,"Reserves","Rs. Lakhs",P["open_reserves_l"],M_RS2,"input",
                "Accumulated losses carried into the model"); r+=1
R['OPRM'] = put(ws,r,"Promoter loans","Rs. Lakhs",P["open_promoter_loans_l"],M_RS2,"input",
                "Quasi-equity. Held constant across the horizon"); r+=1
R['OCSH'] = put(ws,r,"Cash","Rs. Lakhs",P["open_cash_l"],M_RS2,"input"); r+=1
R['OWIP'] = put(ws,r,"Capital work in progress","Rs. Lakhs",P["open_wip_l"],M_RS2,"input"); r+=1
R['OOCA'] = put(ws,r,"Other current assets","Rs. Lakhs",P["open_other_ca_l"],M_RS2,"input"); r+=1
R['OOCL'] = put(ws,r,"Other current liabilities","Rs. Lakhs",P["open_other_cl_l"],M_RS2,"input",
                "The opening figures as recorded leave assets above equity and liabilities by this "
                "amount. It is carried as an explicit liability so the balance check stays a real "
                "test. Replace it with the actual figure from the trial balance"); r+=1
R['OCHK'] = put(ws,r,"Opening balance check","Rs. Lakhs",
                f"=(D{R['OCSH']}+D{R['OWIP']}+D{R['OOCA']})"
                f"-(D{R['OSC']}+D{R['ORES']}+D{R['OPRM']}+D{R['OOCL']})",M_RS2,"calc",
                "Must be nil before anything else on this model is believed"); r+=1
R['ONET'] = put(ws,r,"Opening net worth","Rs. Lakhs",f"=D{R['OSC']}+D{R['ORES']}",M_RS2,"calc"); r+=1
r+=1
band(ws,r,"C.  TAX",5); r+=1
R['REG']  = put(ws,r,"Tax regime","Concessional / Normal",P["regime"],None,"input",
                "Concessional is s.200 of the Income-tax Act 2025, formerly s.115BAA"); r+=1
R['TAXC'] = put(ws,r,"Rate, concessional","%",P["rate_concess"],M_PC3,"input",
                "22% + 10% surcharge + 4% cess"); r+=1
R['TAXN'] = put(ws,r,"Rate, normal","%",P["rate_normal"],M_PC3,"input"); r+=1
R['TAXR'] = put(ws,r,"Rate applied","%",
                f'=IF(D{R["REG"]}="Concessional",D{R["TAXC"]},D{R["TAXN"]})',M_PC3,"calc"); r+=1
R['MATQ'] = put(ws,r,"Does MAT apply?","Yes / No",
                f'=IF(D{R["REG"]}="Concessional","No","Yes")',None,"calc",
                "s.115JB(5A)(ii) excludes a company in the concessional regime from MAT, and "
                "Circular 29/2019 confirms no credit survives the election"); r+=1
R['MATR'] = put(ws,r,"MAT rate","%",P["mat_rate"],M_PC,"input"); r+=1
R['ADQ']  = put(ws,r,"Accelerated depreciation claimed?","Yes / No",P["ad_claimed"],None,"input",
                "Only s.32(1)(iia) additional depreciation is surrendered in the concessional "
                "regime. Normal depreciation survives, so No means the normal rate, never nil"); r+=1
R['DEPA'] = put(ws,r,"Rate, accelerated","%",P["dep_accel"],M_PC,"input",
                "New Appendix I, III(8)(xiii), capped at 40% by the proviso to Rule 5(1)"); r+=1
R['DEPN'] = put(ws,r,"Rate, normal","%",P["dep_normal"],M_PC,"input"); r+=1
R['DEPR'] = put(ws,r,"Tax depreciation applied","%",
                f'=IF(D{R["ADQ"]}="Yes",D{R["DEPA"]},D{R["DEPN"]})',M_PC,"calc"); r+=1
R['BDEP'] = put(ws,r,"Book depreciation","%",P["book_dep"],M_PC,"input",
                "Companies Act. Drives the MAT base and the reported profit"); r+=1
r+=1
band(ws,r,"D.  GST",5); r+=1
R['GST']  = put(ws,r,"GST on EPC","%",P["gst_rate"],M_PC,"input"); r+=1
R['GSTQ'] = put(ws,r,"Creditable?","Yes / No",P["gst_creditable"],None,"input",
                "Electricity is exempt under Notification 02/2017-CT(Rate) entry 104, so s.17(2) "
                "blocks the credit. Where this is No the GST is capitalised and depreciated"); r+=1
r+=1
band(ws,r,"E.  TECHNICAL",5); r+=1
R['DEG2'] = put(ws,r,"Degradation, year 2","%",P["deg_y2"],M_PC,"input"); r+=1
R['DEG3'] = put(ws,r,"Degradation, year 3 onward","%",P["deg_y3"],M_PC,"input"); r+=1
r+=1
band(ws,r,"F.  WORKING CAPITAL",5); r+=1
R['RECD'] = put(ws,r,"Receivable days","days",P["receivable_days"],M_INT,"input",
                "DISCOM billing and settlement lag. Drives the receivable on the balance sheet"); r+=1
R['PAYD'] = put(ws,r,"Payable days","days",P["payable_days"],M_INT,"input"); r+=1
R['PPIM'] = put(ws,r,"Prepaid insurance","months",P["prepaid_insurance_months"],M_INT,"input"); r+=1
r+=1
band(ws,r,"G.  EVALUATION",5); r+=1
R['COV']  = put(ws,r,"DSCR benchmark","x",P["dscr_benchmark"],M_X,"input"); r+=1
R['COVQ'] = put(ws,r,"Is it a sanction covenant?","Yes / No",P["dscr_is_covenant"],None,"input",
                "Where this is No, a figure below the benchmark is not a breach of anything"); r+=1
R['HURD'] = put(ws,r,"Hurdle rate","%",P["hurdle"],M_PC,"input"); r+=1
r+=1
band(ws,r,"H.  EQUITY RAISED",5); r+=1
EQR0 = r
for y in range(1,N+1):
    R[f'EQR{y}'] = put(ws,r,f"Equity raised, {FY[y-1]}","Rs. Lakhs",
                       float(P["equity_raises_l"][y-1] if y-1 < len(P["equity_raises_l"]) else 0),
                       M_RS,"input",
                       ("Set these to the fundraising plan. The model reads them and never writes them"
                        if y==1 else None)); r+=1
R['EQRT'] = put(ws,r,"Total equity raised","Rs. Lakhs",
                f"=SUM(D{EQR0}:D{EQR0+N-1})",M_RS,"calc"); r+=1
ASM_LAST = r

# ───────────────────────────────── 2. DEBT DETAIL ────────────────────────
# One monthly block per vintage, bounded by the model horizon. Exact interest
# needs the running balance, and an average-balance shortcut would be an
# undisclosed approximation in a bank-facing file. Each block is tagged with
# the model year so the vintage sheet aggregates by SUMIFS.
ws = sheet("Debt Detail", {"A":2,"B":30,"C":9,"D":14,"E":15,"F":14,"G":14,"H":15,"I":7,"J":44})
title(ws,"DEBT  \u00b7  MONTHLY DETAIL BY VINTAGE",
  "Rupees, not lakhs. Mode follows each vintage: a lender's own step-up block table where one was "
  "sanctioned, otherwise a level annuity after the moratorium. The instalment is capped at the "
  "outstanding balance, because a lender's block table can total a few rupees more than the loan. "
  "Only the months inside the model horizon are built.","J")
DBLK = {}          # vintage index -> dict of row references
rr = 4
for vi,V in enumerate(VIN):
    fy   = int(V["fy"]); mor = int(V["moratorium_months"])
    term = int(V["term_months"])
    nmon = term          # full term: the DSRA is sized on the largest instalment
                         # over the life, which can fall outside the horizon
    mode = "Schedule" if V["repay"] else "Annuity"
    band(ws,rr,f"{V['name'].upper()}   \u00b7   {mode}   \u00b7   commissioned {FY[fy-1]}",9); rr+=1
    hrow = rr
    ws.cell(rr,2,"Loan, Rs.").font = Font(name=FONT,size=9)
    c = ws.cell(rr,5,0.0); c.number_format = M_RU            # filled below by formula
    PVR = rr; rr+=1
    ws.cell(rr,2,"Rate / term / moratorium").font = Font(name=FONT,size=9)
    for cc,(v,f) in enumerate(((V["interest"],M_PC2),(term,M_INT),(mor,M_INT))):
        cl = ws.cell(rr,5+cc,v); cl.number_format = f
        cl.font = Font(name=FONT,size=9,bold=True,color=BLUE)
        cl.fill = PatternFill("solid",fgColor=YELL); cl.border = BOX
    RAT, TRM, MOR = rr, rr, rr; rr+=1
    blk0 = blk1 = blkT = None
    if mode == "Schedule":
        ws.cell(rr,2,"Repayment blocks").font = Font(name=FONT,size=9,bold=True,color=NAVY)
        hdr(ws,rr,["from","to","monthly principal"],3,18); rr+=1
        blk0 = rr
        for f_,t_,v_ in V["repay"]:
            for cc,val in ((3,f_),(4,t_),(5,float(v_))):
                cl = ws.cell(rr,cc,val); cl.number_format = M_RU if cc==5 else M_INT
                cl.font = Font(name=FONT,size=8.5,bold=(cc==5),color=BLUE if cc==5 else None)
                if cc==5: cl.fill = PatternFill("solid",fgColor=YELL)
                cl.border = BOX
            rr+=1
        blk1 = rr-1
        ws.cell(rr,2,"Blocks total").font = Font(name=FONT,size=8.5,color=GREY)
        c = ws.cell(rr,5,f"=SUMPRODUCT(($D${blk0}:$D${blk1}-$C${blk0}:$C${blk1}+1)*"
                         f"$E${blk0}:$E${blk1})")
        c.number_format = M_RU; c.font = Font(name=FONT,size=8.5,bold=True,color=NAVY); c.border = BOX
        blkT = rr; rr+=1
    else:
        ws.cell(rr,2,"Instalment after moratorium").font = Font(name=FONT,size=9)
        c = ws.cell(rr,5,f"=IFERROR(PMT($E${RAT}/12,$F${TRM}-$G${MOR},-$E${PVR}),0)")
        c.number_format = M_RU; c.font = Font(name=FONT,size=9,bold=True,color=NAVY); c.border = BOX
        blkT = rr; rr+=1
    EMIR = blkT
    hdr(ws,rr,["Month","","Instalment","Opening","Interest","Principal","Closing","Yr"],2,20); rr+=1
    m0 = rr
    for i in range(1, nmon+1):
        myr = fy + (i-1)//12
        ws.cell(rr,2,i).font = Font(name=FONT,size=8)
        ws.cell(rr,2).alignment = Alignment(horizontal="center")
        num(ws,rr,5,(f"=$E${PVR}" if i==1 else f"=H{rr-1}"),M_RU,8)
        num(ws,rr,6,f"=E{rr}*$E${RAT}/12",M_RU,8)
        if mode == "Schedule":
            num(ws,rr,7,f'=IF(B{rr}<=$G${MOR},0,MIN(IFERROR(INDEX($E${blk0}:$E${blk1},'
                        f'MATCH(B{rr},$C${blk0}:$C${blk1},1)),0),E{rr}))',M_RU,8)
        else:
            num(ws,rr,7,f"=IF(B{rr}<=$G${MOR},0,MIN($E${EMIR}-F{rr},E{rr}))",M_RU,8)
        num(ws,rr,8,f"=E{rr}-G{rr}",M_RU,8)
        num(ws,rr,4,f"=F{rr}+G{rr}",M_RU,8)
        cl = ws.cell(rr,9,myr); cl.font = Font(name=FONT,size=8,color=GREY)
        cl.alignment = Alignment(horizontal="center"); cl.number_format = M_INT
        rr+=1
    m1 = rr-1
    DBLK[vi] = dict(PVR=PVR, RAT=RAT, TRM=TRM, MOR=MOR, EMIR=EMIR, m0=m0, m1=m1,
                    blk0=blk0, blk1=blk1, blkT=blkT, mode=mode, nmon=nmon)
    rr += 2
DD_LAST = rr
ws.freeze_panes = "B4"

# ───────────────────────────────── 3. VINTAGES ───────────────────────────
# Rows inside a vintage block are addressed by key. The block has no fixed
# size: inserting a line item shifts nothing, because nothing downstream
# counts rows.
PKEYS = [("DC","DC capacity, kW"),("AC","AC capacity, kW"),("YLD","Specific yield, kWh/kWp"),
         ("TAR","Tariff, Rs./kWh"),("PTEN","PPA years"),("EPCX","EPC ex-GST"),("GSTA","GST on EPC"),
         ("FEES","Capitalised fees and duties"),("PC","Total project cost"),("DEBT","Term loan"),
         ("EQ","Promoter equity"),("GEAR","Gearing"),("DEPB","Depreciation base"),
         ("DSRA","DSRA"),("DSRAR","DSRA deposit rate"),("OMR","O&M rate, Rs./kW"),
         ("OMB","O&M basis"),("OMKW","O&M capacity, kW"),("OME","O&M escalation"),
         ("INSR","Insurance rate"),("LANDA","Land, acres"),("LANDR","Land rate, Rs./acre"),
         ("LANDE","Land escalation")]
YKEYS = [("GEN","Generation, kWh"),("TRF","Tariff, Rs./kWh"),("REV","Revenue"),
         ("OM","O&M"),("INS","Insurance"),("LAND","Land rent"),("MGMT","Management fee"),
         ("OPEX","Total operating cost"),("EBITDA","EBITDA"),("DSRAI","DSRA interest"),
         ("INTR","Interest"),("PRIN","Principal"),("DS","Debt service"),("DEBTOS","Debt outstanding"),
         ("TDEP","Tax depreciation"),("WDVT","Tax WDV, closing"),
         ("BDEP","Book depreciation"),("WDVB","Book WDV, closing"),
         ("PBT","Taxable PBT"),("LBF","Loss b/f"),("TAXABLE","Taxable income"),("LCF","Loss c/f"),
         ("NTAX","Normal tax"),("BPBT","Book PBT"),("MATL","MAT liability"),
         ("MCBF","MAT credit b/f"),("MCGEN","MAT generated"),("MCUSE","MAT utilised"),
         ("MCCF","MAT credit c/f"),("TAX","Tax payable"),("PAT","PAT, book basis"),
         ("CFADS","CFADS"),("DSCR","DSCR"),("CAPEX","Capex"),("EQIN","Equity injected"),
         ("RECV","Receivable, closing")]
w = {"A":2,"B":34,"C":3,"D":15}
for y in range(1,N+1): w[YC(y)] = 14
w[gcl(YCn(N)+1)] = 46
ws = sheet("Vintages", w)
NOTEC = YCn(N)+1
title(ws,"VINTAGES",
  "One block per SPV, each carrying its own loss pool, its own MAT position and its own debt "
  "schedule. Rs. Lakhs except generation and tariff. The management fee is an SPV expense here and "
  "holdco income on the Consolidation sheet, where the two are eliminated against each other. "
  "Tax is computed on the written-down-value base; the profit shown is on the book base.",
  gcl(NOTEC))
VH = 4
hdr(ws,VH,["Item","","Input"]+[f"{FY[y-1]}" for y in range(1,N+1)]+["Note"],2,22)
VR = {}
rr = VH+1
for vi,V in enumerate(VIN):
    fy = int(V["fy"]); D = DBLK[vi]
    band(ws,rr,f"{V['name'].upper()}   \u00b7   {V['cls']}   \u00b7   {V['dc_kw']/1000:.2f} MWp   "
               f"\u00b7   commissioned {FY[fy-1]}", NOTEC); rr+=1
    K = {}
    def pv(key, label, value, fmt=None, note=None):
        global rr
        ws.cell(rr,2,label).font = Font(name=FONT,size=9)
        c = ws.cell(rr,4,value)
        if fmt: c.number_format = fmt
        isf = isinstance(value,str) and value.startswith("=")
        c.font = Font(name=FONT,size=9,bold=True,color=NAVY if isf else BLUE)
        if not isf: c.fill = PatternFill("solid",fgColor=YELL)
        c.border = BOX
        wrapnote(ws,rr,NOTEC,note)
        K[key] = rr; rr+=1
    def P_(k): return f"$D${K[k]}"
    pv("DC","DC capacity, kW",float(V["dc_kw"]),M_INT)
    pv("AC","AC capacity, kW",f"={P_('DC')}/{V['dc_ac_ratio']}",M_INT)
    pv("YLD","Specific yield, kWh/kWp",float(V["yield"]),M_INT)
    pv("TAR","Tariff, Rs./kWh",float(V["tariff"]),M_RT)
    pv("PTEN","PPA years",int(V["ppa_years"]),M_INT)
    pv("EPCX","EPC ex-GST",float(V["epc_ex_gst_l"]),M_RS2)
    pv("GSTA","GST on EPC",f"={P_('EPCX')}*{a('GST')}",M_RS2)
    pv("FEES","Capitalised fees and duties",float(V["fees_l"]),M_RS2,
       "Processing, valuation, legal, CERSAI, stamp duty, registration and advocate fees")
    pv("PC","Total project cost",f"={P_('EPCX')}+{P_('GSTA')}+{P_('FEES')}",M_RS2)
    if V["debt_l"] is not None:
        pv("DEBT","Term loan",float(V["debt_l"]),M_RS2,"As sanctioned")
        pv("EQ","Promoter equity",f"={P_('PC')}-{P_('DEBT')}",M_RS2)
    else:
        pv("EQ","Promoter equity",f"={P_('PC')}*{V['equity_pct']}",M_RS2,
           f"{V['equity_pct']:.0%} of project cost")
        pv("DEBT","Term loan",f"={P_('PC')}-{P_('EQ')}",M_RS2)
    pv("GEAR","Gearing",f"={P_('DEBT')}/{P_('PC')}",M_PC2)
    pv("DEPB","Depreciation base",
       f'=IF({a("GSTQ")}="Yes",{P_("PC")}-{P_("GSTA")},{P_("PC")})',M_RS2,
       "Follows the GST answer. Where the credit is blocked the tax is part of the asset")
    pv("DSRA","DSRA",f"={V['dsra_months']}*MAX('Debt Detail'!$D${D['m0']}:$D${D['m1']})"
                     f"/100000",M_RS2,
       f"{V['dsra_months']} months of the largest instalment over the life of the loan")
    pv("DSRAR","DSRA deposit rate",float(V["dsra_rate"]),M_PC2)
    pv("OMR","O&M rate, Rs./kW",float(V["om_rate"]),M_INT)
    pv("OMB","O&M basis",V["om_basis"],None,"DC or AC. The wrong basis is a 20% swing in O&M")
    pv("OMKW","O&M capacity, kW",f'=IF({P_("OMB")}="DC",{P_("DC")},{P_("AC")})',M_INT)
    pv("OME","O&M escalation",float(V["om_esc"]),M_PC)
    pv("INSR","Insurance rate",float(V["ins_rate"]),M_PC3,"Of total project cost")
    pv("LANDA","Land, acres",float(V["land_acres"]),'#,##0.000')
    pv("LANDR","Land rate, Rs./acre",float(V["land_rate"]),M_INT)
    pv("LANDE","Land escalation",float(V["land_esc"]),M_PC)
    for key,label in YKEYS:
        ws.cell(rr,2,label).font = Font(name=FONT,size=9)
        K[key] = rr; rr+=1
    def Y_(k,y): return f"{YC(y)}{K[k]}"
    for y in range(1,N+1):
        kk = y - fy + 1
        live = (1 <= kk <= int(V["ppa_years"]))
        deg = ("1" if kk==1 else (f"(1-{a('DEG2')})" if kk==2
               else f"(1-{a('DEG2')})*(1-{a('DEG3')})^{kk-2}")) if live else "0"
        dyr = min(kk, math.ceil(V["term_months"]/12)) if live else 0
        indebt = live and kk <= math.ceil(V["term_months"]/12)
        F = {
         "GEN":   (f"={P_('DC')}*{P_('YLD')}*{deg}" if live else "=0"),
         "TRF":   (f"={P_('TAR')}" if live else "=0"),
         "REV":   f"={Y_('GEN',y)}*{Y_('TRF',y)}/100000",
         "OM":    (f"={P_('OMR')}*{P_('OMKW')}*(1+{P_('OME')})^{kk-1}/100000" if live else "=0"),
         "INS":   (f"={P_('INSR')}*{P_('PC')}" if live else "=0"),
         "LAND":  (f"={P_('LANDR')}*{P_('LANDA')}*(1+{P_('LANDE')})^{kk-1}/100000" if live else "=0"),
         "MGMT":  (f"={a('MGMT')}*{P_('DC')}/1000*(1+{a('MGME')})^{y-1}" if live else "=0"),
         "OPEX":  f"=SUM({Y_('OM',y)}:{Y_('MGMT',y)})",
         "EBITDA":f"={Y_('REV',y)}-{Y_('OPEX',y)}",
         "DSRAI": (f"={P_('DSRA')}*{P_('DSRAR')}*(1+{P_('DSRAR')})^{kk-1}" if indebt else "=0"),
         "INTR":  (f"=SUMIFS('Debt Detail'!$F${D['m0']}:$F${D['m1']},"
                   f"'Debt Detail'!$I${D['m0']}:$I${D['m1']},{y})/100000"),
         "PRIN":  (f"=SUMIFS('Debt Detail'!$G${D['m0']}:$G${D['m1']},"
                   f"'Debt Detail'!$I${D['m0']}:$I${D['m1']},{y})/100000"),
         "DS":    f"={Y_('INTR',y)}+{Y_('PRIN',y)}",
         "DEBTOS":(f"={P_('DEBT')}-SUM(${YC(1)}${K['PRIN']}:{YC(y)}{K['PRIN']})"
                   if live else "=0"),
         "TDEP":  ((f"={P_('DEPB')}*{a('DEPR')}" if kk==1
                    else f"={YC(y-1)}{K['WDVT']}*{a('DEPR')}") if live else "=0"),
         "WDVT":  ((f"={P_('DEPB')}-{Y_('TDEP',y)}" if kk==1
                    else f"={YC(y-1)}{K['WDVT']}-{Y_('TDEP',y)}") if live else "=0"),
         "BDEP":  ((f"={P_('DEPB')}*{a('BDEP')}" if kk==1
                    else f"={YC(y-1)}{K['WDVB']}*{a('BDEP')}") if live else "=0"),
         "WDVB":  ((f"={P_('DEPB')}-{Y_('BDEP',y)}" if kk==1
                    else f"={YC(y-1)}{K['WDVB']}-{Y_('BDEP',y)}") if live else "=0"),
         "PBT":   f"={Y_('EBITDA',y)}+{Y_('DSRAI',y)}-{Y_('INTR',y)}-{Y_('TDEP',y)}",
         "LBF":   ("=0" if kk<=1 else f"={YC(y-1)}{K['LCF']}"),
         "TAXABLE":f"=MAX(0,{Y_('PBT',y)}-{Y_('LBF',y)})",
         "LCF":   (f"=IF({Y_('PBT',y)}<0,{Y_('LBF',y)}+ABS({Y_('PBT',y)}),"
                   f"MAX(0,{Y_('LBF',y)}-{Y_('PBT',y)}))"),
         "NTAX":  f"={Y_('TAXABLE',y)}*{a('TAXR')}",
         "BPBT":  f"={Y_('EBITDA',y)}+{Y_('DSRAI',y)}-{Y_('INTR',y)}-{Y_('BDEP',y)}",
         "MATL":  f'=IF({a("MATQ")}="Yes",MAX(0,{Y_("BPBT",y)}*{a("MATR")}),0)',
         "MCBF":  ("=0" if kk<=1 else f"={YC(y-1)}{K['MCCF']}"),
         "MCGEN": f"=MAX(0,{Y_('MATL',y)}-{Y_('NTAX',y)})",
         "MCUSE": f"=MIN({Y_('MCBF',y)},MAX(0,{Y_('NTAX',y)}-{Y_('MATL',y)}))",
         "MCCF":  f"={Y_('MCBF',y)}+{Y_('MCGEN',y)}-{Y_('MCUSE',y)}",
         "TAX":   f"=MAX({Y_('NTAX',y)},{Y_('MATL',y)})-{Y_('MCUSE',y)}",
         "PAT":   f"={Y_('BPBT',y)}-{Y_('TAX',y)}",
         "CFADS": f"={Y_('EBITDA',y)}-{Y_('TAX',y)}",
         "DSCR":  f"=IF({Y_('DS',y)}>0,{Y_('CFADS',y)}/{Y_('DS',y)},0)",
         "CAPEX": (f"={P_('PC')}" if kk==1 else "=0"),
         "EQIN":  (f"={P_('EQ')}+{P_('DSRA')}" if kk==1 else "=0"),
         "RECV":  (f"={Y_('REV',y)}*{a('RECD')}/365" if live else "=0"),
        }
        for k2,fm in F.items():
            fmt = (M_INT if k2=="GEN" else M_RT if k2=="TRF"
                   else M_X if k2=="DSCR" else M_RS2)
            num(ws,K[k2],YCn(y),fm,fmt,9,
                GREEN if k2 in ("INTR","PRIN") else None)
    VR[vi] = K
    rr += 1
VIN_LAST = rr
ws.freeze_panes = f"{YC(1)}{VH+1}"

# the monthly debt block needs the loan it is amortising, which the vintage
# block above has just computed
for vi,V in enumerate(VIN):
    wb["Debt Detail"].cell(DBLK[vi]["PVR"],5,
        f"=Vintages!$D${VR[vi]['DEBT']}*100000").number_format = M_RU

# ───────────────────────────────── 4. CONSOLIDATION ──────────────────────
w = {"A":2,"B":42,"C":3}
for y in range(1,N+1): w[YC(y)] = 15
w["D"] = 3; w[gcl(YCn(N)+1)] = 48
ws = sheet("Consolidation", w)
title(ws,"CONSOLIDATION",
  "Sums every vintage, adds the holdco layer, and eliminates the management fee against itself. "
  "The fee is an expense in each SPV and income at the holdco, so it nets to nil in group profit "
  "and changes only the SPV-level cover ratio. Rs. Lakhs.", gcl(NOTEC))
CH = 4
hdr(ws,CH,["Item","",""]+[FY[y-1] for y in range(1,N+1)]+["Note"],2,22)
CR = {}
rr = CH+1
def crow(key, label, fn, fmt=M_RS, note=None, bold=False, band_=None):
    global rr
    if band_: band(ws,rr,band_,NOTEC); rr+=1
    CR[key] = rr                      # assign before the formulas, so a row that
    ws.cell(rr,2,label).font = Font(name=FONT,size=9.5,bold=bold)   # refers to its
    for y in range(1,N+1):                                          # own prior year works
        c = num(ws,rr,YCn(y),fn(y),fmt,9.5)
        if bold: c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    wrapnote(ws,rr,NOTEC,note)
    rr+=1
def S(key, y, only=None):
    """Sum one vintage row key across the portfolio for year y."""
    parts = [f"Vintages!{YC(y)}{VR[vi][key]}" for vi in range(NV)
             if only is None or VIN[vi]["cls"] == only]
    return "+".join(parts) if parts else "0"
def SP(key, y, only=None):
    """Sum a per-vintage parameter, counted only in the commissioning year."""
    parts = [f"Vintages!$D${VR[vi][key]}" for vi in range(NV)
             if VIN[vi]["fy"] == y and (only is None or VIN[vi]["cls"] == only)]
    return "+".join(parts) if parts else "0"

crow("MWADD","Capacity commissioned, MWp",
     lambda y: "=" + ("+".join(f"Vintages!$D${VR[vi]['DC']}/1000"
                               for vi in range(NV) if VIN[vi]["fy"]==y) or "0"),
     '#,##0.00', band_="A.  SCALE")
crow("MWCUM","Cumulative capacity, MWp",
     lambda y: f"={YC(y)}{CR['MWADD']}" if y==1 else f"={YC(y-1)}{CR['MWCUM']}+{YC(y)}{CR['MWADD']}",
     '#,##0.00', bold=True)
crow("GEN","Generation, lakh kWh", lambda y: f"=({S('GEN',y)})/100000", M_RS)

crow("REV","PPA revenue", lambda y: f"={S('REV',y)}", band_="B.  GROUP PROFIT")
crow("OM","O&M", lambda y: f"={S('OM',y)}")
crow("INS","Insurance", lambda y: f"={S('INS',y)}")
crow("LAND","Land rent", lambda y: f"={S('LAND',y)}")
crow("MGMTF","Management fee charged to SPVs", lambda y: f"={S('MGMT',y)}",
     note="Eliminated on the row below; shown so the SPV cover ratio can be read")
crow("HOPX","Holdco operating cost",
     lambda y: f"={a('HOPX')}*(1+{a('HOPE')})^{y-1}",
     note="Platform cost. It does not scale with megawatts")
crow("ELIM","Less: inter-company elimination", lambda y: f"=-{YC(y)}{CR['MGMTF']}",
     note="SPV expense against holdco income, net nil to the group")
crow("EBITDA","Group EBITDA",
     lambda y: (f"={YC(y)}{CR['REV']}-{YC(y)}{CR['OM']}-{YC(y)}{CR['INS']}-{YC(y)}{CR['LAND']}"
                f"-{YC(y)}{CR['MGMTF']}-{YC(y)}{CR['HOPX']}-{YC(y)}{CR['ELIM']}"), bold=True)
crow("DSRAI","DSRA interest", lambda y: f"={S('DSRAI',y)}",
     note="Accrues inside the lien-marked deposits, so it is income but not free cash")
crow("INTR","Interest", lambda y: f"={S('INTR',y)}")
crow("BDEP","Book depreciation", lambda y: f"={S('BDEP',y)}")
crow("TDEP","Tax depreciation", lambda y: f"={S('TDEP',y)}")
crow("PBTG","Group profit before tax",
     lambda y: (f"={YC(y)}{CR['EBITDA']}+{YC(y)}{CR['DSRAI']}-{YC(y)}{CR['INTR']}"
                f"-{YC(y)}{CR['BDEP']}"), bold=True)
crow("TAX","Tax", lambda y: f"={S('TAX',y)}",
     note="Computed in each SPV on its own loss pool and MAT position. The holdco layer carries "
          "accumulated losses and is modelled with no charge")
crow("PATG","Group profit after tax",
     lambda y: f"={YC(y)}{CR['PBTG']}-{YC(y)}{CR['TAX']}", bold=True)

crow("DS","Debt service", lambda y: f"={S('DS',y)}", band_="C.  DEBT AND COVER")
crow("PRIN","Principal repaid", lambda y: f"={S('PRIN',y)}")
crow("DEBTDRAW","Debt drawn", lambda y: "=" + SP("DEBT",y))
crow("DEBTOS","Debt outstanding", lambda y: f"={S('DEBTOS',y)}", bold=True)
crow("CFADS","CFADS, SPV level",
     lambda y: f"={S('EBITDA',y)}-{YC(y)}{CR['TAX']}",
     note="SPV EBITDA is after the management fee, which is how a lender sees it")
crow("DSCR","DSCR, SPV level",
     lambda y: f"=IF({YC(y)}{CR['DS']}>0,{YC(y)}{CR['CFADS']}/{YC(y)}{CR['DS']},0)", M_X, bold=True)
crow("CFADSG","CFADS, group level",
     lambda y: f"={YC(y)}{CR['EBITDA']}-{YC(y)}{CR['TAX']}",
     note="After holdco cost. Lower than the SPV figure while the platform is small")
crow("DSCRG","DSCR, group level",
     lambda y: f"=IF({YC(y)}{CR['DS']}>0,{YC(y)}{CR['CFADSG']}/{YC(y)}{CR['DS']},0)", M_X)

crow("CAPEX","Capex", lambda y: f"={S('CAPEX',y)}", band_="D.  BALANCE SHEET DRIVERS")
crow("DEPBADD","Depreciation base added", lambda y: "=" + SP("DEPB",y))
crow("DEPBCUM","Depreciation base, cumulative",
     lambda y: f"={YC(y)}{CR['DEPBADD']}" if y==1 else f"={YC(y-1)}{CR['DEPBCUM']}+{YC(y)}{CR['DEPBADD']}")
crow("BDEPCUM","Book depreciation, cumulative",
     lambda y: f"={YC(y)}{CR['BDEP']}" if y==1 else f"={YC(y-1)}{CR['BDEPCUM']}+{YC(y)}{CR['BDEP']}")
crow("NPPE","Net property, plant and equipment",
     lambda y: f"={YC(y)}{CR['DEPBCUM']}-{YC(y)}{CR['BDEPCUM']}+{a('OWIP')}", bold=True)
crow("GSTCR","GST credit carried as an asset",
     lambda y: "=" + ("+".join(f"({YC(yy)}{CR['CAPEX']}-{YC(yy)}{CR['DEPBADD']})"
                               for yy in range(1,y+1))),
     note="Nil where the credit is blocked, which is the default for an exempt output")
crow("DSRAADD","DSRA funded", lambda y: "=" + SP("DSRA",y))
crow("DSRABAL","DSRA deposits, closing",
     lambda y: (f"={YC(y)}{CR['DSRAADD']}+{YC(y)}{CR['DSRAI']}" if y==1
                else f"={YC(y-1)}{CR['DSRABAL']}+{YC(y)}{CR['DSRAADD']}+{YC(y)}{CR['DSRAI']}"),
     note="Restricted cash. Grows by the interest it earns")
crow("RECV","Receivables", lambda y: f"={S('RECV',y)}")
crow("PREPAID","Prepaid insurance",
     lambda y: f"={YC(y)}{CR['INS']}*{a('PPIM')}/12")
crow("PAYABLE","Trade payables",
     lambda y: (f"=({YC(y)}{CR['OM']}+{YC(y)}{CR['LAND']}+{YC(y)}{CR['HOPX']})"
                f"*{a('PAYD')}/365"))
crow("EQRAISE","Equity raised",
     lambda y: f"={a(f'EQR{y}')}", bold=True,
     note="An input on the Assumptions sheet, not a plug")
CON_LAST = rr
ws.freeze_panes = f"{YC(1)}{CH+1}"

# ── a shared row writer for the statement sheets ─────────────────────────
def mkstatement(name, subtitle, notew=46):
    w = {"A":2,"B":44,"C":3,"D":3}
    for y in range(1,N+1): w[YC(y)] = 15
    w[gcl(YCn(N)+1)] = notew
    s = sheet(name, w)
    title(s,name.upper(),subtitle,gcl(YCn(N)+1))
    hdr(s,4,["Item","",""]+[FY[y-1] for y in range(1,N+1)]+["Note"],2,22)
    s.freeze_panes = f"{YC(1)}5"
    return s
def plan(store, specs):
    """Assign a row to every key before a single formula is written."""
    global rr
    r0 = rr
    for sp in specs:
        if sp.get("band"): r0 += 1
        store[sp["key"]] = r0; r0 += 1
    return specs
def emit(s, store, specs):
    global rr
    for sp in specs:
        if sp.get("band"): band(s,rr,sp["band"],YCn(N)+1); rr+=1
        s.cell(rr,2,sp["label"]).font = Font(name=FONT,size=9.5,bold=sp.get("bold",False))
        for y in range(1,N+1):
            c = num(s,rr,YCn(y),sp["fn"](y),sp.get("fmt",M_RS),9.5)
            if sp.get("bold"): c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
        wrapnote(s,rr,YCn(N)+1,sp.get("note"))
        rr+=1
def srow(s, store, key, label, fn, fmt=M_RS, note=None, bold=False, band_=None, rref=None):
    global rr
    if band_: band(s,rr,band_,YCn(N)+1); rr+=1
    store[key] = rr
    s.cell(rr,2,label).font = Font(name=FONT,size=9.5,bold=bold)
    for y in range(1,N+1):
        c = num(s,rr,YCn(y),fn(y),fmt,9.5)
        if bold: c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    wrapnote(s,rr,YCn(N)+1,note)
    rr+=1
def C_(k,y): return f"Consolidation!{YC(y)}{CR[k]}"

# ───────────────────────────────── 5. PROFIT AND LOSS ────────────────────
ws = mkstatement("Consolidated P&L",
  "Group statement after eliminating the management fee. Depreciation shown is the Companies Act "
  "charge at the book rate; the tax line is computed in each SPV on the written-down-value base.")
PL = {}; rr = 5
srow(ws,PL,"REV","PPA revenue",lambda y: f"={C_('REV',y)}", bold=True)
srow(ws,PL,"OM","O&M",lambda y: f"=-{C_('OM',y)}")
srow(ws,PL,"INS","Insurance",lambda y: f"=-{C_('INS',y)}")
srow(ws,PL,"LAND","Land rent",lambda y: f"=-{C_('LAND',y)}")
srow(ws,PL,"HOPX","Holdco operating cost",lambda y: f"=-{C_('HOPX',y)}")
srow(ws,PL,"EBITDA","EBITDA",lambda y: f"={C_('EBITDA',y)}", bold=True)
srow(ws,PL,"MARGIN","EBITDA margin",
     lambda y: f"=IF({YC(y)}{PL['REV']}>0,{YC(y)}{PL['EBITDA']}/{YC(y)}{PL['REV']},0)",M_PC)
srow(ws,PL,"DSRAI","DSRA interest income",lambda y: f"={C_('DSRAI',y)}")
srow(ws,PL,"BDEP","Depreciation",lambda y: f"=-{C_('BDEP',y)}",
     note="Companies Act rate. The 40% written-down-value rate drives tax, not this line")
srow(ws,PL,"INTR","Finance cost",lambda y: f"=-{C_('INTR',y)}")
srow(ws,PL,"PBT","Profit before tax",lambda y: f"={C_('PBTG',y)}", bold=True)
srow(ws,PL,"TAX","Tax",lambda y: f"=-{C_('TAX',y)}")
srow(ws,PL,"PAT","Profit after tax",lambda y: f"={C_('PATG',y)}", bold=True)
srow(ws,PL,"PATCUM","Cumulative profit after tax",
     lambda y: f"={YC(y)}{PL['PAT']}" if y==1 else f"={YC(y-1)}{PL['PATCUM']}+{YC(y)}{PL['PAT']}",
     note="Accelerated depreciation makes early-year profit negative. Operating cash flow is "
          "positive from the first year a plant runs")
PL_LAST = rr

# ───────────────────────────────── 6. CASH FLOW ──────────────────────────
ws = mkstatement("Cash Flow Statement",
  "Indirect method. DSRA interest is removed from operating cash flow because it accrues inside a "
  "lien-marked deposit and is not available to the group, and the same amount is added to the "
  "deposit balance on the balance sheet. Equity raised comes straight from the Assumptions sheet.")
CF = {}; rr = 5
_cf = plan(CF, [
 dict(key="OPEN", label="Opening cash", bold=True,
      fn=lambda y: f"={a('OCSH')}" if y==1 else f"={YC(y-1)}{CF['CLOSE']}"),
 dict(key="PAT", label="Profit after tax", band="OPERATING",
      fn=lambda y: f"={C_('PATG',y)}"),
 dict(key="BDEP", label="Add back depreciation", fn=lambda y: f"={C_('BDEP',y)}"),
 dict(key="DSRAI", label="Less DSRA interest, non-cash to the group",
      fn=lambda y: f"=-{C_('DSRAI',y)}"),
 dict(key="DRECV", label="Movement in receivables",
      fn=lambda y: f"=-{C_('RECV',y)}" if y==1 else f"=-({C_('RECV',y)}-{C_('RECV',y-1)})"),
 dict(key="DPRE", label="Movement in prepaid insurance",
      fn=lambda y: f"=-{C_('PREPAID',y)}" if y==1 else f"=-({C_('PREPAID',y)}-{C_('PREPAID',y-1)})"),
 dict(key="DPAY", label="Movement in payables",
      fn=lambda y: f"={C_('PAYABLE',y)}" if y==1 else f"={C_('PAYABLE',y)}-{C_('PAYABLE',y-1)}"),
 dict(key="OCF", label="Operating cash flow", bold=True,
      fn=lambda y: f"=SUM({YC(y)}{CF['PAT']}:{YC(y)}{CF['DPAY']})"),
 dict(key="CAPEX", label="Capital expenditure", band="INVESTING",
      fn=lambda y: f"=-{C_('CAPEX',y)}"),
 dict(key="DSRAF", label="DSRA funded", fn=lambda y: f"=-{C_('DSRAADD',y)}"),
 dict(key="ICF", label="Investing cash flow", bold=True,
      fn=lambda y: f"={YC(y)}{CF['CAPEX']}+{YC(y)}{CF['DSRAF']}"),
 dict(key="EQ", label="Equity raised", band="FINANCING",
      fn=lambda y: f"={C_('EQRAISE',y)}"),
 dict(key="DRAW", label="Term debt drawn", fn=lambda y: f"={C_('DEBTDRAW',y)}"),
 dict(key="REPAY", label="Principal repaid", fn=lambda y: f"=-{C_('PRIN',y)}"),
 dict(key="FCF", label="Financing cash flow", bold=True,
      fn=lambda y: f"=SUM({YC(y)}{CF['EQ']}:{YC(y)}{CF['REPAY']})"),
 dict(key="NET", label="Net movement in cash", bold=True,
      fn=lambda y: f"={YC(y)}{CF['OCF']}+{YC(y)}{CF['ICF']}+{YC(y)}{CF['FCF']}"),
 dict(key="CLOSE", label="Closing cash", bold=True,
      fn=lambda y: f"={YC(y)}{CF['OPEN']}+{YC(y)}{CF['NET']}"),
])
emit(ws, CF, _cf)
CF_LAST = rr

# ───────────────────────────────── 7. BALANCE SHEET ──────────────────────
ws = mkstatement("Balance Sheet",
  "Every asset is built from its own driver. Nothing is a balancing figure, so the check at the "
  "foot can fail, which is the only way it is worth running. A non-zero result means a flow is "
  "missing from the cash flow statement, not that the check needs adjusting.", 52)
BS = {}; rr = 5
srow(ws,BS,"SC","Share capital",
     lambda y: "=" + a('OSC') + "+" + "+".join(a(f'EQR{t}') for t in range(1,y+1)),
     band_="EQUITY")
srow(ws,BS,"RES","Reserves",
     lambda y: f"={a('ORES')}+'Consolidated P&L'!{YC(y)}{PL['PATCUM']}")
srow(ws,BS,"NW","Net worth",
     lambda y: f"={YC(y)}{BS['SC']}+{YC(y)}{BS['RES']}", bold=True)
srow(ws,BS,"PROM","Promoter loans",lambda y: f"={a('OPRM')}",
     band_="LIABILITIES", note="Quasi-equity, held constant across the horizon")
srow(ws,BS,"DEBT","Project debt",lambda y: f"={C_('DEBTOS',y)}")
srow(ws,BS,"PAY","Trade payables",lambda y: f"={C_('PAYABLE',y)}")
srow(ws,BS,"OCL","Other current liabilities",lambda y: f"={a('OOCL')}",
     note="Opening balance, held constant")
srow(ws,BS,"TEL","Total equity and liabilities",
     lambda y: (f"={YC(y)}{BS['NW']}+{YC(y)}{BS['PROM']}+{YC(y)}{BS['DEBT']}"
                f"+{YC(y)}{BS['PAY']}+{YC(y)}{BS['OCL']}"),
     bold=True)
srow(ws,BS,"NPPE","Net property, plant and equipment",
     lambda y: f"={C_('NPPE',y)}", band_="ASSETS")
srow(ws,BS,"GSTCR","GST credit",lambda y: f"={C_('GSTCR',y)}",
     note="Nil where the credit is blocked, which is the default for an exempt output")
srow(ws,BS,"DSRA","DSRA deposits",lambda y: f"={C_('DSRABAL',y)}",
     note="Restricted cash, lien-marked to the lender")
srow(ws,BS,"RECV","Receivables",lambda y: f"={C_('RECV',y)}",
     note="Revenue at the stated billing and settlement lag")
srow(ws,BS,"PRE","Prepaid insurance",lambda y: f"={C_('PREPAID',y)}")
srow(ws,BS,"OCA","Other current assets",lambda y: f"={a('OOCA')}",
     note="Opening balance, held constant. It comes from the trial balance")
srow(ws,BS,"CASH","Cash",lambda y: f"='Cash Flow Statement'!{YC(y)}{CF['CLOSE']}")
srow(ws,BS,"TA","Total assets",
     lambda y: f"=SUM({YC(y)}{BS['NPPE']}:{YC(y)}{BS['CASH']})", bold=True)
srow(ws,BS,"CHK","Check: assets less equity and liabilities",
     lambda y: f"={YC(y)}{BS['TA']}-{YC(y)}{BS['TEL']}", M_RS2, bold=True,
     note="Must be nil. It is not forced to be")
BS_LAST = rr

# ───────────────────────────────── 8. KEY METRICS ────────────────────────
ws = mkstatement("Key Metrics",
  "Scale, profitability, cover and funding. Cover is on CFADS, being EBITDA less cash tax, which "
  "is the basis a lender tests. The pre-tax figure is shown separately for lenders who quote it "
  "that way, and never in place of the figure above it.", 50)
MT = {}; rr = 5
srow(ws,MT,"MW","Cumulative capacity, MWp",lambda y: f"={C_('MWCUM',y)}",'#,##0.00',
     bold=True, band_="SCALE")
srow(ws,MT,"GEN","Generation, lakh kWh",lambda y: f"={C_('GEN',y)}")
srow(ws,MT,"REVMW","Revenue per MW",
     lambda y: f"=IF({YC(y)}{MT['MW']}>0,{C_('REV',y)}/{YC(y)}{MT['MW']},0)")
srow(ws,MT,"REV","PPA revenue",lambda y: f"={C_('REV',y)}", band_="PROFITABILITY")
srow(ws,MT,"EBITDA","Group EBITDA",lambda y: f"={C_('EBITDA',y)}", bold=True)
srow(ws,MT,"MARGIN","EBITDA margin",
     lambda y: f"=IF({YC(y)}{MT['REV']}>0,{YC(y)}{MT['EBITDA']}/{YC(y)}{MT['REV']},0)",M_PC)
srow(ws,MT,"PAT","Profit after tax",lambda y: f"={C_('PATG',y)}")
srow(ws,MT,"DSCR","DSCR, SPV level, CFADS basis",lambda y: f"={C_('DSCR',y)}",M_X,
     bold=True, band_="COVER AND LEVERAGE")
srow(ws,MT,"DSCRG","DSCR, group level, after holdco cost",lambda y: f"={C_('DSCRG',y)}",M_X)
srow(ws,MT,"DSCRPRE","DSCR, pre-tax, for comparison only",
     lambda y: f"=IF({C_('DS',y)}>0,({C_('EBITDA',y)})/{C_('DS',y)},0)",M_X,
     note="Shown because some lenders quote cover before tax. It overstates cover by the whole "
          "tax charge once the loss pools are exhausted")
srow(ws,MT,"BENCH","Benchmark",lambda y: f"={a('COV')}",'0.00"x"')
srow(ws,MT,"COVQ","Benchmark is a sanction covenant?",lambda y: f"={a('COVQ')}",None)
srow(ws,MT,"DEBT","Debt outstanding",lambda y: f"={C_('DEBTOS',y)}")
srow(ws,MT,"NETDEBT","Net debt",
     lambda y: f"={C_('DEBTOS',y)}-'Balance Sheet'!{YC(y)}{BS['CASH']}")
srow(ws,MT,"NDEB","Net debt to EBITDA",
     lambda y: f"=IF({YC(y)}{MT['EBITDA']}>0,{YC(y)}{MT['NETDEBT']}/{YC(y)}{MT['EBITDA']},0)",
     '0.00"x"')
srow(ws,MT,"EQR","Equity raised in the year",lambda y: f"={C_('EQRAISE',y)}", band_="FUNDING")
srow(ws,MT,"EQCUM","Equity raised, cumulative",
     lambda y: f"={YC(y)}{MT['EQR']}" if y==1 else f"={YC(y-1)}{MT['EQCUM']}+{YC(y)}{MT['EQR']}",
     bold=True)
srow(ws,MT,"EQDEP","Equity deployed into projects, cumulative",
     lambda y: "=" + "+".join(f"({C_('CAPEX',t)}-{C_('DEBTDRAW',t)}+{C_('DSRAADD',t)})"
                              for t in range(1,y+1)))
srow(ws,MT,"EQHEAD","Undeployed equity",
     lambda y: f"={YC(y)}{MT['EQCUM']}-{YC(y)}{MT['EQDEP']}",
     note="Negative means the plan raises less than the build-out consumes")
srow(ws,MT,"CASH","Closing cash",lambda y: f"='Cash Flow Statement'!{YC(y)}{CF['CLOSE']}",
     bold=True)
MT_LAST = rr

# ───────────────────────────────── 9. CHECKS ─────────────────────────────
ws = sheet("Checks", {"A":2,"B":60,"C":3,"D":16,"E":16,"F":12,"G":52})
title(ws,"RECONCILIATION CHECKS",
  "Each row recomputes a figure by a second route and compares. A green recalculation proves the "
  "formulas evaluate; these rows test whether they are right. The balance-sheet row can fail, "
  "because no asset on that sheet is a balancing figure.","G")
HD = 4
for i,t in enumerate(["Check","","Value A","Value B","Result","What it tests"]):
    c = ws.cell(HD,2+i,t); c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    c.fill = PatternFill("solid",fgColor=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="center",vertical="center",wrap_text=True)
ws.row_dimensions[HD].height = 26
B_ = lambda k,y: f"'Balance Sheet'!{YC(y)}{BS[k]}"
F_ = lambda k,y: f"'Cash Flow Statement'!{YC(y)}{CF[k]}"
PL_ = lambda k,y: f"'Consolidated P&L'!{YC(y)}{PL[k]}"
CHK = []
for y in range(1,N+1):
    CHK.append((f"Balance sheet balances, {FY[y-1]}", f"={B_('TA',y)}", f"={B_('TEL',y)}","eq",M_RS2,
      ("No asset on that sheet is a residual, so this can fail" if y==1 else None)))
for y in range(1,N+1):
    CHK.append((f"Cash reconciles, {FY[y-1]}", f"={F_('CLOSE',y)}",
      f"={F_('OPEN',y)}+{F_('NET',y)}","eq",M_RS2,None))
CHK += [
 ("Group EBITDA ties to revenue less cash cost",f"={C_('EBITDA',N)}",
  f"={C_('REV',N)}-{C_('OM',N)}-{C_('INS',N)}-{C_('LAND',N)}-{C_('HOPX',N)}","eq",M_RS,
  "The management fee cancels against itself, so it must not appear here"),
 ("Management fee elimination nets to nil",f"={C_('MGMTF',N)}+{C_('ELIM',N)}",0.0,"eq",M_RS,
  "SPV expense against holdco income"),
 ("Group profit ties to the vintages plus the holdco layer",f"={C_('PATG',N)}",
  f"=" + "+".join(f"Vintages!{YC(N)}{VR[vi]['PAT']}" for vi in range(NV))
  + f"+{C_('MGMTF',N)}-{C_('HOPX',N)}","eq",M_RS,
  "Each SPV bears the fee; the group does not"),
 ("Debt outstanding ties to drawn less repaid",f"={C_('DEBTOS',N)}",
  "=" + "+".join(f"{C_('DEBTDRAW',t)}-{C_('PRIN',t)}" for t in range(1,N+1)),"eq",M_RS,None),
 ("Total debt drawn ties to the sanctions",
  "=" + "+".join(f"{C_('DEBTDRAW',t)}" for t in range(1,N+1)),
  "=" + "+".join(f"Vintages!$D${VR[vi]['DEBT']}" for vi in range(NV)),"eq",M_RS,None),
 ("Capex ties to the project costs",
  "=" + "+".join(f"{C_('CAPEX',t)}" for t in range(1,N+1)),
  "=" + "+".join(f"Vintages!$D${VR[vi]['PC']}" for vi in range(NV)),"eq",M_RS,None),
 ("Cumulative capacity ties to the vintages",f"={C_('MWCUM',N)}",
  "=" + "+".join(f"Vintages!$D${VR[vi]['DC']}/1000" for vi in range(NV)),"eq",'#,##0.00',None),
 ("Net PPE ties to its drivers",f"={B_('NPPE',N)}",
  f"={C_('DEPBCUM',N)}-{C_('BDEPCUM',N)}+{a('OWIP')}","eq",M_RS,None),
 ("Reserves tie to opening plus cumulative profit",f"={B_('RES',N)}",
  f"={a('ORES')}+{PL_('PATCUM',N)}","eq",M_RS,None),
 ("Share capital ties to opening plus the raises",f"={B_('SC',N)}",
  f"={a('OSC')}+{a('EQRT')}","eq",M_RS,None),
 ("DSRA balance ties to what was funded plus the interest earned",f"={C_('DSRABAL',N)}",
  "=" + "+".join(f"{C_('DSRAADD',t)}+{C_('DSRAI',t)}" for t in range(1,N+1)),"eq",M_RS,
  "The interest compounds inside the deposit; nothing is counted twice or lost"),
 ("Receivables tie to the stated lag",f"={B_('RECV',N)}",
  f"={C_('REV',N)}*{a('RECD')}/365","eq",M_RS,None),
 ("Payables tie to the stated lag",f"={B_('PAY',N)}",
  f"=({C_('OM',N)}+{C_('LAND',N)}+{C_('HOPX',N)})*{a('PAYD')}/365","eq",M_RS,None),
 ("Opening balance sheet balances before year 1",f"={a('OCHK')}",0.0,"eq",M_RS2,
  "If the opening figures do not tie, nothing built on them can"),
 ("Depreciation is charged in every operating year",
  "=" + "+".join(f"{C_('BDEP',t)}" for t in range(1,N+1)),1.0,"ge",M_RS,
  "Guards against a toggle that returns nil instead of the normal rate. B is a floor"),
 ("MAT behaves per the regime",
  "=" + "+".join("+".join(f"Vintages!{YC(t)}{VR[vi]['MATL']}" for vi in range(NV))
                 for t in range(1,N+1)),0.0,
  ("eq" if P["regime"]=="Concessional" else "ge"),M_RS,
  "Nil in the concessional regime, where s.115JB cannot apply"),
 ("Depreciation base follows the GST answer",
  "=" + "+".join(f"Vintages!$D${VR[vi]['DEPB']}" for vi in range(NV)),
  '=IF(' + a('GSTQ') + '="Yes",' +
  "+".join(f"Vintages!$D${VR[vi]['PC']}-Vintages!$D${VR[vi]['GSTA']}" for vi in range(NV)) + "," +
  "+".join(f"Vintages!$D${VR[vi]['PC']}" for vi in range(NV)) + ")","eq",M_RS,
  "Where the credit is blocked the tax is part of the asset and is depreciated"),
 ("Revenue ties to generation times tariff",f"={C_('REV',N)}",
  "=" + "+".join(f"Vintages!{YC(N)}{VR[vi]['GEN']}*Vintages!{YC(N)}{VR[vi]['TRF']}/100000"
                 for vi in range(NV)),"eq",M_RS,None),
 ("CFADS equals EBITDA less cash tax",f"={C_('CFADSG',N)}",
  f"={C_('EBITDA',N)}-{C_('TAX',N)}","eq",M_RS,"Cover is tested after tax, not on EBITDA"),
]
for vi,V in enumerate(VIN):
    D = DBLK[vi]
    if D["mode"] == "Schedule":
        CHK.append((f"{V['name']}: repayment blocks total the loan",
          f"='Debt Detail'!$E${D['blkT']}/100000", f"=Vintages!$D${VR[vi]['DEBT']}","near",M_RS,
          "Lenders' own tables carry a few rupees of rounding; B is a tolerance" if vi==0 else None))
    CHK.append((f"{V['name']}: annual interest ties to the monthly table",
      "=" + "+".join(f"Vintages!{YC(t)}{VR[vi]['INTR']}" for t in range(1,N+1)),
      f"=SUMIFS('Debt Detail'!$F${D['m0']}:$F${D['m1']},"
      f"'Debt Detail'!$I${D['m0']}:$I${D['m1']},\"<=\"&{N})/100000","eq",M_RS,
      "Bounded to the horizon: the monthly table runs the whole loan" if vi==0 else None))
    CHK.append((f"{V['name']}: tax written-down value reconciles",
      f"=Vintages!{YC(N)}{VR[vi]['WDVT']}+" +
      "+".join(f"Vintages!{YC(t)}{VR[vi]['TDEP']}" for t in range(1,N+1)),
      f"=Vintages!$D${VR[vi]['DEPB']}","eq",M_RS,None))
r = HD+1
for i,(lab,fa,fb,op,fmt,note) in enumerate(CHK):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9)
    for cc,v in ((4,fa),(5,fb)):
        c = ws.cell(r,cc,v); c.number_format = fmt or "General"; c.font = Font(name=FONT,size=9)
        c.border = BOX; c.alignment = Alignment(horizontal="right")
    test = {"eq":   f'=IF(ABS(D{r}-E{r})<0.01,"PASS","FAIL")',
            "near": f'=IF(ABS(D{r}-E{r})<0.05,"PASS","FAIL")',
            "ge":   f'=IF(D{r}>=E{r},"PASS","FAIL")',
            "le":   f'=IF(D{r}<=E{r},"PASS","FAIL")'}[op]
    c = ws.cell(r,6,test); c.font = Font(name=FONT,size=9,bold=True)
    c.alignment = Alignment(horizontal="center"); c.border = BOX
    wrapnote(ws,r,7,note,52)
    if i%2==1:
        for cc in range(2,8):
            if ws.cell(r,cc).fill.patternType is None:
                ws.cell(r,cc).fill = PatternFill("solid",fgColor=PANEL)
    r += 1
CHK_N = len(CHK); CHK_SUM = r+1
ws.cell(CHK_SUM,2,"ALL CHECKS").font = Font(name=FONT,size=10,bold=True,color=NAVY)
c = ws.cell(CHK_SUM,6,f'=IF(COUNTIF(F{HD+1}:F{HD+CHK_N},"FAIL")=0,"ALL PASS","FAIL")')
c.font = Font(name=FONT,size=10,bold=True); c.alignment = Alignment(horizontal="center")
c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
ws.cell(CHK_SUM,7,f"{CHK_N} checks").font = Font(name=FONT,size=8,color=GREY)

# Plan tests sit below the roll-up on purpose. A reconciliation that fails means
# the model is wrong; a plan test that fails means the model is right and the
# plan is short. Mixing them hides the first behind the second.
pr = CHK_SUM+2
band(ws,pr,"PLAN TESTS  ·  reported, and deliberately outside the roll-up above",7); pr+=1
for lab,fa,fb,op,fmt,note in (
  ("Cash stays positive in every year",
   "=MIN(" + ",".join(f"{F_('CLOSE',t)}" for t in range(1,N+1)) + ")",0.0,"ge",M_RS,
   "Below nil the equity plan does not fund the build-out. Raise more, or build less"),
  ("Equity raised covers equity deployed",
   f"='Key Metrics'!{YC(N)}{MT['EQCUM']}",f"='Key Metrics'!{YC(N)}{MT['EQDEP']}","ge",M_RS,
   "Measured at the end of the horizon"),
  ("Minimum DSCR clears the benchmark",
   "=MIN(" + ",".join(f"IF({C_('DS',t)}>0,{C_('DSCR',t)},99)" for t in range(1,N+1)) + ")",
   f"={a('COV')}","ge",M_X,
   "Where the benchmark is not a sanction covenant, a shortfall breaches nothing")):
    ws.cell(pr,2,lab).font = Font(name=FONT,size=9)
    for cc,v in ((4,fa),(5,fb)):
        c = ws.cell(pr,cc,v); c.number_format = fmt or "General"
        c.font = Font(name=FONT,size=9); c.border = BOX
        c.alignment = Alignment(horizontal="right")
    t = (f'=IF(D{pr}>=E{pr},"PASS","REVIEW")' if op=="ge"
         else f'=IF(ABS(D{pr}-E{pr})<0.01,"PASS","REVIEW")')
    c = ws.cell(pr,6,t); c.font = Font(name=FONT,size=9,bold=True)
    c.alignment = Alignment(horizontal="center"); c.border = BOX
    wrapnote(ws,pr,7,note,52)
    pr += 1
PLAN_LAST = pr

# ───────────────────────────────── 10. SUMMARY ───────────────────────────
ws = sheet("Summary", {"A":2,"B":46,"C":3,"D":17,"E":62})
title(ws,f"{P['platform'].upper()}   \u00b7   PORTFOLIO SUMMARY",
  f"{NV} vintages over {N} years, consolidated into {P['holdco']}. Every figure on this page is "
  f"calculated from the Assumptions sheet and the vintage blocks.","E")
r = 4
def sline(lab, fm, ft=M_RS, note=None, bold=False):
    global r
    line(ws,r,lab,fm,ft,note,bold=bold,notew=62); r+=1
band(ws,r,"THE PORTFOLIO",5); r+=1
sline("Capacity at the end of the horizon, MWp",f"={C_('MWCUM',N)}",'#,##0.00',bold=True)
sline("Vintages",f"={a('NVIN')}",M_INT)
sline("Total project cost",
      "=" + "+".join(f"Vintages!$D${VR[vi]['PC']}" for vi in range(NV)),M_RS)
sline("Total term debt",
      "=" + "+".join(f"Vintages!$D${VR[vi]['DEBT']}" for vi in range(NV)),M_RS)
sline("Total promoter equity into projects",
      "=" + "+".join(f"Vintages!$D${VR[vi]['EQ']}" for vi in range(NV)),M_RS)
sline("DSRA funded",
      "=" + "+".join(f"{C_('DSRAADD',t)}" for t in range(1,N+1)),M_RS)
r+=1; band(ws,r,"FUNDING",5); r+=1
sline("Equity raised over the horizon",f"={a('EQRT')}",M_RS,bold=True,
      note="An input on the Assumptions sheet")
sline("Equity deployed into projects",f"={LASTY}{MT['EQDEP']}".replace(LASTY,f"'Key Metrics'!{YC(N)}"),M_RS)
sline("Undeployed equity at the end",f"='Key Metrics'!{YC(N)}{MT['EQHEAD']}",M_RS,
      note="Negative means the plan raises less than the build-out consumes")
sline("Lowest closing cash in any year",
      "=MIN(" + ",".join(f"{F_('CLOSE',t)}" for t in range(1,N+1)) + ")",M_RS,bold=True,
      note="Below nil the plan does not fund itself")
r+=1; band(ws,r,"WHAT IT EARNS",5); r+=1
sline(f"Revenue, {FY[N-1]}",f"={C_('REV',N)}",M_RS)
sline(f"Group EBITDA, {FY[N-1]}",f"={C_('EBITDA',N)}",M_RS,bold=True)
sline(f"EBITDA margin, {FY[N-1]}",f"='Key Metrics'!{YC(N)}{MT['MARGIN']}",M_PC)
sline(f"Profit after tax, {FY[N-1]}",f"={C_('PATG',N)}",M_RS)
sline("Cumulative profit after tax",f"={PL_('PATCUM',N)}",M_RS,
      note="Negative early is expected: accelerated depreciation front-loads the charge")
r+=1; band(ws,r,"COVER AND LEVERAGE",5); r+=1
sline("Minimum DSCR, SPV level",
      "=MIN(" + ",".join(f"IF({C_('DS',t)}>0,{C_('DSCR',t)},99)" for t in range(1,N+1)) + ")",
      M_X,bold=True,note="CFADS basis")
sline("Minimum DSCR, group level",
      "=MIN(" + ",".join(f"IF({C_('DS',t)}>0,{C_('DSCRG',t)},99)" for t in range(1,N+1)) + ")",M_X)
sline("Benchmark",f"={a('COV')}",'0.00"x"')
sline("Benchmark is a sanction covenant?",f"={a('COVQ')}",None)
sline(f"Debt outstanding, {FY[N-1]}",f"={C_('DEBTOS',N)}",M_RS)
sline(f"Net debt to EBITDA, {FY[N-1]}",f"='Key Metrics'!{YC(N)}{MT['NDEB']}",'0.00"x"')
r+=1; band(ws,r,"TAX",5); r+=1
sline("Regime",f"={a('REG')}",None,"s.200 of the Income-tax Act 2025, formerly s.115BAA")
sline("Rate applied",f"={a('TAXR')}",M_PC2)
sline("Does MAT apply?",f"={a('MATQ')}",None)
sline("Tax depreciation rate",f"={a('DEPR')}",M_PC)
sline("GST creditable?",f"={a('GSTQ')}",None,
      "Where No, the tax is capitalised and depreciated")
sline("Tax over the horizon","=" + "+".join(f"{C_('TAX',t)}" for t in range(1,N+1)),M_RS)
sline("Reconciliation checks",f"=Checks!F{CHK_SUM}",None)
SUM_LAST = r

# ───────────────────────────────── 11. COVER ─────────────────────────────
ws = sheet("Cover", {"A":2,"B":32,"C":3,"D":26,"E":56})
_covw = 32+3+26+56
ws.sheet_view.zoomScale = 100
for rw in range(1,5):
    for c in range(1,8): ws.cell(rw,c).fill = PatternFill("solid",fgColor=NAVY)
ws["B2"] = P["platform"].upper()
ws["B2"].font = Font(name=FONT,size=22,bold=True,color="FFFFFF")
ws["B3"] = f"Consolidated portfolio model  \u00b7  {NV} vintages  \u00b7  {N}-year horizon"
ws["B3"].font = Font(name=FONT,size=10.5,color="D8E2EC")
ws.row_dimensions[2].height = 32; ws.row_dimensions[3].height = 18
r = 6
def cband(row, text):
    ws.cell(row,2,text).font = Font(name=FONT,size=9.5,bold=True,color="FFFFFF")
    for c in range(2,6): ws.cell(row,c).fill = PatternFill("solid",fgColor=NAVY)
    ws.row_dimensions[row].height = 16
cband(r,"STRUCTURE"); r+=1
for lab,val in (("Holdco",P["holdco"]),
                ("Horizon",f"{FY[0]} to {FY[N-1]}"),
                ("Vintages",NV),
                ("Tax regime",P["regime"]),
                ("Prepared",P["model_date"]),
                ("Version",P["version"])):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5,color=GREY)
    c = ws.cell(r,4,val); c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    ws.merge_cells(start_row=r,start_column=4,end_row=r,end_column=5); r+=1
r+=1; cband(r,"HEADLINE"); r+=1
for lab,fm,ft in ((f"Capacity by {FY[N-1]}, MWp",f"={C_('MWCUM',N)}",'#,##0.00'),
   ("Total project cost, Rs. Lakhs",
    "=" + "+".join(f"Vintages!$D${VR[vi]['PC']}" for vi in range(NV)),M_RS),
   ("Equity raised, Rs. Lakhs",f"={a('EQRT')}",M_RS),
   (f"Group EBITDA {FY[N-1]}, Rs. Lakhs",f"={C_('EBITDA',N)}",M_RS),
   ("Minimum DSCR, SPV level",
    "=MIN(" + ",".join(f"IF({C_('DS',t)}>0,{C_('DSCR',t)},99)" for t in range(1,N+1)) + ")",M_X),
   ("Lowest closing cash, Rs. Lakhs",
    "=MIN(" + ",".join(f"{F_('CLOSE',t)}" for t in range(1,N+1)) + ")",M_RS),
   ("Reconciliation checks",f"=Checks!F{CHK_SUM}",None)):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5,color=GREY)
    c = ws.cell(r,4,fm)
    if ft: c.number_format = ft
    c.font = Font(name=FONT,size=11,bold=True,color=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="right"); r+=1
r+=1; cband(r,"CONTENTS"); r+=1
for nm,desc in (("Summary","Scale, funding, earnings, cover and tax on one page."),
   ("Assumptions","Every input. Blue on cream is an input; black is calculated."),
   ("Debt Detail","Monthly schedule per vintage, step-up or level annuity, inside the horizon."),
   ("Vintages","One block per SPV with its own loss pool, MAT position and depreciation."),
   ("Consolidation","Sums the vintages, adds the holdco layer, eliminates the management fee."),
   ("Consolidated P&L","Group revenue through to profit after tax."),
   ("Cash Flow Statement","Indirect method. Equity raised comes straight from the Assumptions sheet."),
   ("Balance Sheet","Every asset built from its driver, so the balance check can fail."),
   ("Key Metrics","Scale, margin, cover on both bases, debt load and funding headroom."),
   ("Checks",f"{CHK_N} reconciliations, each recomputing a figure by a second route.")):
    ws.cell(r,2,nm).font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    ws.cell(r,4,desc).font = Font(name=FONT,size=8.5,color=GREY)
    ws.cell(r,4).alignment = Alignment(wrap_text=True,vertical="center")
    ws.merge_cells(start_row=r,start_column=4,end_row=r,end_column=5)
    ws.row_dimensions[r].height = max(24, wrap_height(desc, 26+56, 8.5)); r+=1
r+=1; cband(r,"HOW TO READ IT"); r+=1
for t in ("Blue text on a cream fill is an input. Change it and the whole model moves.",
   "Black text is a formula within the sheet; green text is a link to another sheet.",
   "All money is in Rs. Lakhs unless the row says otherwise. The monthly debt table is in rupees.",
   "Debt service cover is computed on CFADS, being EBITDA less cash tax, which is what a lender tests.",
   "The management fee is an SPV expense and holdco income. It nets to nil in group profit and "
   "affects only the cover ratio a lender reads at the SPV.",
   "No asset on the balance sheet is a balancing figure, so its check is a real test."):
    ws.cell(r,2,"\u2022  "+t).font = Font(name=FONT,size=8.5,color=GREY)
    ws.cell(r,2).alignment = Alignment(wrap_text=True,vertical="top")
    ws.merge_cells(start_row=r,start_column=2,end_row=r,end_column=5)
    ws.row_dimensions[r].height = wrap_height("\u2022  "+t, _covw, 8.5, pad=5.0); r+=1
r+=1
ws.cell(r,2,f"Prepared by {P['holdco']}  \u00b7  {P['version']}  \u00b7  {P['model_date']}").font = \
    Font(name=FONT,size=8.5,color=GREY); r+=1
ws.cell(r,2,"Projections rest on stated assumptions and are not a forecast. Generation, tariff "
  "receipts, interest rates and operating costs will differ from the figures modelled. This "
  "workbook requires independent professional review before it is used in a financing or "
  "investment decision.").font = Font(name=FONT,size=8,color=GREY)
ws.cell(r,2).alignment = Alignment(wrap_text=True,vertical="top")
ws.merge_cells(start_row=r,start_column=2,end_row=r+1,end_column=5)
_dh = wrap_height(ws.cell(r,2).value, _covw, 8.0, pad=4.0)
ws.row_dimensions[r].height = _dh/2 + 1; ws.row_dimensions[r+1].height = _dh/2 + 1
COV_LAST = r+2

# ───────────────────────────────── 12. FINISH ────────────────────────────
order = ["Cover","Summary","Assumptions","Debt Detail","Vintages","Consolidation",
         "Consolidated P&L","Cash Flow Statement","Balance Sheet","Key Metrics","Checks"]
wb._sheets = [wb[n] for n in order]; wb.active = 0
LC = gcl(YCn(N)+1)
AREA = {"Cover":f"B1:E{COV_LAST}", "Summary":f"B1:E{SUM_LAST}", "Assumptions":f"B1:E{ASM_LAST}",
        "Debt Detail":f"B1:J{DD_LAST}", "Vintages":f"B1:{gcl(NOTEC)}{VIN_LAST}",
        "Consolidation":f"B1:{gcl(NOTEC)}{CON_LAST}", "Consolidated P&L":f"B1:{LC}{PL_LAST}",
        "Cash Flow Statement":f"B1:{LC}{CF_LAST}", "Balance Sheet":f"B1:{LC}{BS_LAST}",
        "Key Metrics":f"B1:{LC}{MT_LAST}", "Checks":f"B1:G{PLAN_LAST}"}
TITLES = {"Vintages":f"{VH}:{VH}", "Consolidation":f"{CH}:{CH}", "Checks":f"{HD}:{HD}",
          "Consolidated P&L":"4:4", "Cash Flow Statement":"4:4", "Balance Sheet":"4:4",
          "Key Metrics":"4:4"}
for s in wb.worksheets:
    n = s.title
    s.page_setup.orientation = ("portrait" if n in ("Cover","Summary","Assumptions")
                                else "landscape")
    s.page_setup.paperSize = s.PAPERSIZE_A4
    s.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0
    s.print_options.horizontalCentered = True
    s.page_margins.left = s.page_margins.right = 0.4
    s.page_margins.top = s.page_margins.bottom = 0.5
    s.page_margins.header = s.page_margins.footer = 0.25
    s.print_area = AREA[n]
    if n in TITLES: s.print_title_rows = TITLES[n]
    s.oddFooter.left.text = f"{P['platform']}  |  Portfolio model {P['version']}"
    s.oddFooter.left.size = 7; s.oddFooter.left.color = GREY
    s.oddFooter.right.text = "&A  |  Page &P of &N"
    s.oddFooter.right.size = 7; s.oddFooter.right.color = GREY
    if n != "Cover": s.sheet_view.zoomScale = 85
wb.calculation.fullCalcOnLoad = True
wb.save(P["outfile"])

REFS = dict(R=R, CR=CR, PL=PL, CF=CF, BS=BS, MT=MT, VR=VR, DBLK=DBLK,
            N=N, NV=NV, FY=FY, YCOL0=YCOL0, VH=VH, CH=CH, HD=HD,
            CHK_SUM=CHK_SUM, CHK_N=CHK_N, PLAN_LAST=PLAN_LAST, outfile=P["outfile"], P=P)
json.dump(REFS, open("/tmp/holdco_model_refs.json","w"), default=str)
print(f"built {P['outfile']}")
print(f"  sheets {len(order)} | vintages {NV} | horizon {N}y | checks {CHK_N}")
