"""
Indian solar project finance model builder.

HOW TO USE THIS TEMPLATE
    Edit ONLY the P dictionary below. Nothing beneath the line marked
    "ENGINE - DO NOT EDIT" needs changing for a normal project. Every sheet,
    formula and reference is generated from P, so you cannot break a column
    mapping by inserting a line item.

    Then:   python3 builder_template.py
            python3 /mnt/skills/public/xlsx/scripts/recalc.py <output> 180
            python3 validate.py          # ships alongside this file

OUTPUT
    A ten-sheet workbook in which every output is a live Excel formula reading
    the Assumptions sheet. Change an input cell and the whole model moves.
"""

# ══════════════════════════════════════════════════════════════════════════
#  P  —  EDIT THIS BLOCK ONLY
# ══════════════════════════════════════════════════════════════════════════
P = {
    # ---- identity (strings, shown on Cover and Assumptions) --------------
    "spv":            "SPV BETA PRIVATE LIMITED",
    "parent":         "Green2Green Enterprises Private Limited",
    "guarantor":      "Green2Green Enterprises Private Limited",
    "scheme":         "PM-KUSUM Component A",
    "offtaker":       "Jodhpur Vidyut Vitaran Nigam Limited",
    "offtaker_type":  "State DISCOM",
    "site":           "Village B, western Rajasthan",
    "lender":         "Lender A",
    "sanction_ref":   "<sanction letter ref>, 27 March 2026",
    "facility_ref":   "Term Loan PM-KUSUM Component A, FAC-177525",
    "dpr_ref":        "PRJ-91192 dated 14 March 2026",
    "cod":            "31 December 2026",
    "version":        "v1.0",
    "model_date":     "17 December 2026",
    "project_type":   "Ground Mount",

    # ---- technical -------------------------------------------------------
    "dc_kw":          2400,
    "dc_ac_ratio":    1.2,          # ASK. rooftop ~1.2, ground-mount/KUSUM ~1.1
    "yield_kwh":      1689,         # kWh/kWp/yr on DC. Source it; do not guess
    "yield_source":   "Design estimate for the site. Confirm against the PVSyst report",
    "deg_y2":         0.003,
    "deg_y3":         0.004,

    # ---- revenue ---------------------------------------------------------
    "tariff":         3.019,
    "tariff_esc":     "No",         # "Yes" / "No"
    "esc_rate":       0.00,
    "esc_start":      3,
    "esc_end":        25,
    "ppa_years":      25,

    # ---- project cost (decomposed; the depreciation base follows the GST answer)
    "epc_ex_gst_l":   690.00,       # EPC contract value EXCLUDING GST, Rs lakhs
    "gst_rate":       0.089,        # blended; 70:30 goods:services split at 5%/18% = 8.9%
    "fee_origination_l": 5.87104,   # processing, valuation, legal, CERSAI, credit-life
    "fee_security_l":    1.96775,   # stamp duty, surcharge, registration, advocate
    "other_capex_l":     0.00,      # pre-operative, IDC, contingency from the DPR
    "gst_creditable": "No",         # "No" where output is exempt electricity

    # ---- financing -------------------------------------------------------
    # Give debt_l when a sanction letter states the amount. Otherwise set
    # debt_l=None and equity_pct, and the engine sizes debt as the balance.
    # NEVER back-solve project cost from a stated MINIMUM promoter margin.
    "debt_l":         540.00,
    "equity_pct":     None,
    "margin_min":     0.1964,       # sanction floor, tested not assumed
    "interest":       0.0975,
    "term_months":    144,          # total, INCLUDING moratorium
    "moratorium_months": 6,
    # repay_blocks: [(from_inst, to_inst, monthly_principal_rupees), ...] for a
    # step-up or bespoke schedule, covering 1..term_months. None = level annuity.
    "repay_blocks": [
        (1, 6, 0), (7, 18, 258333), (19, 30, 275000), (31, 42, 291667),
        (43, 54, 325000), (55, 66, 350000), (67, 78, 383333), (79, 90, 416667),
        (91, 102, 450000), (103, 114, 491667), (115, 126, 541667),
        (127, 138, 591667), (139, 144, 250000),
    ],
    "dsra_months":        3,        # funded from own funds at financial close
    "dsra_rate":          0.00,     # interest the lien-marked DSRA deposit earns
    "contingency_months": 2,
    "escrow_months":      1,
    "security_deposit_l": 0.00,     # client deposit, a zero-cost tranche
    "return_deposit":     "No",

    # ---- operating cost --------------------------------------------------
    "om_rate":        250,          # Rs/kWp/yr
    "om_basis":       "DC",         # "DC" or "AC" — ASK, it is a 20% swing
    "om_note":        "Contracted rate while the EPC retains O&M",
    "om_esc":         0.03,
    "ins_rate":       0.00156,      # of project cost p.a. Evidenced ~0.12-0.16%
    "land_acres":     6.803,
    "land_rate":      33750,        # Rs/acre/yr; 0 for rooftop
    "land_esc":       0.03,

    # ---- tax -------------------------------------------------------------
    # Concessional = s.200 of the IT Act 2025 (ex s.115BAA): 22+10%+4% = 25.168%,
    # and MAT CANNOT apply. Normal = MAT applies. The two are mutually exclusive.
    "regime":         "Concessional",
    "rate_concess":   0.25168,
    "rate_normal":    0.26000,
    "mat_rate":       0.156,
    "ad_claimed":     "Yes",        # Yes = 40% WDV, No = 20%. Never nil.
    "dep_accel":      0.40,
    "dep_normal":     0.20,
    "book_dep":       0.20,

    # ---- evaluation ------------------------------------------------------
    "hurdle":         0.15,
    "dscr_benchmark": 1.20,
    "dscr_is_covenant": "No",       # "No" where the sanction sets none

    # ---- output ----------------------------------------------------------
    "outfile": "/mnt/user-data/outputs/SPVBeta01_FinancialModel_v2.1.xlsx",
}

# ─────────────────────────────────────────────────────────────────────────
#  ENGINE  —  DO NOT EDIT BELOW THIS LINE
# ─────────────────────────────────────────────────────────────────────────
# Optional: SOLAR_MODEL_OVERRIDE=<path to json> patches P before the build.
# Used by scripts/run_tests.py to build scenario variants from one template.
import os as _os, json as _json
if _os.environ.get("SOLAR_MODEL_OVERRIDE"):
    with open(_os.environ["SOLAR_MODEL_OVERRIDE"]) as _f:
        _ov = _json.load(_f)
    _bad = set(_ov) - set(P)
    if _bad: raise SystemExit(f"override has unknown keys: {sorted(_bad)}")
    P.update(_ov)


# ══════════════════════════════════════════════════════════════════════════
#  ENGINE - DO NOT EDIT
# ══════════════════════════════════════════════════════════════════════════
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

YRS = int(P["ppa_years"])
TERM = int(P["term_months"])
DEBT_YRS = math.ceil(TERM/12)
A = "Assumptions"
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
    c = ws.cell(row, col, formula)
    c.number_format = fmt
    c.font = Font(name=FONT, size=size, color=color) if color else Font(name=FONT,size=size)
    c.border = BOX
    if shade: c.fill = PatternFill("solid", fgColor=PANEL)
    return c

# ───────────────────────────────── 1. ASSUMPTIONS ────────────────────────
ws = sheet(A, {"A":2,"B":44,"C":22,"D":16,"E":72})
title(ws, f"{P['spv'].upper()}   \u00b7   ASSUMPTIONS",
  "Every input in one place. Blue text on a cream fill is an input; black is calculated. "
  "Change an input and the whole model moves. All money in Rs. Lakhs unless the unit says otherwise.", "E")
r = 4
band(ws,r,"A.  CAPACITY AND GENERATION",5); r+=1
R['DC']    = put(ws,r,"DC capacity","kW",P["dc_kw"],M_INT,"input","Nameplate DC"); r+=1
R['RATIO'] = put(ws,r,"DC:AC ratio","x",P["dc_ac_ratio"],'0.00"x"',"input",
                 "Rooftop is typically 1.2, ground-mount and KUSUM 1.1. Always confirm"); r+=1
R['AC']    = put(ws,r,"AC capacity","kW",f"=D{R['DC']}/D{R['RATIO']}",M_INT,"calc"); r+=1
R['YLD']   = put(ws,r,"Specific yield","kWh/kWp/yr on DC",P["yield_kwh"],M_INT,"input",P["yield_source"]); r+=1
R['DEG2']  = put(ws,r,"Year 2 degradation","%",P["deg_y2"],M_PC2,"input"); r+=1
R['DEG3']  = put(ws,r,"Year 3+ degradation","% p.a.",P["deg_y3"],M_PC2,"input"); r+=2

band(ws,r,"B.  REVENUE",5); r+=1
R['TAR']   = put(ws,r,"Contracted tariff","Rs./kWh",P["tariff"],M_RT,"input",
                 f"{P['scheme']} PPA with {P['offtaker']}"); r+=1
R['ESCQ']  = put(ws,r,"Tariff escalation?","Yes / No",P["tariff_esc"],None,"input"); r+=1
R['ESCR']  = put(ws,r,"Escalation rate","% p.a.",P["esc_rate"],M_PC,"input","Applies only if escalation is Yes"); r+=1
R['ESCS']  = put(ws,r,"Escalation start year","Year",P["esc_start"],M_INT,"input"); r+=1
R['ESCE']  = put(ws,r,"Escalation end year","Year",P["esc_end"],M_INT,"input"); r+=1
R['PTEN']  = put(ws,r,"PPA / project tenure","years",P["ppa_years"],M_INT,"input"); r+=2

band(ws,r,"C.  PROJECT COST AND FUNDING",5); r+=1
R['EPCX']  = put(ws,r,"EPC contract value, ex-GST","Rs. Lakhs",P["epc_ex_gst_l"],M_RS,"input",
                 f"Rs.{P['epc_ex_gst_l']*1e5/P['dc_kw']:,.0f}/kW on {P['dc_kw']:,} kW"); r+=1
R['GST']   = put(ws,r,"GST rate on EPC","%",P["gst_rate"],M_PC,"input",
                 "Blended. A 70:30 goods-to-services split at 5% and 18% gives 8.9%"); r+=1
R['GSTA']  = put(ws,r,"GST on EPC","Rs. Lakhs",f"=D{R['EPCX']}*D{R['GST']}",M_RS,"calc"); r+=1
R['EPCI']  = put(ws,r,"EPC cost, incl. GST","Rs. Lakhs",f"=D{R['EPCX']}+D{R['GSTA']}",M_RS,"calc"); r+=1
R['FEEL']  = put(ws,r,"Loan origination charges","Rs. Lakhs",P["fee_origination_l"],M_RS,"input",
                 "Processing fee, valuation, legal, CERSAI, credit-life. Take them from the Key Fact Statement"); r+=1
R['FEEM']  = put(ws,r,"Security creation charges","Rs. Lakhs",P["fee_security_l"],M_RS,"input",
                 "Stamp duty, surcharge, registration, advocate fees on the mortgage"); r+=1
R['OTHC']  = put(ws,r,"Other capitalised project cost","Rs. Lakhs",P["other_capex_l"],M_RS,"input",
                 "Pre-operative, interest during construction, contingency from the DPR. Leased land is opex"); r+=1
R['PC']    = put(ws,r,"Total project cost","Rs. Lakhs",
                 f"=D{R['EPCI']}+D{R['FEEL']}+D{R['FEEM']}+D{R['OTHC']}",M_RS,"calc",
                 "Source this from the DPR. Never back-solve it from a promoter margin stated as a minimum"); r+=1
if P["debt_l"] is not None:
    R['DEBT'] = put(ws,r,"Sanctioned term loan","Rs. Lakhs",P["debt_l"],M_RS,"input",
                    f"As sanctioned: {P['facility_ref']}"); r+=1
    R['EQ']   = put(ws,r,"Promoter equity","Rs. Lakhs",f"=D{R['PC']}-D{R['DEBT']}",M_RS,"calc"); r+=1
else:
    R['EQS']  = put(ws,r,"Equity share","% of project cost",P["equity_pct"],M_PC2,"input"); r+=1
    R['EQ']   = put(ws,r,"Promoter equity","Rs. Lakhs",f"=D{R['PC']}*D{R['EQS']}",M_RS,"calc"); r+=1
    R['DEBT'] = put(ws,r,"Term loan","Rs. Lakhs",f"=D{R['PC']}-D{R['EQ']}",M_RS,"calc"); r+=1
R['MARGA'] = put(ws,r,"Promoter margin achieved","% of project cost",f"=D{R['EQ']}/D{R['PC']}",M_PC2,"calc"); r+=1
R['MARG']  = put(ws,r,"Promoter margin required","% of project cost",P["margin_min"],M_PC2,"input",
                 "The sanction floor. It is a minimum, so it is tested, not assumed to be the actual split"); r+=1
R['MTEST'] = put(ws,r,"Margin test","Pass / Fail",
                 f'=IF(D{R["MARGA"]}>=D{R["MARG"]},"Pass","Fail")',None,"calc"); r+=1
R['GEAR']  = put(ws,r,"Gearing","% debt",f"=D{R['DEBT']}/D{R['PC']}",M_PC2,"calc"); r+=1
R['GSTQ']  = put(ws,r,"Is input GST creditable?","Yes / No",P["gst_creditable"],None,"input",
                 "No where the output is exempt electricity: s.17(2) CGST blocks the credit, so GST capitalises"); r+=1
R['DEPB']  = put(ws,r,"Depreciation base","Rs. Lakhs",
                 f'=IF(D{R["GSTQ"]}="Yes",D{R["EPCX"]}+D{R["FEEL"]}+D{R["FEEM"]}+D{R["OTHC"]},D{R["PC"]})',
                 M_RS,"calc","Follows the GST answer above"); r+=2

band(ws,r,"D.  DEBT",5); r+=1
R['INT']   = put(ws,r,"Interest rate","% p.a.",P["interest"],M_PC2,"input",
                 "Floating rates reset; record the reset basis in the note"); r+=1
R['TERM']  = put(ws,r,"Loan term","months",P["term_months"],M_INT,"input","Total, including any moratorium"); r+=1
R['MOR']   = put(ws,r,"Moratorium","months",P["moratorium_months"],M_INT,"input",
                 "Principal holiday. Interest accrues and is paid monthly throughout"); r+=1
R['NEMI']  = put(ws,r,"Principal instalments","number",f"=D{R['TERM']}-D{R['MOR']}",M_INT,"calc"); r+=1
R['DSRA']  = put(ws,r,"DSRA","months of instalment",P["dsra_months"],M_INT,"input",
                 "Funded from the borrower's own funds at financial close and released when the loan retires"); r+=1
R['DSRAR'] = put(ws,r,"DSRA deposit rate","%",P["dsra_rate"],M_PC2,"input",
                 "Interest the lien-marked deposit earns. It compounds inside the deposit, is taxed as "
                 "other income each year, and is released with the principal when the loan retires"); r+=1
R['CONT']  = put(ws,r,"Contingency fund","months of instalment",P["contingency_months"],M_INT,"input"); r+=1
R['ESC']   = put(ws,r,"Escrow balance","months of instalment",P["escrow_months"],M_INT,"input"); r+=1
R['SDEP']  = put(ws,r,"Client security deposit","Rs. Lakhs",P["security_deposit_l"],M_RS,"input",
                 "A zero-cost tranche where the offtaker posts one"); r+=1
R['SDEPR'] = put(ws,r,"Return the deposit at tenure end?","Yes / No",P["return_deposit"],None,"input"); r+=2

band(ws,r,"E.  OPERATING COST",5); r+=1
R['OM']    = put(ws,r,"O&M rate","Rs./kWp/yr",P["om_rate"],M_INT,"input",P["om_note"]); r+=1
R['OMB']   = put(ws,r,"O&M capacity basis","DC / AC",P["om_basis"],None,"input",
                 "ASK. Contracts usually price per kWp of DC capacity, and the choice is a 20% swing in cost"); r+=1
R['OMKW']  = put(ws,r,"O&M capacity applied","kW",
                 f'=IF(D{R["OMB"]}="DC",D{R["DC"]},D{R["AC"]})',M_INT,"calc"); r+=1
R['OME']   = put(ws,r,"O&M escalation","% p.a.",P["om_esc"],M_PC,"input"); r+=1
R['INSR']  = put(ws,r,"Insurance rate","% of project cost",P["ins_rate"],M_PC3,"input",
                 "Evidenced range on ground-mount is roughly 0.12% to 0.16% of sum insured, all sections included"); r+=1
R['LANDA'] = put(ws,r,"Leased land area","acres",P["land_acres"],'#,##0.000',"input"); r+=1
R['LANDR'] = put(ws,r,"Land rent","Rs./acre/yr",P["land_rate"],M_INT,"input","Zero for rooftop. Confirm against the lease"); r+=1
R['LANDE'] = put(ws,r,"Land rent escalation","% p.a.",P["land_esc"],M_PC,"input"); r+=2

band(ws,r,"F.  TAX",5); r+=1
R['REG']   = put(ws,r,"Tax regime","Concessional / Normal",P["regime"],None,"input",
                 "Concessional is s.200 of the Income-tax Act 2025, formerly s.115BAA. Confirm Form 10-IC with the auditor"); r+=1
R['TAXC']  = put(ws,r,"Rate, concessional","%",P["rate_concess"],M_PC2,"input","22% + 10% surcharge + 4% cess"); r+=1
R['TAXN']  = put(ws,r,"Rate, normal","%",P["rate_normal"],M_PC2,"input","25% + 4% cess where turnover is under Rs.400 crore"); r+=1
R['TAXR']  = put(ws,r,"Income tax rate applied","%",
                 f'=IF(D{R["REG"]}="Concessional",D{R["TAXC"]},D{R["TAXN"]})',M_PC2,"calc"); r+=1
R['MATQ']  = put(ws,r,"Does MAT apply?","Yes / No",
                 f'=IF(D{R["REG"]}="Concessional","No","Yes")',None,"calc",
                 "MAT cannot apply in the concessional regime: s.115JB(5A)(ii), now s.206, and Circular 29/2019. "
                 "The two are mutually exclusive"); r+=1
R['MATR']  = put(ws,r,"MAT rate","%",P["mat_rate"],M_PC,"input","Used only in the normal regime"); r+=1
R['ADQ']   = put(ws,r,"Accelerated depreciation?","Yes / No",P["ad_claimed"],None,"input",
                 "Independent of the regime. Normal depreciation under s.32 survives the concessional regime; "
                 "only additional depreciation under s.32(1)(iia) is given up"); r+=1
R['DEPA']  = put(ws,r,"Rate, accelerated","% WDV",P["dep_accel"],M_PC,"input","Renewable energy devices block"); r+=1
R['DEPN']  = put(ws,r,"Rate, normal","% WDV",P["dep_normal"],M_PC,"input","Companies Act"); r+=1
R['DEPR']  = put(ws,r,"Depreciation rate applied","% WDV",
                 f'=IF(D{R["ADQ"]}="Yes",D{R["DEPA"]},D{R["DEPN"]})',M_PC,"calc",
                 "Never nil. A company claims normal WDV even when it does not elect accelerated depreciation"); r+=1
R['BDEP']  = put(ws,r,"Book depreciation rate","% WDV",P["book_dep"],M_PC,"input","Companies Act, the MAT base"); r+=2

band(ws,r,"G.  EVALUATION",5); r+=1
R['HURD']  = put(ws,r,"Equity hurdle rate","%",P["hurdle"],M_PC,"input"); r+=1
R['COV']   = put(ws,r,"DSCR benchmark","x",P["dscr_benchmark"],'0.00"x"',"input"); r+=1
R['COVQ']  = put(ws,r,"Is it a sanction covenant?","Yes / No",P["dscr_is_covenant"],None,"input",
                 "Say No where the sanction sets none, so the benchmark is not read as a breach"); r+=2

band(ws,r,"H.  PROJECT IDENTITY",5); r+=1
for lab,val in (("SPV",P["spv"]),("Parent",P["parent"]),("Corporate guarantor",P["guarantor"]),
                ("Project type",P["project_type"]),("Scheme",P["scheme"]),("Site",P["site"]),
                ("Off-taker",P["offtaker"]),("Off-taker type",P["offtaker_type"]),
                ("Lender",P["lender"]),("Sanction reference",P["sanction_ref"]),
                ("Facility",P["facility_ref"]),("DPR reference",P["dpr_ref"]),
                ("COD",P["cod"]),("Version",f"{P['version']}  |  {P['model_date']}")):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5)
    c = ws.cell(r,4,val); c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY); c.border = BOX
    ws.merge_cells(start_row=r,start_column=4,end_row=r,end_column=5)
    r += 1
ASM_LAST = r

# ───────────────────────────────── 2. DEBT ───────────────────────────────
BLOCKS = P["repay_blocks"] if P["repay_blocks"] else [(P["moratorium_months"]+1, TERM, 0)]
MODE = "Schedule" if P["repay_blocks"] else "Annuity"
ws = sheet("Debt", {"A":2,"B":9,"C":9,"D":15,"E":15,"F":15,"G":15,"H":16,"I":3,
                    "J":9,"K":15,"L":15,"M":15,"N":3,"O":34,"P":15})
title(ws,"DEBT SCHEDULE",
  "Interest accrues on the opening balance at the contracted rate. In Schedule mode the principal "
  "comes from the blocks below, which must reproduce the lender's own repayment table instalment by "
  "instalment. In Annuity mode it is a level equated instalment after the moratorium. "
  "The monthly table is in rupees; the annual summary is in Rs. Lakhs.", "P")
r = 4
D_MODE = r
ws.cell(r,2,"Repayment mode").font = Font(name=FONT,size=9.5)
c = ws.cell(r,4,MODE); c.font = Font(name=FONT,size=9.5,bold=True,color=BLUE)
c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
wrapnote(ws,r,5,'"Schedule" reads the blocks below. "Annuity" computes a level instalment.',46); r+=1
for lab,fm,fmt in (("Loan amount",f"={a('DEBT')}",M_RS),("Interest rate",f"={a('INT')}",M_PC2),
                   ("Term",f"={a('TERM')}",M_INT),("Moratorium",f"={a('MOR')}",M_INT),
                   ("Principal instalments",f"={a('NEMI')}",M_INT)):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5)
    c = ws.cell(r,4,fm); c.number_format = fmt
    c.font = Font(name=FONT,size=9.5,bold=True,color=GREEN); c.border = BOX
    r += 1
D_EMI = r
ws.cell(r,2,"Level instalment (Annuity mode)").font = Font(name=FONT,size=9.5)
c = ws.cell(r,4,f"=IFERROR(PMT({a('INT')}/12,{a('NEMI')},-{a('DEBT')}*100000),0)")
c.number_format = M_RU; c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY); c.border = BOX
wrapnote(ws,r,5,"Rupees. Ignored in Schedule mode.",46); r+=2

band(ws,r,"REPAYMENT BLOCKS",8)
BT_H = r+1
hdr(ws,BT_H,["From inst.","To inst.","Monthly principal (Rs.)","Instalments","Block total (Rs.)"],2,24)
BT0 = BT_H+1
for i,(f0,t0,amt) in enumerate(BLOCKS):
    rr = BT0+i
    for cc,v in ((2,f0),(3,t0),(4,amt)):
        cc_ = ws.cell(rr,cc,v); cc_.number_format = M_RU
        cc_.font = Font(name=FONT,size=9,bold=(cc==4),color=BLUE if cc==4 else "000000")
        cc_.alignment = Alignment(horizontal="center"); cc_.border = BOX
        if cc==4: cc_.fill = PatternFill("solid",fgColor=YELL)
    num(ws,rr,5,f"=C{rr}-B{rr}+1",M_INT)
    num(ws,rr,6,f"=D{rr}*E{rr}",M_RU)
BT1 = BT0+len(BLOCKS)-1
BT_T = BT1+1
ws.cell(BT_T,2,"TOTAL").font = Font(name=FONT,size=9,bold=True,color=NAVY)
for cc,L in ((5,"E"),(6,"F")):
    c = ws.cell(BT_T,cc,f"=SUM({L}{BT0}:{L}{BT1})")
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY)
    c.number_format = M_RU if cc==6 else M_INT; c.border = TOPB

MH = BT_T+2
band(ws,MH,"MONTHLY SCHEDULE  (Rs.)",8)
hdr(ws,MH+1,["Inst.","Year","Opening balance","Principal","Interest","Instalment","Closing balance"],2,24)
M0 = MH+2
for n in range(1, TERM+1):
    rr = M0+n-1
    ws.cell(rr,2,n).font = Font(name=FONT,size=8)
    ws.cell(rr,2).alignment = Alignment(horizontal="center")
    num(ws,rr,3,f"=ROUNDUP(B{rr}/12,0)",M_INT,8)
    num(ws,rr,4,(f"={a('DEBT')}*100000" if n==1 else f"=H{rr-1}"),M_RU,8)
    num(ws,rr,5,
        f'=IF($D${D_MODE}="Schedule",'
        f'IF(B{rr}<={a("MOR")},0,'
        f'MIN(IFERROR(INDEX($D${BT0}:$D${BT1},MATCH(B{rr},$B${BT0}:$B${BT1},1)),0),D{rr})),'
        f"IF(B{rr}<={a('MOR')},0,MIN($D${D_EMI}-D{rr}*{a('INT')}/12,D{rr})))", M_RU,8)
    num(ws,rr,6,f"=D{rr}*{a('INT')}/12",M_RU,8)
    num(ws,rr,7,f"=E{rr}+F{rr}",M_RU,8)
    num(ws,rr,8,f"=ROUND(D{rr}-E{rr},2)",M_RU,8)
    if (n//12)%2==1:
        for cc in range(2,9): ws.cell(rr,cc).fill = PatternFill("solid",fgColor=PANEL)
M1 = M0+TERM-1
MT = M1+1
ws.cell(MT,2,"TOTAL").font = Font(name=FONT,size=8,bold=True,color=NAVY)
for cc,L in ((5,"E"),(6,"F"),(7,"G")):
    c = ws.cell(MT,cc,f"=SUM({L}{M0}:{L}{M1})")
    c.font = Font(name=FONT,size=8,bold=True,color=NAVY); c.number_format = M_RU; c.border = TOPB

ws.cell(4,10,"ANNUAL  (Rs. Lakhs)").font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
hdr(ws,5,["Year","Interest","Principal","Debt service"],10,24)
AY = 6
for y in range(1, DEBT_YRS+1):
    rr = AY+y-1
    ws.cell(rr,10,y).font = Font(name=FONT,size=9)
    ws.cell(rr,10).alignment = Alignment(horizontal="center")
    num(ws,rr,11,f"=SUMIFS($F${M0}:$F${M1},$C${M0}:$C${M1},J{rr})/100000")
    num(ws,rr,12,f"=SUMIFS($E${M0}:$E${M1},$C${M0}:$C${M1},J{rr})/100000")
    num(ws,rr,13,f"=K{rr}+L{rr}")
AT = AY+DEBT_YRS
ws.cell(AT,10,"TOTAL").font = Font(name=FONT,size=9,bold=True,color=NAVY)
for cc,L in ((11,"K"),(12,"L"),(13,"M")):
    c = ws.cell(AT,cc,f"=SUM({L}{AY}:{L}{AY+DEBT_YRS-1})")
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY); c.number_format = M_RS; c.border = TOPB

rr = AT+2
ws.cell(rr,10,"RESERVES").font = Font(name=FONT,size=9.5,bold=True,color=NAVY); rr+=1
D_MAXI = rr
for lab,fm in (("Largest monthly instalment",f"=MAX($G${M0}:$G${M1})/100000"),
               ("DSRA requirement",f"={a('DSRA')}*MAX($G${M0}:$G${M1})/100000"),
               ("Contingency fund",f"={a('CONT')}*MAX($G${M0}:$G${M1})/100000"),
               ("Escrow balance",f"={a('ESC')}*MAX($G${M0}:$G${M1})/100000"),
               ("Total cash held back",
                f"=({a('DSRA')}+{a('CONT')}+{a('ESC')})*MAX($G${M0}:$G${M1})/100000"),
               ("DSRA balance at release",
                f"={a('DSRA')}*MAX($G${M0}:$G${M1})/100000*(1+{a('DSRAR')})^(CEILING({a('TERM')}/12,1))")):
    ws.cell(rr,10,lab).font = Font(name=FONT,size=9)
    c = ws.cell(rr,13,fm); c.number_format = M_RS2 if "Largest" in lab else M_RS
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY); c.border = BOX
    rr += 1
DSRA_CELL = f"Debt!$M${D_MAXI+1}"      # the deposit funded at year 0
DSRA_REL  = f"Debt!$M${D_MAXI+5}"      # principal plus accumulated interest at release
ws.freeze_panes = f"B{M0}"

# ───────────────────────────────── 3. DEPRECIATION ───────────────────────
ws = sheet("Depreciation", {"A":2,"B":7,"C":14,"D":14,"E":14,"F":3,"G":14,"H":14,"I":14,"J":48})
title(ws,"DEPRECIATION   \u00b7   TAX AND BOOK",
  "Tax depreciation on the written-down value at the rate taken from Assumptions, which is never nil. "
  "Book depreciation at the Companies Act rate feeds the MAT base and is computed whether or not MAT applies.","J")
line(ws,4,"Depreciation base",f"={a('DEPB')}",M_RS,notew=48)
line(ws,5,"Tax rate applied",f"={a('DEPR')}",M_PC,notew=48)
line(ws,6,"Book rate applied",f"={a('BDEP')}",M_PC,notew=48)
DH = 8
hdr(ws,DH,["Year","Opening WDV","Tax depreciation","Closing WDV","",
           "Opening book WDV","Book depreciation","Closing book WDV"])
for y in range(1,YRS+1):
    rr = DH+y
    ws.cell(rr,2,y).font = Font(name=FONT,size=9); ws.cell(rr,2).alignment = Alignment(horizontal="center")
    sh = (y%2==0)
    num(ws,rr,3,(f"={a('DEPB')}" if y==1 else f"=E{rr-1}"),shade=sh)
    num(ws,rr,4,f"=C{rr}*{a('DEPR')}",shade=sh)
    num(ws,rr,5,f"=C{rr}-D{rr}",shade=sh)
    num(ws,rr,7,(f"={a('DEPB')}" if y==1 else f"=I{rr-1}"),shade=sh)
    num(ws,rr,8,f"=G{rr}*{a('BDEP')}",shade=sh)
    num(ws,rr,9,f"=G{rr}-H{rr}",shade=sh)
    if sh:
        for cc in (2,6): ws.cell(rr,cc).fill = PatternFill("solid",fgColor=PANEL)
DT = DH+YRS+1
ws.cell(DT,2,"TOTAL").font = Font(name=FONT,size=9,bold=True,color=NAVY)
for cc,L in ((4,"D"),(8,"H")):
    c = ws.cell(DT,cc,f"=SUM({L}{DH+1}:{L}{DH+YRS})")
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY); c.number_format = M_RS; c.border = TOPB
D0 = DH

# ───────────────────────────────── 4. CASH FLOW ──────────────────────────
# Column order is declared once. Every formula references a column by KEY, so
# inserting or moving a line item cannot leave a formula pointing at the wrong
# letter. This closes the whole class of off-by-one mapping bugs.
CFC = [("YEAR","Year"),("GEN","Generation\n(kWh)"),("TAR","Tariff\n(Rs./kWh)"),("REV","Revenue"),
       ("OM","O&M"),("LAND","Land rent"),("INS","Insurance"),("OPEX","Total opex"),("EBITDA","EBITDA"),
       ("DSRAI","DSRA interest"),("INT","Interest"),("TDEP","Tax deprec."),("PBT","Taxable PBT"),
       ("LBF","Loss b/f"),("TAXABLE","Taxable income"),("LCF","Loss c/f"),("NTAX","Normal tax"),
       ("BDEP","Book deprec."),("BPBT","Book PBT"),("MATL","MAT liability"),("MCBF","MAT credit b/f"),
       ("MCGEN","MAT generated"),("MCUSE","MAT utilised"),("MCCF","MAT credit c/f"),
       ("TAX","Tax payable"),("PAT","PAT"),("PRIN","Principal"),("CFADS","CFADS"),
       ("DS","Debt service"),("DSCR","DSCR"),
       ("UPBT","Taxable PBT,\nno interest"),("ULBF","Loss b/f,\nunlevered"),
       ("UTAXABLE","Taxable income,\nunlevered"),("ULCF","Loss c/f,\nunlevered"),
       ("UNTAX","Normal tax,\nunlevered"),("UBPBT","Book PBT,\nno interest"),
       ("UMATL","MAT liability,\nunlevered"),("UMCBF","MAT credit b/f,\nunlevered"),
       ("UMCGEN","MAT generated,\nunlevered"),("UMCUSE","MAT utilised,\nunlevered"),
       ("UMCCF","MAT credit c/f,\nunlevered"),("UTAX","Tax,\nunlevered"),
       ("PCF","Project cash flow"),
       ("ECF","Equity cash flow"),("CUM","Cumulative equity CF")]
CIDX = {k:(2+i) for i,(k,_) in enumerate(CFC)}
def L(k): return gcl(CIDX[k])
widths = {"A":2, L("YEAR"):7}
for k,_ in CFC[1:]: widths[L(k)] = 13
ws = sheet("Cash Flow", widths)
LASTC = L("CUM")
title(ws,"PROJECT CASH FLOW",
  "Rs. Lakhs except generation and tariff. CFADS is EBITDA less cash tax, which is the basis a lender "
  "tests; a pre-tax cover ratio flatters. Tax losses are carried forward and set off. The MAT block is "
  "computed in full and returns nil in the concessional regime, where MAT cannot apply. The DSRA is an "
  "equity outflow at year 0 and is released when the loan retires.", LASTC)
CH = 4
GRN_COLS = {CIDX[k]-2 for k in ("LBF","TAXABLE","LCF","NTAX")}
PUR_COLS = {CIDX[k]-2 for k in ("BDEP","BPBT","MATL","MCBF","MCGEN","MCUSE","MCCF")}
hdr(ws,CH,[h for _,h in CFC])
Y0 = CH+1
ws.cell(Y0,CIDX["YEAR"],0).font = Font(name=FONT,size=9,bold=True)
ws.cell(Y0,CIDX["YEAR"]).alignment = Alignment(horizontal="center")
num(ws,Y0,CIDX["LBF"],0.0); num(ws,Y0,CIDX["MCBF"],0.0)
num(ws,Y0,CIDX["PCF"],f"=-{a('PC')}")
num(ws,Y0,CIDX["ECF"],f"=-({a('EQ')}+{DSRA_CELL}-{a('SDEP')})")
num(ws,Y0,CIDX["CUM"],f"={L('ECF')}{Y0}")
for y in range(1,YRS+1):
    rr = Y0+y; dr = D0+y; ar = AY+y-1
    inband = y <= DEBT_YRS
    ws.cell(rr,CIDX["YEAR"],y).font = Font(name=FONT,size=9)
    ws.cell(rr,CIDX["YEAR"]).alignment = Alignment(horizontal="center")
    yc = f"{L('YEAR')}{rr}"
    deg = "1" if y==1 else (f"(1-{a('DEG2')})" if y==2
          else f"(1-{a('DEG2')})*(1-{a('DEG3')})^({yc}-2)")
    F = {
      "GEN":  f"=IF({yc}<={a('PTEN')},{a('DC')}*{a('YLD')}*{deg},0)",
      "TAR":  f'=IF({yc}<={a("PTEN")},{a("TAR")}*IF({a("ESCQ")}="Yes",(1+{a("ESCR")})^'
              f'IF({yc}>={a("ESCS")},MIN({yc},{a("ESCE")})-{a("ESCS")}+1,0),1),0)',
      "REV":  f"={L('GEN')}{rr}*{L('TAR')}{rr}/100000",
      "OM":   f"=IF({yc}<={a('PTEN')},{a('OM')}*{a('OMKW')}*(1+{a('OME')})^({yc}-1)/100000,0)",
      "LAND": f"=IF({yc}<={a('PTEN')},{a('LANDR')}*{a('LANDA')}*(1+{a('LANDE')})^({yc}-1)/100000,0)",
      "INS":  f"=IF({yc}<={a('PTEN')},{a('INSR')}*{a('PC')},0)",
      "OPEX": f"=SUM({L('OM')}{rr}:{L('INS')}{rr})",
      "EBITDA": f"={L('REV')}{rr}-{L('OPEX')}{rr}",
      "INT":  (f"=IF({yc}<={DEBT_YRS},Debt!$K${ar},0)" if inband else "=0"),
      "TDEP": f"=Depreciation!D{dr}",
      "DSRAI": (f"=IF({yc}<=CEILING({a('TERM')}/12,1),{DSRA_CELL}*{a('DSRAR')}*"
                f"(1+{a('DSRAR')})^({yc}-1),0)"),
      "PBT":  f"={L('EBITDA')}{rr}+{L('DSRAI')}{rr}-{L('INT')}{rr}-{L('TDEP')}{rr}",
      "LBF":  (0.0 if y==1 else f"={L('LCF')}{rr-1}"),
      "TAXABLE": f"=MAX(0,{L('PBT')}{rr}-{L('LBF')}{rr})",
      "LCF":  f"=IF({L('PBT')}{rr}<0,{L('LBF')}{rr}+ABS({L('PBT')}{rr}),"
              f"MAX(0,{L('LBF')}{rr}-{L('PBT')}{rr}))",
      "NTAX": f"={L('TAXABLE')}{rr}*{a('TAXR')}",
      "BDEP": f"=Depreciation!H{dr}",
      "BPBT": f"={L('EBITDA')}{rr}+{L('DSRAI')}{rr}-{L('INT')}{rr}-{L('BDEP')}{rr}",
      "MATL": f'=IF({a("MATQ")}="Yes",MAX(0,{L("BPBT")}{rr}*{a("MATR")}),0)',
      "MCBF": (0.0 if y==1 else f"={L('MCCF')}{rr-1}"),
      "MCGEN": f"=MAX(0,{L('MATL')}{rr}-{L('NTAX')}{rr})",
      "MCUSE": f"=MIN({L('MCBF')}{rr},MAX(0,{L('NTAX')}{rr}-{L('MATL')}{rr}))",
      "MCCF": f"={L('MCBF')}{rr}+{L('MCGEN')}{rr}-{L('MCUSE')}{rr}",
      "TAX":  f"=MAX({L('NTAX')}{rr},{L('MATL')}{rr})-{L('MCUSE')}{rr}",
      "PAT":  f"={L('PBT')}{rr}-{L('TAX')}{rr}",
      "PRIN": (f"=IF({yc}<={DEBT_YRS},Debt!$L${ar},0)" if inband else "=0"),
      "CFADS": f"={L('EBITDA')}{rr}-{L('TAX')}{rr}",
      # The project return is measured as if the asset were all-equity financed, so the
      # tax below is struck without deducting interest and carries its own loss pool and
      # its own MAT position. Brealey, Myers and Allen put it plainly: calculate taxes as
      # if the company were all-equity financed, because the interest tax shield belongs
      # in the financing, not in the asset. Reusing CFADS here, which deducts interest
      # before tax, reports the shield inside a figure labelled unlevered and counts it a
      # second time in the equity return.
      "UPBT": f"={L('EBITDA')}{rr}+{L('DSRAI')}{rr}-{L('TDEP')}{rr}",
      "ULBF": (0.0 if y==1 else f"={L('ULCF')}{rr-1}"),
      "UTAXABLE": f"=MAX(0,{L('UPBT')}{rr}-{L('ULBF')}{rr})",
      "ULCF": f"=IF({L('UPBT')}{rr}<0,{L('ULBF')}{rr}+ABS({L('UPBT')}{rr}),"
              f"MAX(0,{L('ULBF')}{rr}-{L('UPBT')}{rr}))",
      "UNTAX": f"={L('UTAXABLE')}{rr}*{a('TAXR')}",
      "UBPBT": f"={L('EBITDA')}{rr}+{L('DSRAI')}{rr}-{L('BDEP')}{rr}",
      "UMATL": f'=IF({a("MATQ")}="Yes",MAX(0,{L("UBPBT")}{rr}*{a("MATR")}),0)',
      "UMCBF": (0.0 if y==1 else f"={L('UMCCF')}{rr-1}"),
      "UMCGEN": f"=MAX(0,{L('UMATL')}{rr}-{L('UNTAX')}{rr})",
      "UMCUSE": f"=MIN({L('UMCBF')}{rr},MAX(0,{L('UNTAX')}{rr}-{L('UMATL')}{rr}))",
      "UMCCF": f"={L('UMCBF')}{rr}+{L('UMCGEN')}{rr}-{L('UMCUSE')}{rr}",
      "UTAX": f"=MAX({L('UNTAX')}{rr},{L('UMATL')}{rr})-{L('UMCUSE')}{rr}",
      "DS":   f"={L('INT')}{rr}+{L('PRIN')}{rr}",
      "DSCR": f"=IF({L('DS')}{rr}>0,{L('CFADS')}{rr}/{L('DS')}{rr},0)",
      "PCF":  f"={L('EBITDA')}{rr}-{L('UTAX')}{rr}",
      "ECF":  f"={L('CFADS')}{rr}-{L('DS')}{rr}"
              f"+IF({yc}=CEILING({a('TERM')}/12,1),{DSRA_REL},0)"
              f'+IF(AND({a("SDEPR")}="Yes",{yc}={a("PTEN")}),-{a("SDEP")},0)',
      "CUM":  f"={L('CUM')}{rr-1}+{L('ECF')}{rr}",
    }
    for k,fm in F.items():
        fmt = M_INT if k=="GEN" else (M_RT if k=="TAR" else (M_X if k=="DSCR" else M_RS))
        col = CIDX[k]-2
        sh = PANEL if (y%2==0 and col not in GRN_COLS and col not in PUR_COLS) else None
        cell = num(ws,rr,CIDX[k],fm,fmt=fmt,
                   color=GREEN if k in ("INT","TDEP","BDEP","PRIN") else None)
        if col in GRN_COLS:   cell.fill = PatternFill("solid",fgColor=LGRN)
        elif col in PUR_COLS: cell.fill = PatternFill("solid",fgColor=LPUR)
        elif sh:              cell.fill = PatternFill("solid",fgColor=sh)
    if y%2==0:
        ws.cell(rr,CIDX["YEAR"]).fill = PatternFill("solid",fgColor=PANEL)
TR = Y0+YRS+1
ws.cell(TR,CIDX["YEAR"],"TOTAL").font = Font(name=FONT,size=9,bold=True,color=NAVY)
for k in ("REV","OM","LAND","INS","OPEX","EBITDA","DSRAI","INT","TDEP","PBT","NTAX","MATL","TAX",
          "PAT","PRIN","CFADS","DS","PCF","ECF"):
    col = CIDX[k]; Lc = gcl(col)
    c = ws.cell(TR,col,f"=SUM({Lc}{Y0+1}:{Lc}{Y0+YRS})")
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY); c.number_format = M_RS; c.border = TOPB
ws.freeze_panes = f"{L('TAR')}{Y0}"

# ───────────────────────────────── 5. RETURNS ────────────────────────────
CF = "'Cash Flow'"
def cfr(y): return Y0+y
def CR(k, y=None):
    return f"{CF}!${L(k)}${cfr(y)}" if y is not None else f"{CF}!${L(k)}${Y0+1}:${L(k)}${cfr(YRS)}"
ws = sheet("Returns", {"A":2,"B":46,"C":4,"D":16,"E":66})
title(ws,"RETURNS AND DEBT SERVICE COVER",
  "Every figure is computed from the Cash Flow sheet. Equity cash flow is net of the DSRA funded at "
  "year 0 and released when the loan retires. Two tax lines run on that sheet and they are not "
  "interchangeable: cover uses the tax actually paid, because that is what leaves the bank account, "
  "and the project return uses tax struck without an interest deduction, because the asset's return "
  "should not depend on how it was funded.","E")
RR = {}
r = 4; band(ws,r,"A.  RETURNS",5); r+=1
RR['PIRR'] = r; line(ws,r,"Project IRR, post-tax, unlevered",
   f"=IFERROR(IRR({CF}!${L('PCF')}${Y0}:${L('PCF')}${cfr(YRS)}),0)",M_PC2,
   "Total project cost against EBITDA less tax struck as if the asset were all-equity "
   "financed. The interest tax shield belongs to the financing and is left in the equity "
   "return, which is the standard treatment and the one the platform model uses",
   bold=True,notew=66); r+=1
RR['EIRR'] = r; line(ws,r,"Equity IRR, post-tax, levered",
   f"=IFERROR(IRR({CF}!${L('ECF')}${Y0}:${L('ECF')}${cfr(YRS)}),0)",M_PC2,
   "Includes the DSRA as an equity outflow at year 0",bold=True,notew=66); r+=1
RR['EAR'] = r; line(ws,r,"Equity at risk",f"={a('EQ')}+{DSRA_CELL}-{a('SDEP')}",M_RS,
   "Promoter equity plus DSRA, less any client security deposit",notew=66); r+=1
RR['NPV'] = r; line(ws,r,"Equity NPV at hurdle",
   f"=IFERROR(NPV({a('HURD')},{CR('ECF')})+{CF}!${L('ECF')}${Y0},0)",M_RS,notew=66); r+=1
RR['MULT'] = r; line(ws,r,"Equity cash multiple",
   f"=IFERROR(SUM({CR('ECF')})/-{CF}!${L('ECF')}${Y0},0)",'0.00"x"',"Undiscounted",notew=66); r+=1
RR['PAYB'] = r; line(ws,r,"Equity payback",
   f'=IFERROR(MATCH(TRUE,INDEX({CR("CUM")}>=0,0),0),"not reached")','#,##0" years"',notew=66); r+=2
band(ws,r,"B.  DEBT SERVICE COVER",5); r+=1
RR['MINDSCR'] = r; line(ws,r,"Minimum DSCR, CFADS basis",
   f'=IFERROR(_xlfn.MINIFS({CR("DSCR")},{CR("DSCR")},">0"),0)',M_X,
   "CFADS is EBITDA less cash tax. This is the figure a lender tests",bold=True,notew=66); r+=1
RR['AVGDSCR'] = r; line(ws,r,"Average DSCR",f'=IFERROR(AVERAGEIF({CR("DSCR")},">0"),0)',M_X,notew=66); r+=1
RR['MINYR'] = r; line(ws,r,"Year of minimum",
   f'=IFERROR(INDEX({CR("YEAR")},MATCH(D{RR["MINDSCR"]},{CR("DSCR")},0)),0)',M_INT,notew=66); r+=1
RR['BENCH'] = r; line(ws,r,"Benchmark",f"={a('COV')}",'0.00"x"',notew=66); r+=1
RR['HEAD'] = r; line(ws,r,"Headroom to benchmark",f"=D{RR['MINDSCR']}-{a('COV')}",M_X,notew=66); r+=1
RR['ISCOV'] = r; line(ws,r,"Benchmark is a sanction covenant?",f"={a('COVQ')}",None,
   "Where this is No, a figure below the benchmark is not a breach of anything",notew=66); r+=1
RR['MINECF'] = r; line(ws,r,"Lowest equity cash flow in the debt years",
   f"=MIN({CF}!${L('ECF')}${Y0+1}:${L('ECF')}${cfr(min(DEBT_YRS,YRS))})",M_RS,
   "What the promoter must fund if it turns negative",notew=66); r+=1
RR['EBITDSCR'] = r; line(ws,r,"Minimum DSCR, EBITDA basis",
   f'=IFERROR(_xlfn.MINIFS({CR("EBITDA")},{CR("DS")},">0")/_xlfn.MAXIFS({CR("DS")},{CR("DS")},">0"),0)',M_X,
   "Shown only for comparison with lenders who quote cover before tax",notew=66); r+=2
band(ws,r,"C.  RESERVES AND CASH TRAPS",5); r+=1
for lab,fm,fmt,nt in (("Largest monthly instalment",f"=MAX(Debt!$G${M0}:$G${M1})/100000",M_RS2,"Rs. Lakhs"),
    ("DSRA",f"={DSRA_CELL}",M_RS,"From the borrower's own funds at financial close"),
    ("DSRA balance at release",f"={DSRA_REL}",M_RS,
     "Deposit plus interest compounded to the end of the loan"),
    ("Contingency fund",f"={a('CONT')}*MAX(Debt!$G${M0}:$G${M1})/100000",M_RS,"Built from surplus"),
    ("Escrow balance",f"={a('ESC')}*MAX(Debt!$G${M0}:$G${M1})/100000",M_RS,None),
    ("Total cash held back",
     f"=({a('DSRA')}+{a('CONT')}+{a('ESC')})*MAX(Debt!$G${M0}:$G${M1})/100000",M_RS,None)):
    line(ws,r,lab,fm,fmt,nt,notew=66); r+=1
r+=1
band(ws,r,"D.  AGGREGATES OVER THE PROJECT LIFE",5); r+=1
AGG = {}
for lab,k,fmt,nt in (("Total generation, kWh","GEN",M_INT,None),("Total revenue","REV",M_RS,None),
    ("Total operating cost","OPEX",M_RS,None),("Total EBITDA","EBITDA",M_RS,None),
    ("Total interest","INT",M_RS,None),("Total tax depreciation","TDEP",M_RS,None),
    ("Total tax paid","TAX",M_RS,None),
    ("Total MAT paid","MATL",M_RS,"Nil in the concessional regime, where MAT cannot apply"),
    ("Total equity cash flow","ECF",M_RS,None)):
    AGG[k] = r; line(ws,r,lab,f"=SUM({CR(k)})",fmt,nt,notew=66); r+=1
r+=1
band(ws,r,"E.  PER UNIT",5); r+=1
RR['MARGIN'] = r; line(ws,r,"EBITDA margin, year 1",f"={CR('EBITDA',1)}/{CR('REV',1)}",M_PC,notew=66); r+=1
line(ws,r,"Revenue per kWh delivered",f"=SUM({CR('REV')})*100000/SUM({CR('GEN')})",M_RT,notew=66); r+=1
line(ws,r,"Cash opex per kWh",f"=SUM({CR('OPEX')})*100000/SUM({CR('GEN')})",M_RT,notew=66); r+=1
line(ws,r,"Capital cost per kWh",f"={a('PC')}*100000/SUM({CR('GEN')})",M_RT,"Undiscounted",notew=66); r+=1
RR['ALLIN'] = r; line(ws,r,"All-in cost per kWh",
   f"=({a('PC')}+SUM({CR('OPEX')})+SUM({CR('INT')}))*100000/SUM({CR('GEN')})",M_RT,
   "Capital plus operating cost plus interest. Compare with the contracted tariff",notew=66); r+=1
line(ws,r,"Contracted tariff",f"={a('TAR')}",M_RT,notew=66); r+=1
RET_LAST = r

# ───────────────────────────────── 6. SENSITIVITY ────────────────────────
# Each scenario is a complete mini-model: its own loss carry-forward and its
# own MAT block. A sensitivity that computes tax differently from the main
# sheet reports a different project, which is why the Checks sheet ties each
# base case back to the Returns sheet to four decimal places.
# Column keys for the two mini-models. Formulas below address a column by key,
# never by a hand-written letter: a letter written by hand is how a scenario
# ends up subtracting the MAT credit balance in place of the tax charge.
TKEYS = ["YEAR","_","REV","EBITDA","DSRAI","PBT","LBF","TAXABLE","LCF","NTAX","BDEP","BPBT",
         "MATL","MCBF","MCGEN","MCUSE","MCCF","TAX","CFADS","DSCR","ECF"]
CKEYS = ["YEAR","_","INS","EBITDA","DSRAI","OWDV","TDEP","PBT","LBF","TAXABLE","LCF","NTAX",
         "OBWDV","BDEP","BPBT","MATL","MCBF","MCGEN","MCUSE","MCCF","TAX","CFADS",
         "DSCR","ECF"]
TC = {k:(2+i) for i,k in enumerate(TKEYS)}
CC = {k:(2+i) for i,k in enumerate(CKEYS)}
def TL(k): return gcl(TC[k])
def CL(k): return gcl(CC[k])
TS = [round(P["tariff"]+d,3) for d in (-0.50,-0.25,0.0,0.25,0.50)]
PCB = (P["epc_ex_gst_l"]*(1+P["gst_rate"]) + P["fee_origination_l"]
       + P["fee_security_l"] + P["other_capex_l"])
CS = [round(PCB*f,2) for f in (0.94,0.97,1.00,1.04,1.09)]
w = {"A":2,"B":34,"C":3}
for i in range(4,26): w[gcl(i)] = 13
ws = sheet("Sensitivity", w)
title(ws,"SENSITIVITY",
  "Each scenario recalculates all years from its own input, carrying its own tax losses and its "
  "own MAT position. Debt is held at the base amount in the capital-cost block, so a change in "
  "cost falls on promoter equity. The workings sit below each summary table.","J")
band(ws,4,"A.  TARIFF  (Rs./kWh)",9)
ws.cell(5,2,"Metric").font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
ws.cell(5,2).fill = PatternFill("solid",fgColor=NAVY); ws.cell(5,2).border = BOX
for i,t in enumerate(TS):
    c = ws.cell(5,4+i,t); c.number_format = M_RT
    c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    c.fill = PatternFill("solid",fgColor=NAVY); c.alignment = Alignment(horizontal="center"); c.border = BOX
band(ws,12,"B.  TOTAL PROJECT COST  (Rs. Lakhs)",9)
ws.cell(13,2,"Metric").font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
ws.cell(13,2).fill = PatternFill("solid",fgColor=NAVY); ws.cell(13,2).border = BOX
for i,v in enumerate(CS):
    c = ws.cell(13,4+i,v); c.number_format = M_RS
    c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    c.fill = PatternFill("solid",fgColor=NAVY); c.alignment = Alignment(horizontal="center"); c.border = BOX

# ---- tariff workings -----------------------------------------------------
TB = {}; base_row = 100
for i,t in enumerate(TS):
    h = base_row + i*(YRS+8)
    ws.cell(h,2,f"WORKINGS   \u00b7   tariff Rs.{t:.3f}").font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    ws.cell(h+1,2,"Tariff").font = Font(name=FONT,size=9)
    c = ws.cell(h+1,4,t); c.number_format = M_RT
    c.font = Font(name=FONT,size=9,bold=True,color=BLUE)
    c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
    hdr(ws,h+2,["Year","","Revenue","EBITDA","DSRA interest","Taxable PBT","Loss b/f","Taxable","Loss c/f",
                "Normal tax","Book deprec.","Book PBT","MAT liability","MAT credit b/f",
                "MAT generated","MAT utilised","MAT credit c/f","Tax payable","CFADS",
                "DSCR","Equity CF"],2,22)
    ws.cell(h+3,2,0).font = Font(name=FONT,size=8)
    num(ws,h+3,TC["ECF"],f"=-({a('EQ')}+{DSRA_CELL}-{a('SDEP')})")
    for y in range(1,YRS+1):
        rr = h+3+y
        ws.cell(rr,2,y).font = Font(name=FONT,size=8)
        F = {
          "REV":    f"={CR('GEN',y)}*$D${h+1}*{CR('TAR',y)}/{a('TAR')}/100000",
          "EBITDA": f"={TL('REV')}{rr}-{CR('OPEX',y)}",
          "DSRAI":  f"={CR('DSRAI',y)}",
          "PBT":    f"={TL('EBITDA')}{rr}+{TL('DSRAI')}{rr}-{CR('INT',y)}-{CR('TDEP',y)}",
          "LBF":    (0.0 if y==1 else f"={TL('LCF')}{rr-1}"),
          "TAXABLE":f"=MAX(0,{TL('PBT')}{rr}-{TL('LBF')}{rr})",
          "LCF":    f"=IF({TL('PBT')}{rr}<0,{TL('LBF')}{rr}+ABS({TL('PBT')}{rr}),"
                    f"MAX(0,{TL('LBF')}{rr}-{TL('PBT')}{rr}))",
          "NTAX":   f"={TL('TAXABLE')}{rr}*{a('TAXR')}",
          "BDEP":   f"={CR('BDEP',y)}",
          "BPBT":   f"={TL('EBITDA')}{rr}+{TL('DSRAI')}{rr}-{CR('INT',y)}-{TL('BDEP')}{rr}",
          "MATL":   f'=IF({a("MATQ")}="Yes",MAX(0,{TL("BPBT")}{rr}*{a("MATR")}),0)',
          "MCBF":   (0.0 if y==1 else f"={TL('MCCF')}{rr-1}"),
          "MCGEN":  f"=MAX(0,{TL('MATL')}{rr}-{TL('NTAX')}{rr})",
          "MCUSE":  f"=MIN({TL('MCBF')}{rr},MAX(0,{TL('NTAX')}{rr}-{TL('MATL')}{rr}))",
          "MCCF":   f"={TL('MCBF')}{rr}+{TL('MCGEN')}{rr}-{TL('MCUSE')}{rr}",
          "TAX":    f"=MAX({TL('NTAX')}{rr},{TL('MATL')}{rr})-{TL('MCUSE')}{rr}",
          "CFADS":  f"={TL('EBITDA')}{rr}-{TL('TAX')}{rr}",
          "DSCR":   f"=IF({CR('DS',y)}>0,{TL('CFADS')}{rr}/{CR('DS',y)},0)",
          "ECF":    f"={TL('CFADS')}{rr}-{CR('DS',y)}"
                    f"+IF({TL('YEAR')}{rr}=CEILING({a('TERM')}/12,1),{DSRA_REL},0)",
        }
        for k,fm in F.items():
            num(ws,rr,TC[k],fm,(M_X if k=="DSCR" else M_RS),8)
    TB[i] = (h+3, h+3+YRS)
for i,t in enumerate(TS):
    y0,yl = TB[i]
    e, d, eb = TL("ECF"), TL("DSCR"), TL("EBITDA")
    rows = [("Equity IRR",f"=IFERROR(IRR(${e}${y0}:${e}${yl}),0)",M_PC2),
            ("Minimum DSCR",
             f'=IFERROR(_xlfn.MINIFS(${d}${y0+1}:${d}${yl},${d}${y0+1}:${d}${yl},">0"),0)',M_X),
            ("Year 1 EBITDA",f"=${eb}${y0+1}",M_RS),
            ("Lowest equity CF, debt years",
             f"=MIN(${e}${y0+1}:${e}${y0+min(DEBT_YRS,YRS)})",M_RS),
            ("Total equity cash flow",f"=SUM(${e}${y0+1}:${e}${yl})",M_RS)]
    for j,(lb,fm,ft) in enumerate(rows):
        rr = 6+j
        if i==0: ws.cell(rr,2,lb).font = Font(name=FONT,size=9.5)
        c = ws.cell(rr,4+i,fm); c.number_format = ft
        c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
        c.alignment = Alignment(horizontal="center"); c.border = BOX
        if abs(t-P["tariff"])<1e-9: c.fill = PatternFill("solid",fgColor=YELL)

# ---- project cost workings ----------------------------------------------
CB = {}; base_row2 = base_row + 5*(YRS+8) + 20
for i,v in enumerate(CS):
    h = base_row2 + i*(YRS+10)
    ws.cell(h,2,f"WORKINGS   \u00b7   project cost Rs.{v:,.2f} L").font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    ws.cell(h+1,2,"Total project cost").font = Font(name=FONT,size=9)
    c = ws.cell(h+1,4,v); c.number_format = M_RS
    c.font = Font(name=FONT,size=9,bold=True,color=BLUE)
    c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
    ws.cell(h+2,2,"Depreciation base").font = Font(name=FONT,size=9)
    num(ws,h+2,4,f'=IF({a("GSTQ")}="Yes",D{h+1}-{a("GSTA")},D{h+1})')
    ws.cell(h+3,2,"Equity at risk").font = Font(name=FONT,size=9)
    num(ws,h+3,4,f"=D{h+1}-{a('DEBT')}+{DSRA_CELL}-{a('SDEP')}")
    hdr(ws,h+4,["Year","","Insurance","EBITDA","DSRA interest","Opening WDV","Tax deprec.","Taxable PBT",
                "Loss b/f","Taxable","Loss c/f","Normal tax","Opening book WDV","Book deprec.",
                "Book PBT","MAT liability","MAT credit b/f","MAT generated","MAT utilised",
                "MAT credit c/f","Tax payable","CFADS","DSCR","Equity CF"],2,22)
    ws.cell(h+5,2,0).font = Font(name=FONT,size=8)
    num(ws,h+5,CC["ECF"],f"=-D{h+3}")
    for y in range(1,YRS+1):
        rr = h+5+y
        ws.cell(rr,2,y).font = Font(name=FONT,size=8)
        F = {
          "INS":    f"={a('INSR')}*$D${h+1}",
          "EBITDA": f"={CR('REV',y)}-{CR('OM',y)}-{CR('LAND',y)}-{CL('INS')}{rr}",
          "OWDV":   (f"=$D${h+2}" if y==1 else f"={CL('OWDV')}{rr-1}-{CL('TDEP')}{rr-1}"),
          "TDEP":   f"={CL('OWDV')}{rr}*{a('DEPR')}",
          "DSRAI":  f"={CR('DSRAI',y)}",
          "PBT":    f"={CL('EBITDA')}{rr}+{CL('DSRAI')}{rr}-{CR('INT',y)}-{CL('TDEP')}{rr}",
          "LBF":    (0.0 if y==1 else f"={CL('LCF')}{rr-1}"),
          "TAXABLE":f"=MAX(0,{CL('PBT')}{rr}-{CL('LBF')}{rr})",
          "LCF":    f"=IF({CL('PBT')}{rr}<0,{CL('LBF')}{rr}+ABS({CL('PBT')}{rr}),"
                    f"MAX(0,{CL('LBF')}{rr}-{CL('PBT')}{rr}))",
          "NTAX":   f"={CL('TAXABLE')}{rr}*{a('TAXR')}",
          "OBWDV":  (f"=$D${h+2}" if y==1 else f"={CL('OBWDV')}{rr-1}-{CL('BDEP')}{rr-1}"),
          "BDEP":   f"={CL('OBWDV')}{rr}*{a('BDEP')}",
          "BPBT":   f"={CL('EBITDA')}{rr}+{CL('DSRAI')}{rr}-{CR('INT',y)}-{CL('BDEP')}{rr}",
          "MATL":   f'=IF({a("MATQ")}="Yes",MAX(0,{CL("BPBT")}{rr}*{a("MATR")}),0)',
          "MCBF":   (0.0 if y==1 else f"={CL('MCCF')}{rr-1}"),
          "MCGEN":  f"=MAX(0,{CL('MATL')}{rr}-{CL('NTAX')}{rr})",
          "MCUSE":  f"=MIN({CL('MCBF')}{rr},MAX(0,{CL('NTAX')}{rr}-{CL('MATL')}{rr}))",
          "MCCF":   f"={CL('MCBF')}{rr}+{CL('MCGEN')}{rr}-{CL('MCUSE')}{rr}",
          "TAX":    f"=MAX({CL('NTAX')}{rr},{CL('MATL')}{rr})-{CL('MCUSE')}{rr}",
          "CFADS":  f"={CL('EBITDA')}{rr}-{CL('TAX')}{rr}",
          "DSCR":   f"=IF({CR('DS',y)}>0,{CL('CFADS')}{rr}/{CR('DS',y)},0)",
          "ECF":    f"={CL('CFADS')}{rr}-{CR('DS',y)}"
                    f"+IF({CL('YEAR')}{rr}=CEILING({a('TERM')}/12,1),{DSRA_REL},0)",
        }
        for k,fm in F.items():
            num(ws,rr,CC[k],fm,(M_X if k=="DSCR" else M_RS),8)
    CB[i] = (h+5, h+5+YRS)
for i,v in enumerate(CS):
    y0,yl = CB[i]
    e, d = CL("ECF"), CL("DSCR")
    rows = [("Equity IRR",f"=IFERROR(IRR(${e}${y0}:${e}${yl}),0)",M_PC2),
            ("Minimum DSCR",
             f'=IFERROR(_xlfn.MINIFS(${d}${y0+1}:${d}${yl},${d}${y0+1}:${d}${yl},">0"),0)',M_X),
            ("Equity at risk",f"=$D${y0-2}",M_RS),
            ("Gearing",f"={a('DEBT')}/$D${y0-4}",M_PC2),
            ("Rs. per kW",f"=$D${y0-4}*100000/{a('DC')}",'#,##0')]
    for j,(lb,fm,ft) in enumerate(rows):
        rr = 14+j
        if i==0: ws.cell(rr,2,lb).font = Font(name=FONT,size=9.5)
        c = ws.cell(rr,4+i,fm); c.number_format = ft
        c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
        c.alignment = Alignment(horizontal="center"); c.border = BOX
        if abs(v-round(PCB,2))<0.011: c.fill = PatternFill("solid",fgColor=YELL)
SENS_TBASE = TB[2]; SENS_CBASE = CB[2]

# ───────────────────────────────── 7. CHECKS ─────────────────────────────
ws = sheet("Checks", {"A":2,"B":58,"C":3,"D":16,"E":16,"F":12,"G":52})
title(ws,"RECONCILIATION CHECKS",
  "Each row recomputes a figure by a second route, or against the sanction documents, and compares. "
  "A green recalculation proves the formulas evaluate; these rows test whether they are right. "
  "Any FAIL means the model is internally inconsistent and must not be circulated.","G")
HD = 4
for i,t in enumerate(["Check","","Value A","Value B","Result","What it tests"]):
    c = ws.cell(HD,2+i,t); c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    c.fill = PatternFill("solid",fgColor=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="center",vertical="center",wrap_text=True)
ws.row_dimensions[HD].height = 26
_dy = min(DEBT_YRS, YRS)
_my = max(1, min(YRS, DEBT_YRS))
CHK = [
 ("Sources equal uses",f"={a('PC')}",f"={a('EQ')}+{a('DEBT')}","eq",M_RS,
  "Promoter equity plus debt funds the whole project cost"),
 ("Project cost ties to its components",f"={a('PC')}",
  f"={a('EPCX')}*(1+{a('GST')})+{a('FEEL')}+{a('FEEM')}+{a('OTHC')}","eq",M_RS,None),
 ("Promoter margin clears the required floor",f"={a('MARGA')}",f"={a('MARG')}","ge",M_PC2,
  "The sanction floor is a minimum. Value B is that floor; the test is greater than or equal"),
 ("Depreciation base follows the GST answer",f"={a('DEPB')}",
  f'=IF({a("GSTQ")}="Yes",{a("EPCX")}+{a("FEEL")}+{a("FEEM")}+{a("OTHC")},{a("PC")})',"eq",M_RS,None),
 *([("Repayment blocks total the loan",f"=Debt!F{BT_T}/100000",f"={a('DEBT')}","near",M_RS,
   "Lenders' own tables often carry a few rupees of rounding; B is a tolerance")]
   if MODE == "Schedule" else
   [("Instalment amortises the loan over the tenor",
     f"=SUM(Debt!$E${M0}:$E${M1})/100000",f"={a('DEBT')}","near",M_RS,
     "Level annuity. The monthly principal column must retire the whole loan")]),
 ("Principal instalments match the term less moratorium",
  f"=SUMPRODUCT((Debt!$E${M0}:$E${M1}>0)*1)",f"={a('NEMI')}","eq",M_INT,None),
 ("No principal during the moratorium",
  f"=SUMIFS(Debt!$E${M0}:$E${M1},Debt!$B${M0}:$B${M1},\"<=\"&{a('MOR')})",0.0,"eq",M_RS,None),
 ("Loan amortises to nil",f"=ABS(Debt!H{M1})",100.0,"le",M_RU,
  "Closing balance at the final instalment, in rupees. B is a rounding tolerance"),
 ("First instalment interest ties to the rate",f"=Debt!F{M0}",
  f"={a('DEBT')}*100000*{a('INT')}/12","eq",M_RU,None),
 ("Annual interest ties to the monthly table",f"=SUM(Debt!$K${AY}:$K${AY+DEBT_YRS-1})",
  f"=SUM(Debt!$F${M0}:$F${M1})/100000","eq",M_RS,None),
 ("Annual principal ties to the loan",f"=SUM(Debt!$L${AY}:$L${AY+DEBT_YRS-1})",
  f"={a('DEBT')}","near",M_RS,None),
 ("Tax WDV reconciles to the base",
  f"=Depreciation!E{D0+YRS}+SUM(Depreciation!D{D0+1}:D{D0+YRS})",f"={a('DEPB')}","eq",M_RS,
  "Closing written-down value plus cumulative depreciation equals the depreciable base"),
 ("Book WDV reconciles to the base",
  f"=Depreciation!I{D0+YRS}+SUM(Depreciation!H{D0+1}:H{D0+YRS})",f"={a('DEPB')}","eq",M_RS,None),
 ("Depreciation is charged in every year",f"=SUM(Depreciation!D{D0+1}:D{D0+YRS})",1.0,"ge",M_RS,
  "Guards against a toggle that returns nil instead of the normal rate. B is a floor"),
 ("Year 1 revenue ties to generation times tariff",f"={CR('REV',1)}",
  f"={CR('GEN',1)}*{CR('TAR',1)}/100000","eq",M_RS,None),
 ("Year 1 EBITDA ties to revenue less opex",f"={CR('EBITDA',1)}",
  f"={CR('REV',1)}-{CR('OPEX',1)}","eq",M_RS,None),
 ("Year 1 opex ties to its three components",f"={CR('OPEX',1)}",
  f"={CR('OM',1)}+{CR('LAND',1)}+{CR('INS',1)}","eq",M_RS,None),
 ("O&M applies the chosen capacity basis",f"={CR('OM',1)}",
  f"={a('OM')}*{a('OMKW')}/100000","eq",M_RS,"DC or AC, as set on the Assumptions sheet"),
 ("Year 1 loss carries forward in full",f"={CR('LBF',2)}",f"=-{CR('PBT',1)}","eq",M_RS,
  "A patched engine once destroyed the first two years of losses. This row catches that"),
 ("No tax charged where taxable income is nil",
  f"=SUMPRODUCT(({CR('TAXABLE')}=0)*({CR('TAX')}>{CR('MATL')}+0.01))",0.0,"eq",M_INT,
  "Counts years taxed with no taxable income and no MAT floor. Must be nil in every regime"),
 ("Unlevered tax is never below the tax actually paid",
  f"=SUMPRODUCT(({CR('UTAX')}<{CR('TAX')}-0.01)*1)",0.0,"eq",M_INT,
  "Counts years where the unlevered charge falls below the levered one. Removing an "
  "interest deduction can only raise taxable income, so a single year here means the "
  "two blocks have drifted apart"),
 ("Project return is measured without the interest shield",
  f"=SUMPRODUCT(({CR('PCF')}-({CR('EBITDA')}-{CR('UTAX')}))^2)",0.0,"eq",M_RS,
  "Project cash flow must be EBITDA less the unlevered tax. Setting it to CFADS, which "
  "deducts interest before tax, reports a financing benefit inside the asset's own return "
  "and counts it again in the equity return"),
 ("Year 1 is shielded by depreciation",f"={CR('TAX',1)}",0.0,"eq",M_RS,
  "A first-year tax charge on a project carrying accelerated depreciation is a formula fault"),
 ("MAT behaves per the regime",f"=SUM({CR('MATL')})",0.0,
  ("eq" if P["regime"]=="Concessional" else "ge"),M_RS,
  "Nil in the concessional regime, where s.115JB cannot apply. Positive in the normal regime"),
 (f"Tax payable ties to the MAT comparison, year {YRS}",f"={CR('TAX',YRS)}",
  f"=MAX({CR('NTAX',YRS)},{CR('MATL',YRS)})-{CR('MCUSE',YRS)}","eq",M_RS,None),
 (f"CFADS equals EBITDA less cash tax, year {YRS}",f"={CR('CFADS',YRS)}",
  f"={CR('EBITDA',YRS)}-{CR('TAX',YRS)}","eq",M_RS,
  "Cover is tested after tax, not on EBITDA"),
 (f"Debt service ties to the Debt sheet, year {_my}",f"={CR('DS',_my)}",
  f"=Debt!M{AY+_my-1}","eq",M_RS,None),
 (f"Equity CF equals CFADS less debt service, year {_my}",f"={CR('ECF',_my)}",
  f"={CR('CFADS',_my)}-{CR('DS',_my)}"
  + (f"+{DSRA_REL}" if _my==DEBT_YRS else ""),"eq",M_RS,None),
 ("DSRA released equals the deposit plus its accumulated interest",
  f"={DSRA_REL}",f"={DSRA_CELL}+SUM({CR('DSRAI')})","eq",M_RS,
  "Interest compounds inside the lien-marked deposit; nothing is released twice or lost"),
 ("DSRA interest stays out of CFADS",f"={CR('CFADS',1)}",
  f"={CR('EBITDA',1)}-{CR('TAX',1)}","eq",M_RS,
  "The deposit is lien-marked, so its interest is not cash available to service debt"),
 ("Cumulative equity CF ties to the column",f"={CF}!${L('CUM')}${cfr(YRS)}",
  f"=SUM({CF}!${L('ECF')}${Y0}:${L('ECF')}${cfr(YRS)})","eq",M_RS,None),
 ("Sensitivity base tariff reproduces the model",f"=Sensitivity!F6",
  f"=Returns!D{RR['EIRR']}","near2",M_PC2,
  "Tolerance 0.02 bp. A loose tolerance here hides a scenario that computes tax differently"),
 ("Sensitivity base cost reproduces the model",f"=Sensitivity!F14",
  f"=Returns!D{RR['EIRR']}","near2",M_PC2,None),
]
r = HD+1
for i,(lab,fa,fb,op,fmt,note) in enumerate(CHK):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9)
    for cc,v in ((4,fa),(5,fb)):
        c = ws.cell(r,cc,v); c.number_format = fmt; c.font = Font(name=FONT,size=9)
        c.border = BOX; c.alignment = Alignment(horizontal="right")
    test = {"eq":   f'=IF(ABS(D{r}-E{r})<0.01,"PASS","FAIL")',
            "near": f'=IF(ABS(D{r}-E{r})<0.05,"PASS","FAIL")',
            "near2":f'=IF(ABS(D{r}-E{r})<0.0002,"PASS","FAIL")',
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

# ───────────────────────────────── 8. SUMMARY ────────────────────────────
ws = sheet("Summary", {"A":2,"B":44,"C":3,"D":17,"E":64})
title(ws,f"{P['spv'].upper()}   \u00b7   PROJECT SUMMARY",
  f"{P['dc_kw']/1000:.1f} MWp {P['project_type'].lower()} solar at {P['site']}. {P['scheme']}, "
  f"{P['ppa_years']}-year PPA with {P['offtaker']}. Every figure on this page is calculated from "
  "the Assumptions sheet.","E")
r = 4; band(ws,r,"THE PROJECT",5); r+=1
for lab,fm,ft,nt in (("DC capacity",f"={a('DC')}",M_INT,"kW"),("AC capacity",f"={a('AC')}",M_INT,"kW"),
   ("Year 1 generation",f"={CR('GEN',1)}",M_INT,"kWh"),
   ("Contracted tariff",f"={a('TAR')}",M_RT,"Rs./kWh"),
   ("Leased land",f"={a('LANDA')}",'#,##0.000',"acres")):
    line(ws,r,lab,fm,ft,nt); r+=1
r+=1; band(ws,r,"HOW IT IS FUNDED",5); r+=1
for lab,fm,ft,nt in (("EPC contract, ex-GST",f"={a('EPCX')}",M_RS,"Rs. Lakhs"),
   ("GST on EPC",f"={a('GSTA')}",M_RS,"Rs. Lakhs, capitalised where not creditable"),
   ("Capitalised fees and duties",f"={a('FEEL')}+{a('FEEM')}",M_RS,"Rs. Lakhs"),
   ("Total project cost",f"={a('PC')}",M_RS,"Rs. Lakhs"),
   ("Term loan",f"={a('DEBT')}",M_RS,"Rs. Lakhs"),
   ("Promoter equity",f"={a('EQ')}",M_RS,"Rs. Lakhs"),
   ("DSRA",f"={DSRA_CELL}",M_RS,"Rs. Lakhs"),
   ("DSRA at release",f"={DSRA_REL}",M_RS,"Rs. Lakhs, deposit plus accumulated interest"),
   ("Total equity at risk",f"=Returns!D{RR['EAR']}",M_RS,"Rs. Lakhs"),
   ("Promoter margin achieved",f"={a('MARGA')}",M_PC2,None),
   ("Margin test",f"={a('MTEST')}",None,"Against the sanction floor"),
   ("Gearing",f"={a('GEAR')}",M_PC2,None),
   ("Interest rate",f"={a('INT')}",M_PC2,None),
   ("Loan term",f"={a('TERM')}",M_INT,"months, including the moratorium")):
    line(ws,r,lab,fm,ft,nt); r+=1
r+=1; band(ws,r,"WHAT IT EARNS",5); r+=1
for lab,fm,ft,nt in (("Year 1 revenue",f"={CR('REV',1)}",M_RS,"Rs. Lakhs"),
   ("Year 1 operating cost",f"={CR('OPEX',1)}",M_RS,"Rs. Lakhs"),
   ("Year 1 EBITDA",f"={CR('EBITDA',1)}",M_RS,"Rs. Lakhs"),
   ("EBITDA margin",f"=Returns!D{RR['MARGIN']}",M_PC,None),
   ("Lifetime revenue",f"=SUM({CR('REV')})",M_RS,"Rs. Lakhs")):
    line(ws,r,lab,fm,ft,nt); r+=1
r+=1; band(ws,r,"WHAT IT RETURNS",5); r+=1
line(ws,r,"Project IRR",f"=Returns!D{RR['PIRR']}",M_PC2,"Post-tax, unlevered",bold=True); r+=1
line(ws,r,"Equity IRR",f"=Returns!D{RR['EIRR']}",M_PC2,"Post-tax, levered",bold=True); r+=1
line(ws,r,"Equity cash multiple",f"=Returns!D{RR['MULT']}",'0.00"x"',None); r+=1
line(ws,r,"Equity payback",f"=Returns!D{RR['PAYB']}",'#,##0" years"',None); r+=1
line(ws,r,"Equity NPV at hurdle",f"=Returns!D{RR['NPV']}",M_RS,"Rs. Lakhs"); r+=2
band(ws,r,"DEBT SERVICE COVER",5); r+=1
line(ws,r,"Minimum DSCR",f"=Returns!D{RR['MINDSCR']}",M_X,"CFADS basis",bold=True); r+=1
line(ws,r,"Average DSCR",f"=Returns!D{RR['AVGDSCR']}",M_X,None); r+=1
line(ws,r,"Year of minimum",f"=Returns!D{RR['MINYR']}",M_INT,None); r+=1
line(ws,r,"Benchmark",f"={a('COV')}",'0.00"x"',None); r+=1
line(ws,r,"Benchmark is a sanction covenant?",f"={a('COVQ')}",None,None); r+=1
line(ws,r,"Lowest equity cash flow, debt years",f"=Returns!D{RR['MINECF']}",M_RS,
     "Rs. Lakhs. Negative means the promoter funds the gap"); r+=2
band(ws,r,"TAX",5); r+=1
line(ws,r,"Regime",f"={a('REG')}",None,"s.200 of the Income-tax Act 2025, formerly s.115BAA"); r+=1
line(ws,r,"Income tax rate",f"={a('TAXR')}",M_PC2,None); r+=1
line(ws,r,"Does MAT apply?",f"={a('MATQ')}",None,"MAT cannot apply alongside the concessional rate"); r+=1
line(ws,r,"Depreciation rate",f"={a('DEPR')}",M_PC,None); r+=1
line(ws,r,"First year of tax",
     f'=IFERROR(INDEX({CR("YEAR")},MATCH(TRUE,INDEX({CR("TAX")}>0,0),0)),"none")',M_INT,None); r+=1
line(ws,r,"Total tax over the life",f"=Returns!D{AGG['TAX']}",M_RS,"Rs. Lakhs"); r+=1
line(ws,r,"Total MAT paid",f"=Returns!D{AGG['MATL']}",M_RS,"Rs. Lakhs"); r+=1
line(ws,r,"Reconciliation checks",f"=Checks!F{CHK_SUM}",None,None); r+=1
SUM_LAST = r

# ───────────────────────────────── 9. COVER ──────────────────────────────
ws = sheet("Cover", {"A":2,"B":30,"C":3,"D":24,"E":60})
_covw = 30+3+24+60
ws.sheet_view.zoomScale = 100
for rr in range(1,5):
    for c in range(1,8): ws.cell(rr,c).fill = PatternFill("solid",fgColor=NAVY)
ws["B2"] = P["spv"].replace(" Private Limited","").upper()
ws["B2"].font = Font(name=FONT,size=22,bold=True,color="FFFFFF")
ws["B3"] = (f"Project finance model  ·  {P['dc_kw']/1000:.1f} MWp "
            f"{P['project_type'].lower()} solar  ·  {P['site']}")
ws["B3"].font = Font(name=FONT,size=10.5,color="D8E2EC")
ws.row_dimensions[2].height = 32; ws.row_dimensions[3].height = 18
r = 6
def cband(row, text):
    ws.cell(row,2,text).font = Font(name=FONT,size=9.5,bold=True,color="FFFFFF")
    for c in range(2,6): ws.cell(row,c).fill = PatternFill("solid",fgColor=NAVY)
    ws.row_dimensions[row].height = 16
cband(r,"PROJECT"); r+=1
for lab,val in (("Borrower",P["spv"]),("Corporate guarantor",P["guarantor"]),
   ("Scheme",P["scheme"]),("Off-taker",P["offtaker"]),("Lender",P["lender"]),
   ("Sanction",P["sanction_ref"]),("Facility",P["facility_ref"]),
   ("DPR",P["dpr_ref"]),("COD",P["cod"])):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5,color=GREY)
    c = ws.cell(r,4,val); c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    ws.merge_cells(start_row=r,start_column=4,end_row=r,end_column=5); r+=1
r+=1; cband(r,"HEADLINE"); r+=1
for lab,fm,ft in (("Project cost, Rs. Lakhs",f"={a('PC')}",M_RS),
   ("Term loan, Rs. Lakhs",f"={a('DEBT')}",M_RS),
   ("Equity at risk, Rs. Lakhs",f"=Returns!D{RR['EAR']}",M_RS),
   ("Year 1 EBITDA, Rs. Lakhs",f"={CR('EBITDA',1)}",M_RS),
   ("Project IRR",f"=Returns!D{RR['PIRR']}",M_PC2),
   ("Equity IRR",f"=Returns!D{RR['EIRR']}",M_PC2),
   ("Minimum DSCR",f"=Returns!D{RR['MINDSCR']}",M_X),
   ("Reconciliation checks",f"=Checks!F{CHK_SUM}",None)):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5,color=GREY)
    c = ws.cell(r,4,fm)
    if ft: c.number_format = ft
    c.font = Font(name=FONT,size=11,bold=True,color=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="right"); r+=1
r+=1; cband(r,"CONTENTS"); r+=1
for nm,desc in (("Summary","One page: the project, how it is funded, what it returns, cover and tax."),
   ("Assumptions","Every input. Blue on cream is an input; black is calculated."),
   ("Debt","Monthly schedule as sanctioned, with the annual summary and the reserve requirements."),
   ("Depreciation","Tax written-down value and book written-down value side by side."),
   ("Cash Flow","Full life, with tax loss carry-forward and a complete MAT block."),
   ("Returns","IRR, cover on both bases, reserves, aggregates and cost per kWh."),
   ("Sensitivity","Tariff and capital cost, each scenario a complete live recalculation."),
   ("Checks",f"{CHK_N} reconciliations. Each recomputes a figure by a second route.")):
    ws.cell(r,2,nm).font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    ws.cell(r,4,desc).font = Font(name=FONT,size=8.5,color=GREY)
    ws.cell(r,4).alignment = Alignment(wrap_text=True,vertical="center")
    ws.merge_cells(start_row=r,start_column=4,end_row=r,end_column=5)
    ws.row_dimensions[r].height = max(24, wrap_height(desc, 24+60, 8.5)); r+=1
r+=1; cband(r,"HOW TO READ IT"); r+=1
for t in ("Blue text on a cream fill is an input. Change it and the whole model moves.",
   "Black text is a formula within the sheet; green text is a link to another sheet.",
   "All money is in Rs. Lakhs unless the row says otherwise. The monthly debt table is in rupees.",
   "Debt service cover is computed on CFADS, being EBITDA less cash tax, which is what a lender tests.",
   "Where the Assumptions sheet records the DSCR benchmark as not a covenant, a figure below it is "
   "not a breach of anything."):
    ws.cell(r,2,"\u2022  "+t).font = Font(name=FONT,size=8.5,color=GREY)
    ws.cell(r,2).alignment = Alignment(wrap_text=True,vertical="top")
    ws.merge_cells(start_row=r,start_column=2,end_row=r,end_column=5)
    ws.row_dimensions[r].height = wrap_height("\u2022  "+t, _covw, 8.5, pad=5.0); r+=1
r+=1
ws.cell(r,2,f"Prepared by {P['parent']}  ·  {P['version']}  ·  {P['model_date']}").font = \
    Font(name=FONT,size=8.5,color=GREY); r+=1
ws.cell(r,2,"Projections rest on stated assumptions and are not a forecast. Generation, tariff "
  "receipts, interest rates and operating costs will differ from the figures modelled. This workbook "
  "requires independent professional review before it is used in a financing or investment decision.")\
  .font = Font(name=FONT,size=8,color=GREY)
ws.cell(r,2).alignment = Alignment(wrap_text=True,vertical="top")
ws.merge_cells(start_row=r,start_column=2,end_row=r+1,end_column=5)
_dh = wrap_height(ws.cell(r,2).value, _covw, 8.0, pad=4.0)
ws.row_dimensions[r].height = _dh/2 + 1
ws.row_dimensions[r+1].height = _dh/2 + 1
COV_LAST = r+2

# ───────────────────────────────── 10. FINISH ────────────────────────────
order = ["Cover","Summary","Assumptions","Debt","Depreciation","Cash Flow","Returns","Sensitivity","Checks"]
wb._sheets = [wb[n] for n in order]; wb.active = 0
AREA = {"Cover":f"B1:E{COV_LAST}", "Summary":f"B1:E{SUM_LAST}", "Assumptions":f"B1:E{ASM_LAST}",
        "Debt":f"B1:P{MT+8}", "Depreciation":f"B1:J{DT}", "Cash Flow":f"B1:{LASTC}{TR}",
        "Returns":f"B1:E{RET_LAST}", "Sensitivity":f"B1:X{base_row2+5*(YRS+10)}",
        "Checks":f"B1:G{CHK_SUM}"}
TITLES = {"Debt":f"{MH+1}:{MH+1}", "Cash Flow":f"{CH}:{CH}", "Checks":f"{HD}:{HD}",
          "Depreciation":f"{DH}:{DH}"}
for ws in wb.worksheets:
    n = ws.title
    ws.page_setup.orientation = ("landscape" if n in ("Cash Flow","Debt","Sensitivity") else "portrait")
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.page_margins.header = ws.page_margins.footer = 0.25
    ws.print_area = AREA[n]
    if n in TITLES: ws.print_title_rows = TITLES[n]
    ws.oddFooter.left.text = f"{P['spv']}  |  Financial model {P['version']}"
    ws.oddFooter.left.size = 7; ws.oddFooter.left.color = GREY
    ws.oddFooter.right.text = "&A  |  Page &P of &N"
    ws.oddFooter.right.size = 7; ws.oddFooter.right.color = GREY
    if n != "Cover": ws.sheet_view.zoomScale = 90
wb.calculation.fullCalcOnLoad = True
wb.save(P["outfile"])

REFS = dict(R=R, RR=RR, AGG=AGG, CIDX=CIDX, Y0=Y0, TR=TR, D0=D0, DT=DT, AY=AY, AT=AT,
            M0=M0, M1=M1, MT=MT, BT0=BT0, BT1=BT1, BT_T=BT_T, D_EMI=D_EMI, D_MODE=D_MODE, CHK_SUM=CHK_SUM, CHK_N=CHK_N,
            DSRA_CELL=DSRA_CELL, DSRA_REL=DSRA_REL, YRS=YRS, TERM=TERM, DEBT_YRS=DEBT_YRS, MODE=MODE,
            SENS_TBASE=SENS_TBASE, SENS_CBASE=SENS_CBASE, outfile=P["outfile"], P=P)
json.dump(REFS, open("/tmp/solar_model_refs.json","w"), default=str)
print(f"built {P['outfile']}")
print(f"  sheets {len(order)} | checks {CHK_N} | repayment mode {MODE} | years {YRS} | term {TERM}m")
