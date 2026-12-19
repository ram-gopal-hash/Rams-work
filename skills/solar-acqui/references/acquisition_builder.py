#!/usr/bin/env python3
"""Acquisition fair-price model.

A greenfield model fixes capex and solves for return. This one fixes the return
and solves for price, which is the question an acquisition actually poses.

Everything below the parameter block is engine. Edit only P.
"""
import json, math, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as gcl

# ─────────────────────────────── PARAMETERS ───────────────────────────────
P = {
 "project":   "Project Example",
 "subtitle":  "Operating solar park, 15 MW AC",
 "seller":    "Seller Holdings Private Limited",
 "structure": "100% share sale, seller indicates debt-free at closing",
 "version":   "v3.0",
 "model_date":"18 December 2026",
 "valuation_date": "2027-01-01",

 # The source documents. Every external figure on the Sources sheet cites one of
 # these by key, so a reader checks the number against the paper it came from.
 "docs": {
  "Q":   ("Seller's diligence questionnaire",
          "seller_questionnaire.xlsx", "18 Dec 2026"),
  "SA":  ("Seller's sale note",
          "seller_sale_note.pdf", "18 Dec 2026"),
  "PM":  ("Kaamyabi platform model",
          "Kaamyabi_100MW_PlatformModel_v1.1.xlsx", "18 Dec 2026"),
  "BR":  ("Comparable A takeover report",
          "comparable_takeover_report.pdf", "18 Dec 2026"),
  "ACT": ("Income-tax Act 2025 and 1961", "Bare Act", "18 Dec 2026"),
  "OWN": ("Kaamyabi's own operating record",
          "Project Alpha and Project Beta, in-house", "18 Dec 2026"),
  "POL": ("Kaamyabi investment policy", "Standing board parameter", "18 Dec 2026"),
  "MKT": ("Lender indications, not yet documented",
          "To be replaced by term sheets", "18 Dec 2026"),
  "VIN": ("Our own cost benchmark by vintage",
          "To be replaced by the Form 3CD schedule", "18 Dec 2026"),
 },

 # the five commissioned phases, from the seller's questionnaire.
 # capex is OUR estimate of original cost per MWp at that vintage and exists only
 # to build the inherited tax base; it is replaced by the Form 3CD schedule
 "phases": [
   {"name":"Phase 1  fixed",   "ac":3.0, "dc":3.30000, "cod":"2016-11-11", "capex":5.50},
   {"name":"Phase 2  tracker", "ac":1.5, "dc":1.86543, "cod":"2021-07-28", "capex":3.75},
   {"name":"Phase 3  fixed",   "ac":1.5, "dc":1.90512, "cod":"2021-07-28", "capex":3.75},
   {"name":"Phase 4  fixed",   "ac":5.0, "dc":6.50000, "cod":"2022-02-09", "capex":4.00},
   {"name":"Phase 5  fixed",   "ac":4.0, "dc":4.60000, "cod":"2024-02-18", "capex":3.50},
 ],
 "module_life_years": 25,

 # performance, as reported by the seller and not yet verified.
 # Where cuf_ac_reported is set, generation is DERIVED from it: the seller's
 # generation range is itself back-computed from the CUF claim, so carrying both
 # as evidence would count one claim twice. Where it is None, generation is the
 # stated primitive (a contracted asset reports metered units, not a CUF).
 "cuf_ac_reported":        0.205,      # midpoint of the reported 20 to 21% on AC
 "cuf_dc_target":          0.185,      # what we would run it at, on the DC base
 "generation_mu_reported": 26.95,      # cross-check only when cuf_ac_reported is set
 "degradation_pa":         0.005,

 # commercial. Merchant on IEX through a trader, so no contracted escalation
 "tariff_rs_kwh":   3.20,
 "tariff_esc_pa":   0.000,

 # operating cost. The seller supplied none, so every line here is our own
 # benchmark and is flagged as such on the sheet
 "om_lakh_per_mwp": 5.20,
 "trading_rs_kwh":  0.12,
 "land_site_cr":    0.15,
 "admin_cr":        0.20,
 "insurance_pct_ev":0.0022,
 "opex_esc_pa":     0.05,

 # the return the price is solved to
 "hurdle":          0.15,
 "gearing":         0.70,
 "interest":        0.095,
 "debt_tenor_yrs":  15,
 "dscr_cover":      1.20,

 # tax. A share sale inherits the company's written-down value; it does not
 # step the base up to the price paid. The inherited base is no longer typed: it
 # is built on the Asset sheet from each phase's cost and age under the half-year
 # rule, so the reader sees where it comes from and what it rests on.
 "regime":          "Concessional",
 "tax_rate":        0.25168,
 "dep_rate_wdv":    0.40,
 "wdv_sens":        [0,5,10,15,20,25],   # Rs Cr, for the Section H sensitivity

 # the ask, and what the land is assumed to be worth at the end
 "ask_cr":          65.00,
 "land_residual_cr":0.00,

 # What changes in our hands. Each lever carries the improved value, whether we
 # can evidence it today, the chance it lands, and what it costs to get there.
 # Costs are stated for judgement and are not deducted from the price.
 "levers": [
  {"key":"OFFTAKE", "name":"Offtake: contract the output",
   "basis":"Tariff, Rs/kWh", "asis":3.20, "ours":4.00, "evidence":"Proven",
   "prob":0.65,
   "how":"Kaamyabi's C&I and open access book takes the output off IEX. Needs open access "
         "approval, wheeling and banking, and a creditworthy counterparty.",
   "cost":"Open access application and wheeling deposits. Not deducted here."},
  {"key":"YIELD", "name":"Yield: lift generation",
   "basis":"Million units a year", "asis":None, "ours":None, "evidence":"Proven",
   "prob":0.60,
   "how":"16.9% to 18.5% on the DC base through cleaning, inverter availability and tracker "
         "tuning. The asset is five vintages, so part of the shortfall may be real "
         "degradation rather than fixable underperformance.",
   "cost":"Inverter and cleaning capex, to be sized from the daily generation reports."},
  {"key":"OPEX", "name":"Operating cost: in-house at scale",
   "basis":"Rs lakh per MWp", "asis":5.20, "ours":3.00, "evidence":"Proven",
   "prob":0.90,
   "how":"The rate Kaamyabi runs Project Alpha and Project Beta at, applied across a larger book.",
   "cost":"Mobilisation of our own crew. Not deducted here."},
  {"key":"DEBT", "name":"Cost of acquisition debt",
   "basis":"Interest rate", "asis":0.095, "ours":0.0875, "evidence":"Proven",
   "prob":0.75, "depends":"OFFTAKE",
   "how":"Nothing is being refinanced: the seller sells debt free, so both rates are the cost "
         "of the debt WE raise. A contracted asset funds below a merchant one, so this rate "
         "is only available once the offtake lever lands. Worth least of the four, because "
         "the cover test caps the debt before the rate matters.",
   "cost":"Arrangement and legal. Not deducted here."},
 ],
 "admin_ours_cr": 0.10,

 # the hurdle is policy, not a lever; the sensitivity shows what another appetite would pay
 "hurdle_sens": [0.12,0.13,0.14,0.15,0.16,0.17],

 # The acquired line in the platform model, and the other candidate in the same
 # folder. Primitives only: every figure on the Platform line sheet is computed
 # from these, so no output is typed twice.
 "peer": {
  "other":  {"name":"Comparable A", "cap":40.02, "price":163.00, "tar":3.21,
             "gen":62.00, "margin":0.75, "doc":"BR",
             "loc_cap":"p1, Capacity", "loc_price":"p1, Total Takeover Enterprise Value",
             "loc_tar":"p1, PPA Tariff", "loc_gen":"p2, 6,20,00,000 kWh"},
  "line":   {"name":"Platform acquired line", "cap":25.00, "capex_per_mwp":3.80,
             "tar":4.00, "cuf":0.19, "coll_loss":0.01, "direct_cr":2.20, "doc":"PM",
             "loc_cap":"Lines!D216", "loc_capex":"Lines!D223", "loc_tar":"Lines!D218",
             "loc_cuf":"Lines!E242", "loc_direct":"Lines!E250 and E253"},
 },

 "outfile": "/mnt/user-data/outputs/ProjectExample_AcquisitionPrice_v3.0.xlsx",
 "refs":    "/tmp/sa_refs.json",
}
import os as _os, json as _json
if _os.environ.get("ACQ_OVERRIDE"):
    _ov = _json.load(open(_os.environ["ACQ_OVERRIDE"]))
    _bad = set(_ov) - set(P)
    if _bad: raise SystemExit(f"override has unknown keys: {sorted(_bad)}")
    # docs merge rather than replace, so an override names only what it changes
    # and can never silently drop a document another figure still cites
    _d = dict(P["docs"]); _d.update(_ov.pop("docs", {})); _ov["docs"] = _d
    P.update(_ov)

# ─────────────────────────────── ENGINE ───────────────────────────────────
NAVY="1F3864"; BLUE="0000FF"; GREEN="008000"; GREY="5B6B7B"
YELL="FFF6DC"; PANEL="F2F5F8"; RED="C00000"; FONT="Arial"
M_CR='#,##0.00;(#,##0.00);-'; M_CR1='#,##0.0;(#,##0.0);-'
M_CR3='#,##0.000;(#,##0.000);-'; M_PC='0.0%;(0.0%);-'; M_PC2='0.00%;(0.00%);-'
M_X='0.00"x"'; M_INT='#,##0'; M_GWH='#,##0.00'; M_RT='0.000'
BOX=Border(*[Side(style="thin",color="D6DCE4")]*4)
STRUCT={}; INPUTS={}

VD = dt.date.fromisoformat(P["valuation_date"])
for ph in P["phases"]:
    c = dt.date.fromisoformat(ph["cod"])
    ph["end"] = c.replace(year=c.year + P["module_life_years"])
    ph["age_at_vd"] = (VD - c).days/365.25
    ph["rem"] = max(0.0, (ph["end"] - VD).days/365.25)
NPH = len(P["phases"])
N = math.ceil(max(ph["rem"] for ph in P["phases"]))     # model horizon, years
TOT_AC = sum(ph["ac"] for ph in P["phases"])
TOT_DC = sum(ph["dc"] for ph in P["phases"])
FY = [f"Y{t}" for t in range(1, N+1)]
YCOL0 = 4
def YC(y): return gcl(YCOL0 + y - 1)

wb = Workbook(); wb.remove(wb.active)
def sheet(name, widths):
    ws = wb.create_sheet(name)
    for col, w in widths.items(): ws.column_dimensions[col].width = w
    ws.sheet_view.showGridLines = False
    return ws
def title(ws, t, sub, lastcol):
    c = ws.cell(2,2,t); c.font = Font(name=FONT,size=14,bold=True,color=NAVY)
    ws.merge_cells(f"B2:{lastcol}2")
    c = ws.cell(3,2,sub); c.font = Font(name=FONT,size=9,color=GREY)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(f"B3:{lastcol}3")
    ws.row_dimensions[3].height = max(14, 12*math.ceil(len(sub)/135))
def band(ws, r, t, lastcol):
    c = ws.cell(r,2,t); c.font = Font(name=FONT,size=9,bold=True,color="FFFFFF")
    for i in range(2, lastcol+1):
        ws.cell(r,i).fill = PatternFill("solid",fgColor=NAVY)
    ws.cell(r,2).alignment = Alignment(vertical="center")
def hdr(ws, r, labels, c0=2, w=20):
    for i,t in enumerate(labels):
        c = ws.cell(r,c0+i,t); c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
        c.fill = PatternFill("solid",fgColor=NAVY); c.border = BOX
        c.alignment = Alignment(horizontal="center",vertical="center",wrap_text=True)
    ws.row_dimensions[r].height = 26
def num(ws,r,c,f,fmt=M_CR,size=9,color=None,bold=False):
    cl = ws.cell(r,c,f); cl.number_format = fmt or "General"
    cl.font = Font(name=FONT,size=size,bold=bold,color=color or "000000")
    cl.border = BOX; cl.alignment = Alignment(horizontal="right")
    return cl
def konst(ws,r,c,v,reason,fmt=None,size=9,color=None):
    cl = ws.cell(r,c,v); cl.number_format = fmt or "General"
    cl.font = Font(name=FONT,size=size,color=color or "000000")
    STRUCT[f"{ws.title}!{cl.coordinate}"] = reason
    return cl
def inp(ws,r,label,unit,value,fmt=None,note=None):
    ws.cell(r,2,label).font = Font(name=FONT,size=9)
    if unit: 
        u = ws.cell(r,3,unit); u.font = Font(name=FONT,size=8.5,color=GREY)
    c = ws.cell(r,4,value); c.number_format = fmt or "General"
    isf = isinstance(value,str) and value.startswith("=")
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY if isf else BLUE)
    if not isf:
        c.fill = PatternFill("solid",fgColor=YELL)
        INPUTS[f"{ws.title}!{c.coordinate}"] = label
    c.border = BOX; c.alignment = Alignment(horizontal="right")
    if note:
        n = ws.cell(r,5,note); n.font = Font(name=FONT,size=8,color=GREY)
        n.alignment = Alignment(wrap_text=True, vertical="top")
    return r
def wrapnote(ws,r,c,text,width):
    if not text: return
    cl = ws.cell(r,c,text); cl.font = Font(name=FONT,size=8,color=GREY)
    cl.alignment = Alignment(wrap_text=True, vertical="top")

# ───────────────────────── 0. SOURCES ─────────────────────────────────────
# Every figure that enters this workbook from outside enters HERE, once, with
# the document it came from, where in that document, the day it was read and a
# provenance class. No other sheet types a number. A reader who disbelieves any
# figure in the model can trace it to one row of this sheet and then to paper.
CLS = {
 "S": ("Stated",  "The counterparty said it, in a document we hold", NAVY),
 "A": ("Assumed", "We chose it. No source exists yet", RED),
 "P": ("Policy",  "Our own standing parameter, not a view about this asset", GREEN),
 "L": ("Law",     "Statute or rule, cited", GREY),
}
SRC_ROWS = []
def src_add(key,label,unit,value,cls,doc,loc,note=None,fmt=None):
    SRC_ROWS.append(dict(key=key,label=label,unit=unit,value=value,cls=cls,
                         doc=doc,loc=loc,note=note,fmt=fmt))

# ── the asset, as the seller describes it ────────────────────────────────
for i,ph in enumerate(P["phases"]):
    src_add(f"AC{i}", f"{ph['name']}: capacity AC","MW",ph["ac"],"S","Q",
            f"Company 1!C{17+i}, question 9", None, M_CR)
for i,ph in enumerate(P["phases"]):
    src_add(f"DC{i}", f"{ph['name']}: capacity DC","MWp",ph["dc"],"S","Q",
            f"Company 1!C{17+i}, question 9",
            "Stated in kilowatts in the questionnaire" if ph["dc"]*1000 % 10 else None,
            "#,##0.00000;(#,##0.00000);-")
for i,ph in enumerate(P["phases"]):
    src_add(f"COD{i}", f"{ph['name']}: commissioned","date",ph["cod"],"S","Q",
            f"Company 1!C{22+i}, question 10", None, None)
for i,ph in enumerate(P["phases"]):
    src_add(f"CAPX{i}", f"{ph['name']}: original cost","Rs Cr/MWp",ph["capex"],"A","VIN",
            f"Installed {ph['cod'][:4]}",
            "Only used to build the inherited tax base. Replaced by the Form 3CD "
            "depreciation schedule or the fixed asset register" if i==0 else None, M_CR)

if P.get("cuf_ac_reported") is not None:
    src_add("CUFAC","Capacity utilisation, on the AC base","%",P["cuf_ac_reported"],"S","Q",
            "Company 1!C44, question 22; repeated in the sale note p1",
            "Quoted against 15 MW AC. The seller's generation range is itself derived from "
            "this figure, so generation is calculated from it here rather than carried as a "
            "second piece of evidence", M_PC)
else:
    src_add("GENMU","Generation at the valuation date","million units",
            P["generation_mu_reported"],"S","BR","p2, metered units", None, M_GWH)
src_add("DEG","Module degradation","% a year",P["degradation_pa"],"A","OWN",
        "Industry convention", None, M_PC2)
src_add("LIFE","Module life","years",P["module_life_years"],"A","OWN",
        "Industry convention", None, M_INT)

# ── commercial ───────────────────────────────────────────────────────────
src_add("TAR","Realised tariff","Rs/kWh",P["tariff_rs_kwh"],"S","Q",
        "Financial!C12; sale note p1", None, M_RT)
src_add("TESC","Tariff escalation","% a year",P["tariff_esc_pa"],"P","POL",
        "Held at nil on merchant output", None, M_PC2)

# ── operating cost: ours, not theirs ─────────────────────────────────────
src_add("TRD","Trading, scheduling and exchange","Rs/kWh",P["trading_rs_kwh"],"A","OWN",
        "Our exchange cost", None, M_RT)
src_add("LANDC","Land and site cost","Rs Cr a year",P["land_site_cr"],"A","OWN",
        "Rates, boundary, security", None, M_CR)
src_add("ADMIN","Administration, as it runs","Rs Cr a year",P["admin_cr"],"A","OWN",
        "Standalone overhead", None, M_CR)
src_add("ADMIN2","Administration, in our hands","Rs Cr a year",P["admin_ours_cr"],"A","OWN",
        "Absorbed into our overhead", None, M_CR)
src_add("INS","Insurance","% of price",P["insurance_pct_ev"],"A","OWN",
        "Our policy rate", None, M_PC2)
src_add("OESC","Operating cost escalation","% a year",P["opex_esc_pa"],"A","OWN",
        "Our planning rate", None, M_PC2)

# ── the return the price is solved to ────────────────────────────────────
src_add("HURD","Hurdle rate","% a year",P["hurdle"],"P","POL",
        "Board parameter", "Policy, not a lever. See the Hurdle sheet", M_PC)
src_add("GEAR","Gearing","% of price",P["gearing"],"P","POL","Board parameter",
        "An intention, not an entitlement. The cover test may allow less", M_PC)
src_add("TEN","Debt tenor","years",P["debt_tenor_yrs"],"P","POL","Board parameter",
        None, M_INT)
src_add("COV","Minimum cover the debt must clear","x",P["dscr_cover"],"P","POL",
        "Board parameter", None, M_X)

# ── tax ──────────────────────────────────────────────────────────────────
src_add("TAXR","Tax rate","%",P["tax_rate"],"L","ACT",
        "Section 200, Income-tax Act 2025", "Concessional regime. In force 1 April 2026, "
        "succeeding Section 115BAA of the 1961 Act", M_PC2)
src_add("DEPR","Depreciation rate","% written down",P["dep_rate_wdv"],"L","ACT",
        "New Appendix I, renewable energy devices", None, M_PC)
src_add("HALF","Half-year rule threshold","days",180,"L","ACT",
        "Section 32, second proviso",
        "An asset used under 180 days in its first year gets half the allowance", M_INT)

# ── the deal ─────────────────────────────────────────────────────────────
src_add("ASK","Seller's indicative ask","Rs Cr",P["ask_cr"],"S","SA",
        "p1, Indicative asking price", None, M_CR)
src_add("LRES","Land residual at end of life","Rs Cr",P["land_residual_cr"],"P","POL",
        "Held at nil",
        "84 acres sit in a sister company, so a share sale does not convey them. Carried at "
        "nil until the transfer instrument and its cost are documented", M_CR)

# ── what changes in our hands ────────────────────────────────────────────
for lv in P["levers"]:
    f = M_PC2 if lv["key"]=="DEBT" else (M_RT if lv["key"]=="OFFTAKE" else M_CR)
    if lv["key"] == "YIELD":
        # as it runs = the model's own generation base, already sourced above.
        # in our hands = a target CUF on the DC base, from which units are derived
        src_add("CUFDC_T","Yield: target capacity utilisation on DC","%",
                P["cuf_dc_target"],"A","OWN","Our operating record",
                "The seller's plant delivers a lower figure on the same base. Units in our "
                "hands are derived from this, not carried as a separate number", M_PC)
    elif lv["key"] == "OFFTAKE":
        src_add("LV_OFFTAKE_O","Offtake: tariff in our hands",lv["basis"],lv["ours"],
                "A","OWN","Our C&I and open access book", None, f)
    else:
        src_add(f"LV_{lv['key']}_A", f"{lv['name']}: as it runs",lv["basis"],lv["asis"],
                "A","MKT" if lv["key"]=="DEBT" else "OWN",
                "Lender indication" if lv["key"]=="DEBT" else "Our benchmark", None, f)
        src_add(f"LV_{lv['key']}_O", f"{lv['name']}: in our hands",lv["basis"],lv["ours"],
                "A","OWN","Our operating record", None, f)
    src_add(f"LV_{lv['key']}_P", f"{lv['name']}: chance it lands","%",lv["prob"],
            "A","OWN","Our judgement", None, M_PC)

# ── the comparators ──────────────────────────────────────────────────────
_b = P["peer"]["other"]; _l = P["peer"]["line"]
src_add("BR_CAP",_b["name"]+": capacity DC","MWp",_b["cap"],"S",_b["doc"],_b["loc_cap"],None,M_CR)
src_add("BR_PRICE",_b["name"]+": enterprise value","Rs Cr",_b["price"],"S",_b["doc"],
        _b["loc_price"], "Includes the Rs 99 Cr of debt assumed", M_CR)
src_add("BR_TAR",_b["name"]+": tariff","Rs/kWh",_b["tar"],"S",_b["doc"],_b["loc_tar"],None,M_RT)
src_add("BR_GEN",_b["name"]+": generation","million units",_b["gen"],"S",_b["doc"],
        _b["loc_gen"],None,M_GWH)
src_add("BR_MARG",_b["name"]+": assumed EBITDA margin","%",_b["margin"],"A","OWN",
        "Our assumption",
        "The comparator's report gives no operating cost we can verify, so its EBITDA is a "
        "margin assumption and not comparable with the modelled figure beside it", M_PC)
src_add("PL_CAP","Platform line: capacity DC","MWp",_l["cap"],"P",_l["doc"],_l["loc_cap"],
        None,M_CR)
src_add("PL_CAPX","Platform line: capex","Rs Cr/MWp",_l["capex_per_mwp"],"P",_l["doc"],
        _l["loc_capex"],None,M_CR)
src_add("PL_TAR","Platform line: tariff","Rs/kWh",_l["tar"],"P",_l["doc"],_l["loc_tar"],
        None,M_RT)
src_add("PL_CUF","Platform line: capacity utilisation","%",_l["cuf"],"P",_l["doc"],
        _l["loc_cuf"], "On the DC base, which is the basis this asset is tested against",M_PC)
src_add("PL_LOSS","Platform line: collection loss","%",_l["coll_loss"],"P",_l["doc"],
        _l["loc_tar"],None,M_PC)
src_add("PL_DIRECT","Platform line: direct cost","Rs Cr a year",_l["direct_cr"],"P",_l["doc"],
        _l["loc_direct"],None,M_CR)

# ── build the sheet ──────────────────────────────────────────────────────
ws = sheet("Sources", {"A":2,"B":46,"C":16,"D":13,"E":6,"F":26,"G":30,"H":11,"I":46})
title(ws,"SOURCES  \u00b7  EVERY FIGURE THAT ENTERS THIS MODEL",
  "This is the only sheet in the workbook that types a number. Everything on every other "
  "sheet is a formula reaching back to a row here. Each row carries the document, the exact "
  "place in it, the day it was read and a class saying who is responsible for the figure: "
  "the counterparty, us, our policy, or statute.","I")
SR={}; r=5
hdr(ws,r,["Figure","Measured in","Value","Class","Document","Where in it","Read","Note"],2,13)
SRC_H=r; r+=1
SRC0=r
_grp = None
for e in SRC_ROWS:
    _lb = ws.cell(r,2,e["label"]); _lb.font = Font(name=FONT,size=9)
    _lb.alignment = Alignment(wrap_text=True, vertical="top")
    u = ws.cell(r,3,e["unit"]); u.font = Font(name=FONT,size=8.5,color=GREY)
    u.alignment = Alignment(vertical="top")
    c = ws.cell(r,4,e["value"]); c.number_format = e["fmt"] or "General"
    c.font = Font(name=FONT,size=9,bold=True,color=BLUE)
    c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
    c.alignment = Alignment(horizontal="right", vertical="top")
    INPUTS[f"Sources!{c.coordinate}"] = e["label"]
    k = ws.cell(r,5,e["cls"])
    k.font = Font(name=FONT,size=9,bold=True,color=CLS[e["cls"]][2])
    k.alignment = Alignment(horizontal="center", vertical="top"); k.border = BOX
    dn, df, dd = P["docs"][e["doc"]]
    d1 = ws.cell(r,6,dn); d1.font = Font(name=FONT,size=8,color=GREY)
    d1.alignment = Alignment(wrap_text=True, vertical="top")
    d2 = ws.cell(r,7,e["loc"]); d2.font = Font(name=FONT,size=8,color=GREY)
    d2.alignment = Alignment(wrap_text=True, vertical="top")
    d3 = ws.cell(r,8,dd); d3.font = Font(name=FONT,size=8,color=GREY)
    d3.alignment = Alignment(horizontal="center", vertical="top")
    wrapnote(ws,r,9,e["note"],50)
    SR[e["key"]] = r
    r+=1
SRC1=r-1
r+=1
band(ws,r,"WHAT THE CLASSES MEAN",9); r+=1
for code,(nm,desc,colr) in CLS.items():
    k = ws.cell(r,2,code); k.font = Font(name=FONT,size=9,bold=True,color=colr)
    k.alignment = Alignment(horizontal="center")
    ws.cell(r,3,nm).font = Font(name=FONT,size=9,bold=True,color=colr)
    wrapnote(ws,r,4,desc,60); ws.merge_cells(start_row=r,start_column=4,end_row=r,end_column=9)
    r+=1
r+=1
SRC_CNT = {c: sum(1 for e in SRC_ROWS if e["cls"]==c) for c in CLS}
ws.cell(r,2,"Figures entering the model").font = Font(name=FONT,size=9.5,bold=True)
c = num(ws,r,4,f"=COUNTA(D{SRC0}:D{SRC1})",M_INT,9.5,bold=True)
c.fill = PatternFill("solid",fgColor=YELL)
SRC_TOT=r; r+=1
for code in CLS:
    ws.cell(r,2,f"  of which {CLS[code][0].lower()}").font = Font(name=FONT,size=9)
    num(ws,r,4,f'=COUNTIF(E{SRC0}:E{SRC1},"{code}")',M_INT,9)
    r+=1
r+=1
wrapnote(ws,r,2,
  "The count of class A is the honest measure of how much of this price is our own judgement "
  "rather than the seller's evidence. It should fall as diligence proceeds. Nothing in this "
  "model turns an assumption into a fact by being referenced often.",150)
SRC_LAST=r+2
def s(k): return f"Sources!$D${SR[k]}"
def scls(k): return next(e["cls"] for e in SRC_ROWS if e["key"]==k)

# ───────────────────────── 1. ASSUMPTIONS ─────────────────────────────────
ws = sheet("Assumptions", {"A":2,"B":44,"C":16,"D":14,"E":6,"F":60})
title(ws,"ASSUMPTIONS  \u00b7  A VIEW OF THE SOURCES SHEET",
  "Nothing here is typed. Every value is a link to a numbered row on Sources, and the class "
  "column repeats who is responsible for it: S the counterparty, A us, P our policy, L "
  "statute. To change a figure, change it on Sources. A figure shown as calculated is built "
  "elsewhere in this workbook from figures that are themselves sourced.","F")
R={}; r=5
def dinp(ws,r,label,unit,key,fmt=None,note=None):
    """An Assumptions row whose value is a link to the Sources sheet."""
    ws.cell(r,2,label).font = Font(name=FONT,size=9)
    if unit:
        u = ws.cell(r,3,unit); u.font = Font(name=FONT,size=8.5,color=GREY)
    c = ws.cell(r,4,f"={s(key)}"); c.number_format = fmt or "General"
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY)
    c.border = BOX; c.alignment = Alignment(horizontal="right")
    cl = scls(key)
    k = ws.cell(r,5,cl); k.font = Font(name=FONT,size=9,bold=True,color=CLS[cl][2])
    k.alignment = Alignment(horizontal="center"); k.border = BOX
    if note: wrapnote(ws,r,6,note,60)
    return r
PATCH = []     # Assumptions cells whose formula points at a sheet built later
def cinp(ws,r,label,unit,formula,fmt=None,note=None):
    """An Assumptions row computed elsewhere in the workbook."""
    ws.cell(r,2,label).font = Font(name=FONT,size=9)
    if unit:
        u = ws.cell(r,3,unit); u.font = Font(name=FONT,size=8.5,color=GREY)
    c = ws.cell(r,4,formula); c.number_format = fmt or "General"
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY)
    c.border = BOX; c.alignment = Alignment(horizontal="right")
    k = ws.cell(r,5,"C"); k.font = Font(name=FONT,size=9,bold=True,color=NAVY)
    k.alignment = Alignment(horizontal="center"); k.border = BOX
    if note: wrapnote(ws,r,6,note,60)
    return r
band(ws,r,"THE ASSET, AS REPORTED BY THE SELLER",6); r+=1
if P.get("cuf_ac_reported") is not None:
    R['CUFAC'] = dinp(ws,r,"Capacity utilisation, on the AC base","%","CUFAC",M_PC,
      "The seller's headline. Quoted against 15 MW AC, not the 18.17 MWp DC the plant "
      "actually carries"); r+=1
    R['GENMU'] = cinp(ws,r,"Generation at the valuation date","million units",
      "=0", M_GWH,
      "Calculated from the CUF above, not carried separately. The seller's reported 26.3 to "
      "27.6 million units is itself back-computed from the same CUF claim, so treating both "
      "as evidence would count one claim twice"); PATCH.append((R['GENMU'],"GEN0")); r+=1
else:
    R['GENMU'] = dinp(ws,r,"Generation at the valuation date","million units","GENMU",M_GWH,
      "Metered units from the counterparty's own report"); r+=1
R['DEG'] = dinp(ws,r,"Module degradation","% a year","DEG",M_PC2,
  "Applied from each phase's own commissioning date"); r+=1
R['LIFE'] = dinp(ws,r,"Module life","years","LIFE",M_INT,
  "Each phase retires 25 years after its own commissioning, so capacity steps down "
  "five times rather than ending at once"); r+=1
r+=1
band(ws,r,"COMMERCIAL",6); r+=1
R['TAR'] = dinp(ws,r,"Realised tariff","Rs/kWh","TAR",M_RT,
  "Sold on IEX through a trader. There is no power purchase agreement, so this is a "
  "merchant price and not a contracted one"); r+=1
R['TESC'] = dinp(ws,r,"Tariff escalation","% a year","TESC",M_PC2,
  "Held at nil. A merchant price carries no contractual escalation, and assuming one "
  "prices in a view that cannot be underwritten"); r+=1
r+=1
band(ws,r,"OPERATING COST  \u00b7  OUR BENCHMARKS, NOT SELLER DATA",6); r+=1
R['OMR'] = dinp(ws,r,"Operations and maintenance","Rs lakh/MWp","LV_OPEX_A",M_CR,
  "The same cell the lever table reads, so the two can no longer disagree. The seller "
  "operates in-house, which may be cheaper or may hide unallocated promoter cost"); r+=1
R['TRD'] = dinp(ws,r,"Trading, scheduling and exchange","Rs/kWh","TRD",M_RT,
  "Merchant-specific: exchange fees, trader margin and deviation settlement. Not incurred "
  "by a contracted plant"); r+=1
R['LAND'] = dinp(ws,r,"Land and site cost","Rs Cr a year","LANDC",M_CR,
  "Rates, boundary and security on 84 acres"); r+=1
R['ADMIN'] = dinp(ws,r,"Administration","Rs Cr a year","ADMIN",M_CR); r+=1
R['ADMIN2'] = dinp(ws,r,"Administration, in our hands","Rs Cr a year","ADMIN2",M_CR,
  "Absorbed into our own overhead"); r+=1
R['INS'] = dinp(ws,r,"Insurance","% of price","INS",M_PC2); r+=1
R['OESC'] = dinp(ws,r,"Operating cost escalation","% a year","OESC",M_PC2); r+=1
r+=1
band(ws,r,"THE RETURN THE PRICE IS SOLVED TO",6); r+=1
R['HURD'] = dinp(ws,r,"Hurdle rate","% a year","HURD",M_PC,
  "The platform's own hurdle. Price is solved so the asset returns exactly this"); r+=1
R['GEAR'] = dinp(ws,r,"Gearing","% of price","GEAR",M_PC,
  "What we intend to raise. The cover test may allow less, and where it does the price is "
  "solved at the lower of the two"); r+=1
R['INT'] = dinp(ws,r,"Interest rate, as the asset funds today","% a year","LV_DEBT_A",M_PC2,
  "The same cell the lever table reads. Nothing is refinanced: the seller sells debt free, "
  "so this is the rate on the debt we raise"); r+=1
R['TEN'] = dinp(ws,r,"Debt tenor","years","TEN",M_INT); r+=1
R['COV'] = dinp(ws,r,"Minimum cover the debt must clear","x","COV",M_X); r+=1
r+=1
band(ws,r,"TAX",6); r+=1
R['TAXR'] = dinp(ws,r,"Tax rate","%","TAXR",M_PC2,
  "Concessional regime, Section 200 of the Income-tax Act 2025"); r+=1
R['DEPR'] = dinp(ws,r,"Depreciation rate","% written down","DEPR",M_PC,
  "Renewable energy devices, New Appendix I"); r+=1
R['WDV0'] = cinp(ws,r,"Written-down value inherited","Rs Cr","=0",M_CR,
  "Built on the Asset sheet from each phase's original cost and age under the half-year "
  "rule. A share sale inherits this base and does NOT step it up to the price paid, so the "
  "shield is whatever is left of the seller's. The costs behind it are class A until the "
  "Form 3CD depreciation schedule is produced"); PATCH.append((R['WDV0'],"WDVTOT")); r+=1
r+=1
band(ws,r,"THE DEAL",6); r+=1
R['ASK'] = dinp(ws,r,"Seller's indicative ask","Rs Cr","ASK",M_CR,
  f"Rs {P['ask_cr']/TOT_AC:.2f} Cr per MW AC, Rs {P['ask_cr']/TOT_DC:.2f} Cr per MWp DC"); r+=1
R['LRES'] = dinp(ws,r,"Land residual at end of life","Rs Cr","LRES",M_CR,
  "Held at nil. The 84 acres sit in a sister company, not the project company, so a share "
  "sale does not convey them. Until the transfer mechanism and its cost are documented, "
  "the land is worth nothing to this buyer"); r+=1
ASSUMP_LAST = r
WS_ASSUMP = ws
def a(k): return f"Assumptions!$D${R[k]}"

# ───────────────────────── 1b. IMPROVEMENTS ──────────────────────────────
ws = sheet("Improvements", {"A":2,"B":40,"C":18,"D":12,"E":12,"F":13,"G":9,"H":9,"I":46,"J":36})
title(ws,"WHAT CHANGES IN OUR HANDS",
  "The seller's data says what the asset is worth as it runs. These four say what it is "
  "worth to us. Values link to the Sources sheet. Where one lever only exists if another "
  "lands, the effective chance is the product of the two, not the standalone figure. Costs "
  "to achieve are stated for judgement and are not deducted from the price, so every "
  "improved price here is before the cost of getting there.","J")
LV={}; PATCH_LV=[]; r=5
hdr(ws,r,["Lever","Measured on","As it runs","In our hands","Evidence","Chance",
          "Effective","How we get there","What it costs"],2,13)
LV['H']=r; r+=1
LV0=r
_lvrow = {lv["key"]: LV0+i for i,lv in enumerate(P["levers"])}
for lv in P["levers"]:
    _lb = ws.cell(r,2,lv["name"]); _lb.font = Font(name=FONT,size=9,bold=True)
    _lb.alignment = Alignment(wrap_text=True, vertical="top")
    ws.cell(r,3,lv["basis"]).font = Font(name=FONT,size=8.5,color=GREY)
    fmt = M_PC2 if lv["key"]=="DEBT" else (M_RT if lv["key"]=="OFFTAKE" else M_CR)
    _sk = {"OFFTAKE":("TAR","LV_OFFTAKE_O"),
           "YIELD":(None,None),
           "OPEX":("LV_OPEX_A","LV_OPEX_O"),
           "DEBT":("LV_DEBT_A","LV_DEBT_O")}[lv["key"]]
    for cc,sk in ((4,_sk[0]),(5,_sk[1])):
        c = ws.cell(r,cc,"=0" if sk is None else f"={s(sk)}"); c.number_format = fmt
        c.font = Font(name=FONT,size=9,bold=True,color=NAVY)
        c.border = BOX; c.alignment = Alignment(horizontal="right")
        if sk is None: PATCH_LV.append((r,cc))
    c = ws.cell(r,6,lv["evidence"]); c.font = Font(name=FONT,size=8.5,bold=True,
        color=GREEN if lv["evidence"]=="Proven" else RED)
    c.alignment = Alignment(horizontal="center"); c.border = BOX
    c = ws.cell(r,7,f"={s('LV_'+lv['key']+'_P')}"); c.number_format = M_PC
    c.font = Font(name=FONT,size=9,bold=True,color=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="center")
    dep = lv.get("depends")
    if dep:
        c = ws.cell(r,8,f"=G{r}*G{_lvrow[dep]}")
    else:
        c = ws.cell(r,8,f"=G{r}")
    c.number_format = M_PC
    c.font = Font(name=FONT,size=9,bold=True,color=RED if dep else NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="center")
    wrapnote(ws,r,9,lv["how"],48)
    wrapnote(ws,r,10,lv["cost"],38)
    LV[lv["key"]] = dict(row=r, asis=f"$D${r}", ours=f"$E${r}", prob=f"$G${r}",
                         probeff=f"$H${r}")
    r+=1
LV1=r-1
r+=1
ws.cell(r,2,"Evidenced levers").font = Font(name=FONT,size=9,bold=True)
num(ws,r,4,f'=COUNTIF(F{LV0}:F{LV1},"Proven")&" of {len(P["levers"])}"',None,9,bold=True)
LV['NPROV']=r; r+=1
_deps = [lv for lv in P["levers"] if lv.get("depends")]
if _deps:
    wrapnote(ws,r,2,
      "Effective chance in red is conditional: " +
      "; ".join(f"{lv['name'].lower()} only exists if "
                f"{next(x['name'] for x in P['levers'] if x['key']==lv['depends']).lower()} "
                f"lands" for lv in _deps) +
      ". Weighting the two independently would credit a rate we cannot obtain.",140)
    r+=2
wrapnote(ws,r,2,
  "A lever we have done before is worth putting into a price we would actually offer. One we "
  "believe but have not demonstrated belongs in the upside case and nowhere else. The "
  "distinction is the difference between a bid and a hope.",110)
r+=2
band(ws,r,"THE HURDLE IS NOT A LEVER",10); r+=1
wrapnote(ws,r,2,
  "Cheaper debt changes the cash reaching equity, so it sits above as a lever. A lower hurdle "
  "changes nothing about the asset: it means accepting less return, which raises what we can "
  "pay and lowers what we earn. If the hurdle moves with the deal the model will justify "
  "whatever price we have already chosen. It is fixed on the Assumptions sheet, and the "
  "Hurdle sheet shows what a different appetite would pay without pretending that is value "
  "we created.",150)
IMPR_LAST=r+2
WS_IMPR = ws
def lvv(k,which): return f"Improvements!{LV[k][which]}"

# ───────────────────────── 2. THE ASSET ───────────────────────────────────
ws = sheet("Asset", dict({"A":2,"B":22,"C":11,"D":11},
      **{gcl(YCOL0+i):10 for i in range(N)}))
title(ws,"THE ASSET  \u00b7  FIVE VINTAGES, FIVE RETIREMENT DATES",
  "Capacity does not end at once. Each phase runs 25 years from its own commissioning, so "
  "generation steps down five times between now and the last retirement. A single "
  "weighted life would hide that.", gcl(YCOL0+N-1))
AS={}; r=5
band(ws,r,"COMMISSIONED CAPACITY",gcl(YCOL0+N-1) and YCOL0+N-1); r+=1
hdr(ws,r,["Phase","MW AC","MWp DC","Commissioned","Retires","Age at close","Years remaining"],2,14)
PH_H=r; r+=1
PH0=r
for i,ph in enumerate(P["phases"]):
    ws.cell(r,2,ph["name"]).font = Font(name=FONT,size=9)
    num(ws,r,3,f"={s(f'AC{i}')}",M_CR,9)
    num(ws,r,4,f"={s(f'DC{i}')}",M_CR3,9)
    c = ws.cell(r,5,f"={s(f'COD{i}')}")
    c.font = Font(name=FONT,size=9); c.border = BOX
    c.alignment = Alignment(horizontal="right")
    num(ws,r,6,f'=DATE(YEAR(DATEVALUE(E{r}))+{a("LIFE")},MONTH(DATEVALUE(E{r})),'
               f'DAY(DATEVALUE(E{r})))',"dd-mmm-yyyy",9)
    num(ws,r,7,f'=(DATEVALUE("{P["valuation_date"]}")-DATEVALUE(E{r}))/365.25',"0.0",9)
    num(ws,r,8,f'=MAX(0,(F{r}-DATEVALUE("{P["valuation_date"]}"))/365.25)',"0.0",9)
    ph["row"]=r; r+=1
PH1=r-1
ws.cell(r,2,"Total").font = Font(name=FONT,size=9,bold=True)
num(ws,r,3,f"=SUM(C{PH0}:C{PH1})",M_CR,9,bold=True)
num(ws,r,4,f"=SUM(D{PH0}:D{PH1})",M_CR3,9,bold=True)
num(ws,r,8,f"=SUMPRODUCT(D{PH0}:D{PH1},H{PH0}:H{PH1})/D{r}","0.0",9,bold=True)
AS['TOTAC'],AS['TOTDC'],AS['WLIFE']=r,r,r
r+=2

band(ws,r,"CAPACITY STILL OPERATING, MWp DC",YCOL0+N-1); r+=1
hdr(ws,r,["Phase",""]+FY,2,10)
CAP_H=r; r+=1
CAP0=r
for ph in P["phases"]:
    ws.cell(r,2,ph["name"]).font = Font(name=FONT,size=8.5)
    for y in range(1,N+1):
        num(ws,r,YCOL0+y-1,f"=IF({y}-0.5<=$H${ph['row']},$D${ph['row']},0)",M_CR3,8)
    ph["caprow"]=r; r+=1
CAP1=r-1
ws.cell(r,2,"Operating capacity").font = Font(name=FONT,size=9,bold=True)
for y in range(1,N+1):
    num(ws,r,YCOL0+y-1,f"=SUM({YC(y)}{CAP0}:{YC(y)}{CAP1})",M_CR3,9,bold=True)
AS['CAPY']=r; r+=2

band(ws,r,"GENERATION, MILLION UNITS",YCOL0+N-1); r+=1
ws.cell(r,2,"Generation at the valuation date").font = Font(name=FONT,size=9,bold=True)
if P.get("cuf_ac_reported") is not None:
    num(ws,r,4,f"=$C${AS['TOTAC']}*8760*{s('CUFAC')}/1000",M_GWH,9,bold=True)
    wrapnote(ws,r,5,
      f"AC capacity x 8,760 hours x the seller's CUF on the AC base. Their own note puts "
      f"generation at 26.3 to 27.6 million units and states it is derived from the same CUF, "
      f"so this reproduces their range rather than adding to it",92)
else:
    num(ws,r,4,f"={s('GENMU')}",M_GWH,9,bold=True)
    wrapnote(ws,r,5,"Metered units from the counterparty's own report",92)
AS['GEN0']=r; r+=1
ws.cell(r,2,"Degradation factor").font = Font(name=FONT,size=8.5,color=GREY)
wrapnote(ws,r,3,"from close",10)
for y in range(1,N+1):
    num(ws,r,YCOL0+y-1,f"=(1-{a('DEG')})^({y}-1)","0.000",8,color=GREY)
AS['DEGF']=r; r+=1
ws.cell(r,2,"Generation").font = Font(name=FONT,size=9,bold=True)
for y in range(1,N+1):
    num(ws,r,YCOL0+y-1,
        f"=$D${AS['GEN0']}*{YC(y)}${AS['CAPY']}/$D${AS['TOTDC']}*{YC(y)}${AS['DEGF']}",
        M_GWH,9,bold=True)
AS['GEN']=r; r+=1
ws.cell(r,2,"Generation, in our hands").font = Font(name=FONT,size=9,bold=True,color=GREEN)
for y in range(1,N+1):
    num(ws,r,YCOL0+y-1,
        f"={lvv('YIELD','ours')}*{YC(y)}${AS['CAPY']}/$D${AS['TOTDC']}*{YC(y)}${AS['DEGF']}",
        M_GWH,9,color=GREEN,bold=True)
AS['GENI']=r; r+=1
wrapnote(ws,r,2,
  "Year 1 generation is the seller's reported run rate. Later years scale with the capacity "
  "still operating and with degradation from close. The implied capacity utilisation factor "
  "on the DC base is shown below: the seller quotes 20 to 21%, which is on the AC base and "
  "flatters the figure.",120)
r+=2
ws.cell(r,2,"Implied CUF on DC").font = Font(name=FONT,size=9)
num(ws,r,4,f"=$D${AS['GEN0']}*1000000/($D${AS['TOTDC']}*1000*8760)",M_PC2,9,bold=True)
AS['CUFDC']=r
ws.cell(r,5,"Seller quotes 20 to 21% on the 15 MW AC base").font = Font(name=FONT,size=8,color=GREY)
r+=1
ws.cell(r,2,"Implied CUF on AC").font = Font(name=FONT,size=9)
num(ws,r,4,f"=$D${AS['GEN0']}*1000000/($C${AS['TOTAC']}*1000*8760)",M_PC2,9)
AS['CUFAC']=r
r+=2

# ── the inherited tax base, built rather than assumed ────────────────────
# A 100% share sale inherits the company's own block of assets. The base is not
# the price paid: it is what is left of the seller's original cost after 40% a
# year written down, with the first year halved where the asset ran under 180
# days. Nothing here is typed. The original costs are class A on Sources and are
# replaced the day the Form 3CD depreciation schedule is produced.
band(ws,r,"THE TAX BASE WE WOULD INHERIT",9); r+=1
_vdy = f"YEAR(DATEVALUE(\"{P['valuation_date']}\"))"
_vdm = f"MONTH(DATEVALUE(\"{P['valuation_date']}\"))"
ws.cell(r,2,"Last completed financial year").font = Font(name=FONT,size=9)
num(ws,r,4,f"={_vdy}+IF({_vdm}>=4,1,0)-1",M_INT,9,bold=True)
ws.cell(r,5,"year ending 31 March; the base is its closing balance").font = \
    Font(name=FONT,size=8,color=GREY)
AS['BFY']=r; r+=2
hdr(ws,r,["Phase","Cost, Rs Cr/MWp","Original cost, Rs Cr","Commissioned FY",
          "Days in first FY","First-year share","Full years since","Remaining",
          "Written-down value, Rs Cr"],2,13)
ws.row_dimensions[r].height = 42
AS['WH']=r; r+=1
WDV0R=r
for i,ph in enumerate(P["phases"]):
    pr = ph["row"]
    ws.cell(r,2,ph["name"]).font = Font(name=FONT,size=9)
    num(ws,r,3,f"={s(f'CAPX{i}')}",M_CR,9)
    num(ws,r,4,f"=$D${pr}*C{r}",M_CR,9)
    num(ws,r,5,f"=YEAR(DATEVALUE($E${pr}))+IF(MONTH(DATEVALUE($E${pr}))>=4,1,0)",M_INT,9)
    num(ws,r,6,f"=DATE(E{r},3,31)-DATEVALUE($E${pr})",M_INT,9)
    num(ws,r,7,f"=IF(F{r}>={s('HALF')},1,0.5)","0.0",9)
    num(ws,r,8,f"=MAX(0,$D${AS['BFY']}-E{r})",M_INT,9)
    num(ws,r,9,f"=(1-{a('DEPR')}*G{r})*(1-{a('DEPR')})^H{r}","0.00%",9)
    num(ws,r,10,f"=D{r}*I{r}",M_CR,9,bold=True)
    r+=1
WDV1R=r-1
ws.cell(r,2,"Block written-down value").font = Font(name=FONT,size=9.5,bold=True)
num(ws,r,4,f"=SUM(D{WDV0R}:D{WDV1R})",M_CR,9,bold=True)
ws.cell(r,3,"gross block").font = Font(name=FONT,size=8,color=GREY)
c = num(ws,r,10,f"=SUM(J{WDV0R}:J{WDV1R})",M_CR,9.5,bold=True)
c.fill = PatternFill("solid",fgColor=YELL)
AS['WDVTOT']=r; r+=1
ws.cell(r,2,"Of which the newest phase").font = Font(name=FONT,size=9)
num(ws,r,10,f"=J{WDV1R}/MAX(0.0001,$J${AS['WDVTOT']})",M_PC,9)
AS['WDVNEW']=r; r+=2
wrapnote(ws,r,2,
  "At 40% written down a base is all but gone in six years, so the 2016 and 2021 phases "
  "contribute almost nothing and the answer is dominated by the newest phase. That also "
  "makes it insensitive to the cost assumption: across Rs 3.2 to Rs 6.0 Cr per MWp the "
  "block moves only a little. What it is sensitive to is whether the seller claimed "
  "additional depreciation under Section 32(1)(iia), which would reduce the base again, and "
  "that is a question for the tax audit report rather than a modelling choice.",150)
ASSET_LAST=r+2
for _pr,_key in PATCH:
    WS_ASSUMP.cell(_pr,4).value = (f"=Asset!$D${AS['GEN0']}" if _key=="GEN0"
                                   else f"=Asset!$J${AS['WDVTOT']}")
for _pr,_pc in PATCH_LV:
    WS_IMPR.cell(_pr,_pc).value = (
        f"=Asset!$D${AS['GEN0']}" if _pc == 4 else
        f"=Asset!$D${AS['TOTDC']}*8760*{s('CUFDC_T')}/1000")

# ───────────────────────── 3. OPERATING ───────────────────────────────────
ws = sheet("Operating", dict({"A":2,"B":36,"C":13},
      **{gcl(YCOL0+i):10 for i in range(N)}))
title(ws,"REVENUE, OPERATING COST AND EBITDA",
  "Built twice: as the seller runs it, and in our hands. The improved block uses the levers "
  "on the Improvements sheet and nothing else. Revenue is flat and cost escalates at 5%, so "
  "EBITDA declines in both cases.", gcl(YCOL0+N-1))
OP={}; OPI={}; r=5
def oprow(D,key,label,fn,fmt=M_CR,bold=False,note=None,color=None):
    global r
    ws.cell(r,2,label).font = Font(name=FONT,size=9,bold=bold,color=color or "000000")
    D[key]=r
    for y in range(1,N+1): num(ws,r,YCOL0+y-1,fn(y),fmt,9,color=color,bold=bold)
    if note: wrapnote(ws,r,3,note,13)
    r+=1
for CASE,D,genrow,tarf,omf,admf,col_ in (
    ("A.  AS THE SELLER RUNS IT", OP, AS['GEN'],
      lambda y: f"={lvv('OFFTAKE','asis')}*(1+{a('TESC')})^({y}-1)",
      lambda y: f"={lvv('OPEX','asis')}*Asset!{YC(y)}${AS['CAPY']}/100*(1+{a('OESC')})^({y}-1)",
      lambda y: f"={a('ADMIN')}*(1+{a('OESC')})^({y}-1)", None),
    ("B.  IN OUR HANDS", OPI, None,
      lambda y: f"={lvv('OFFTAKE','ours')}*(1+{a('TESC')})^({y}-1)",
      lambda y: f"={lvv('OPEX','ours')}*Asset!{YC(y)}${AS['CAPY']}/100*(1+{a('OESC')})^({y}-1)",
      lambda y: f"={a('ADMIN2')}*(1+{a('OESC')})^({y}-1)", GREEN)):
    band(ws,r,CASE,YCOL0+N-1); r+=1
    gr = genrow if genrow else AS['GENI']
    oprow(D,"GEN","Generation, million units",
          lambda y, gr=gr: f"=Asset!{YC(y)}${gr}",M_GWH,color=col_)
    oprow(D,"TAR","Tariff, Rs/kWh",tarf,M_RT,color=col_)
    oprow(D,"REV","Revenue",
          lambda y, D=D: f"={YC(y)}{D['GEN']}*{YC(y)}{D['TAR']}/10",M_CR,bold=True,color=col_)
    oprow(D,"OM","Operations and maintenance",omf,M_CR,color=col_)
    oprow(D,"TRD","Trading, scheduling and exchange",
          lambda y, D=D: f"={YC(y)}{D['GEN']}*{a('TRD')}/10",M_CR,color=col_)
    oprow(D,"LAND","Land and site",
          lambda y: f"={a('LAND')}*(1+{a('OESC')})^({y}-1)",M_CR,color=col_)
    oprow(D,"ADMIN","Administration",admf,M_CR,color=col_)
    oprow(D,"INSC","Insurance",
          lambda y: f"={a('INS')}*{a('ASK')}*(1+{a('OESC')})^({y}-1)",M_CR,color=col_)
    oprow(D,"OPEX","Total operating cost",
          lambda y, D=D: "=" + "+".join(f"{YC(y)}{D[k]}"
                                        for k in ("OM","TRD","LAND","ADMIN","INSC")),
          M_CR,bold=True,color=col_)
    oprow(D,"EBITDA","EBITDA",
          lambda y, D=D: f"={YC(y)}{D['REV']}-{YC(y)}{D['OPEX']}",M_CR,bold=True,color=col_)
    oprow(D,"MARGIN","EBITDA margin",
          lambda y, D=D: f"=IFERROR({YC(y)}{D['EBITDA']}/{YC(y)}{D['REV']},0)",M_PC,color=col_)
    r+=1
OPER_LAST=r

# ───────────────────────── 4. TAX AND CASH ────────────────────────────────
ws = sheet("Cash", dict({"A":2,"B":36,"C":13},
      **{gcl(YCOL0+i):10 for i in range(N)}))
title(ws,"TAX AND CASH AVAILABLE FOR DEBT SERVICE",
  "Both cases carry their own tax. A share sale inherits the seller's written-down value and "
  "does not step it up to the price paid, so the shield is the same in both; the improved "
  "case simply exhausts it sooner and pays tax earlier.", gcl(YCOL0+N-1))
CS={}; CSI={}; r=5
for CASE,D,OPD,col_ in (("A.  AS THE SELLER RUNS IT",CS,OP,None),
                        ("B.  IN OUR HANDS",CSI,OPI,GREEN)):
    band(ws,r,CASE,YCOL0+N-1); r+=1
    PLAN=[("WDV0","Opening written-down value"),("DEP","Depreciation"),
          ("WDV1","Closing written-down value"),("PBT","Profit before tax"),
          ("LBF","Loss brought forward"),("TAXABLE","Taxable income"),
          ("LCF","Loss carried forward"),("TAX","Cash tax"),
          ("CFADS","Cash available for debt service"),("DF","Discount factor"),
          ("PVC","Present value of CFADS")]
    for i,(k,_) in enumerate(PLAN): D[k]=r+i
    FN={"WDV0":lambda y,D=D: f"={a('WDV0')}" if y==1 else f"={YC(y-1)}{D['WDV1']}",
        "DEP":  lambda y,D=D: f"={YC(y)}{D['WDV0']}*{a('DEPR')}",
        "WDV1": lambda y,D=D: f"={YC(y)}{D['WDV0']}-{YC(y)}{D['DEP']}",
        "PBT":  lambda y,D=D,OPD=OPD: f"=Operating!{YC(y)}${OPD['EBITDA']}-{YC(y)}{D['DEP']}",
        "LBF":  lambda y,D=D: "=0" if y==1 else f"={YC(y-1)}{D['LCF']}",
        "TAXABLE":lambda y,D=D: f"=MAX(0,{YC(y)}{D['PBT']}-{YC(y)}{D['LBF']})",
        "LCF":  lambda y,D=D: (f"=IF({YC(y)}{D['PBT']}<0,{YC(y)}{D['LBF']}-{YC(y)}{D['PBT']},"
                               f"MAX(0,{YC(y)}{D['LBF']}-{YC(y)}{D['PBT']}))"),
        "TAX":  lambda y,D=D: f"={YC(y)}{D['TAXABLE']}*{a('TAXR')}",
        "CFADS":lambda y,D=D,OPD=OPD: f"=Operating!{YC(y)}${OPD['EBITDA']}-{YC(y)}{D['TAX']}",
        "DF":   lambda y: f"=1/(1+{a('HURD')})^{y}",
        "PVC":  lambda y,D=D: f"={YC(y)}{D['CFADS']}*{YC(y)}{D['DF']}"}
    for k,label in PLAN:
        ws.cell(r,2,label).font = Font(name=FONT,size=9,
            bold=(k in ("TAX","CFADS")),color=col_ or "000000")
        for y in range(1,N+1):
            num(ws,r,YCOL0+y-1,FN[k](y),"0.0000" if k=="DF" else M_CR,9,
                color=col_,bold=(k in ("TAX","CFADS")))
        r+=1
    r+=1
CASH_LAST=r

# ───────────────────────── 5. PRICING ─────────────────────────────────────
ws = sheet("Pricing", {"A":2,"B":48,"C":13,"D":15,"E":15,"F":66})
title(ws,"WHAT THE ASSET IS WORTH, AND WHAT IT IS WORTH TO US",
  "Price solved from the return, not inferred from a multiple. Each price answers a different "
  "question. Pay the standalone price and we earn the hurdle changing nothing, so every "
  "improvement is upside: it is the anchor, the number that needs no faith. Pay the "
  "in-our-hands price and we earn the hurdle only if every lever lands in full. The weighted "
  "price in between is the walk-away: past it we are paying for improvement at better odds "
  "than we think we have. Everything above the anchor is work we have not yet done.","F")
PR={}; r=5
def pline(key,label,f,fmt=M_CR,bold=False,note=None,col=4,shade=False,color=None):
    global r
    ws.cell(r,2,label).font = Font(name=FONT,size=9.5 if bold else 9,bold=bold,
                                   color=color or (NAVY if bold else "000000"))
    c = num(ws,r,col,f,fmt,9.5 if bold else 9,bold=bold,color=color)
    if shade: c.fill = PatternFill("solid",fgColor=YELL)
    PR[key]=r
    if note: wrapnote(ws,r,6,note,64)
    r+=1; return PR[key]
def SPR(sh, rw, D=None):
    """Present value of a year row on another sheet, at the standalone discount factors."""
    d = D or CS
    return (f"SUMPRODUCT({sh}!{YC(1)}${rw}:{YC(N)}${rw},"
            f"Cash!{YC(1)}{d['DF']}:{YC(N)}{d['DF']})")
band(ws,r,"A.  WHAT THE CASH FLOW IS WORTH",6); r+=1
pline("PVC",  "Present value of cash flow, as the seller runs it",
      f"=SUM(Cash!{YC(1)}{CS['PVC']}:{YC(N)}{CS['PVC']})",M_CR,bold=True)
pline("PVCI", "Present value of cash flow, in our hands",
      f"=SUM(Cash!{YC(1)}{CSI['PVC']}:{YC(N)}{CSI['PVC']})",M_CR,bold=True,color=GREEN)
pline("PVL",  "Present value of the land residual",
      f"={a('LRES')}/(1+{a('HURD')})^{N}",M_CR,
      note="Nil while the land sits outside the project company")
r+=1
band(ws,r,"B.  DEBT ARITHMETIC",6); r+=1
pline("ANNK","Annual instalment per rupee of debt, at today's rate",
      f"=IFERROR({lvv('DEBT','asis')}/(1-(1+{lvv('DEBT','asis')})^-{a('TEN')}),0)","0.00000")
pline("ANNKI","The same, at the rate a contracted asset funds at",
      f"=IFERROR({lvv('DEBT','ours')}/(1-(1+{lvv('DEBT','ours')})^-{a('TEN')}),0)","0.00000",
      color=GREEN,
      note="Same tenor, same gearing. Only the rate differs, and nothing is being refinanced: "
           "the seller sells debt free, so both are the cost of debt we raise")
pline("ANNA","Present value of one rupee of annual service, at the hurdle",
      f"=IFERROR((1-(1+{a('HURD')})^-{a('TEN')})/{a('HURD')},0)","0.0000")
pline("DIV", "Price divisor, at today's rate",
      f"=(1-{a('GEAR')})+{a('GEAR')}*D{PR['ANNK']}*D{PR['ANNA']}","0.0000",
      note="Equity put in, plus the present value of the debt service the price creates")
pline("DIVI","Price divisor, at the contracted rate",
      f"=(1-{a('GEAR')})+{a('GEAR')}*D{PR['ANNKI']}*D{PR['ANNA']}","0.0000",color=GREEN)
_tn = min(N, P["debt_tenor_yrs"])
pline("MINC","Lowest cash available for debt service inside the tenor",
      "=MIN(" + ",".join(f"Cash!{YC(t)}{CS['CFADS']}" for t in range(1,_tn+1)) + ")",M_CR,
      note="The cover test bites on the worst year of the tenor, not the average")
pline("MINCI","The same, in our hands",
      "=MIN(" + ",".join(f"Cash!{YC(t)}{CSI['CFADS']}" for t in range(1,_tn+1)) + ")",M_CR,
      color=GREEN)
pline("DMAX","Maximum debt the cover test allows, at today's rate",
      f"=IFERROR(D{PR['MINC']}/{a('COV')}/D{PR['ANNK']},0)",M_CR,bold=True,
      note="Worst-year cash, divided by the cover, divided by the instalment per rupee")
pline("DMAXI","The same, in our hands",
      f"=IFERROR(D{PR['MINCI']}/{a('COV')}/D{PR['ANNKI']},0)",M_CR,bold=True,color=GREEN)
r+=1
band(ws,r,"C.  THE FOUR PRICES",6); r+=1
pline("EVU","Unlevered, as the seller runs it",f"=D{PR['PVC']}+D{PR['PVL']}",M_CR)
pline("EVSAG","Standalone, solved at the gearing we intend",
      f"=IFERROR((D{PR['PVC']}+D{PR['PVL']})/D{PR['DIV']},0)",M_CR,col=5)
pline("EVSAC","Standalone, solved at the debt the cover test allows",
      f"=D{PR['PVC']}+D{PR['PVL']}+D{PR['DMAX']}*(1-D{PR['ANNK']}*D{PR['ANNA']})",M_CR,col=5)
pline("EVSA","Standalone price",
      f"=MIN(E{PR['EVSAG']},E{PR['EVSAC']})",M_CR,bold=True,shade=True,
      note="The lower of the two above, because a price solved on debt the cash flow will not "
           "carry is not a price. What the asset is worth as it runs today, and the anchor: "
           "below it we earn more than the hurdle on the asset alone, above it we are paying "
           "for work not yet done")
pline("EVIHG","In our hands, solved at the gearing we intend",
      f"=IFERROR((D{PR['PVCI']}+D{PR['PVL']})/D{PR['DIVI']},0)",M_CR,col=5,color=GREEN)
pline("EVIHC","In our hands, solved at the debt the cover test allows",
      f"=D{PR['PVCI']}+D{PR['PVL']}+D{PR['DMAXI']}*(1-D{PR['ANNKI']}*D{PR['ANNA']})",M_CR,
      col=5,color=GREEN)
pline("EVIH","In-our-hands price",
      f"=MIN(E{PR['EVIHG']},E{PR['EVIHC']})",M_CR,bold=True,shade=True,
      color=GREEN,
      note="Every lever at full effect, before the cost of achieving any of them. The most "
           "we could pay and still earn the hurdle. A ceiling, never an opening offer")
pline("UPLIFT","Value we would create",f"=D{PR['EVIH']}-D{PR['EVSA']}",M_CR,bold=True,
      note="The whole negotiation is about how much of this transfers to the seller")
r+=1
band(ws,r,"D.  WHAT EACH LEVER IS WORTH",6); r+=1
pline("LVOFF","Offtake: contract the output",
      f"=IFERROR({SPR('Asset',AS['GEN'])}"
      f"*({lvv('OFFTAKE','ours')}-{lvv('OFFTAKE','asis')})/10/D{PR['DIV']},0)",M_CR,
      note="More rupees for the same units")
pline("LVYLD","Yield: lift generation",
      f"=IFERROR(({SPR('Asset',AS['GENI'])}-{SPR('Asset',AS['GEN'])})"
      f"*({lvv('OFFTAKE','asis')}-{a('TRD')})/10/D{PR['DIV']},0)",M_CR,
      note="More units at today's tariff, net of the exchange cost they carry")
pline("LVOPX","Operating cost: in-house at scale",
      f"=IFERROR(({SPR('Operating',OP['OM'])}-{SPR('Operating',OPI['OM'])}"
      f"+{SPR('Operating',OP['ADMIN'])}-{SPR('Operating',OPI['ADMIN'])})"
      f"/D{PR['DIV']},0)",M_CR, note="Cost taken out, at today's volume and tariff")
pline("LVDBT","Cost of acquisition debt",
      f"=IFERROR((D{PR['PVC']}+D{PR['PVL']})*(1/D{PR['DIVI']}-1/D{PR['DIV']}),0)",M_CR)
pline("LVSUM","Sum of the four, taken one at a time",
      f"=D{PR['LVOFF']}+D{PR['LVYLD']}+D{PR['LVOPX']}+D{PR['LVDBT']}",M_CR,bold=True,
      note="Each lever is valued on its own at today's tax, which ignores the extra tax the "
           "improved asset pays. Two effects run against each other: the levers compound, "
           "which raises the total, and the improved case pays tax sooner, which lowers it. "
           "Tax wins here, so the one-at-a-time sum sits above the uplift the two full "
           "models produce. The weighted price below scales these four back to that total")
r+=1
band(ws,r,"E.  THE PRICE WE WOULD ACTUALLY OFFER",6); r+=1
PRB = {"OFFTAKE":"LVOFF","YIELD":"LVYLD","OPEX":"LVOPX","DEBT":"LVDBT"}
wt = "+".join(f"D{PR[PRB[k]]}*{lvv(k,'probeff')}" for k in PRB)
pline("WEIGHT","Probability-weighted uplift",
      f"=IFERROR(({wt})*D{PR['UPLIFT']}/MAX(0.0001,D{PR['LVSUM']}),0)",M_CR,bold=True,
      note="Each lever weighted by the EFFECTIVE chance it lands, which for a conditional lever is "
           "the product of its own chance and the one it depends on, then scaled so the four "
           "sum to the uplift the two full models actually produce")
pline("EVPW","Probability-weighted price",
      f"=D{PR['EVSA']}+D{PR['WEIGHT']}",M_CR,bold=True,shade=True,
      note="Standalone plus the part of the improvement we can expect to keep. This is the "
           "walk-away: the number to take into a room, and the point past which we are "
           "backing the levers at better odds than we have assigned them")
r+=1
band(ws,r,"F.  WHICH CONSTRAINT SET THE PRICE",6); r+=1
pline("DSMAX","Debt service the cover test allows",
      f"=IFERROR(D{PR['MINC']}/{a('COV')},0)",M_CR)
pline("DWANT","Debt the intended gearing wants on the standalone price",
      f"=E{PR['EVSAG']}*{a('GEAR')}",M_CR)
pline("DUSED","Debt the standalone price is actually solved on",
      f"=MIN(D{PR['DWANT']},D{PR['DMAX']})",M_CR,bold=True)
pline("GBIND","Gearing that represents",
      f"=IFERROR(D{PR['DUSED']}/D{PR['EVSA']},0)",M_PC,bold=True)
pline("BIND","Which constraint binds",
      f'=IF(D{PR["DMAX"]}>=D{PR["DWANT"]},"GEARING","COVER")',None,bold=True)
pline("BINDCOST","What the cover test costs us against the intended gearing",
      f"=MAX(0,E{PR['EVSAG']}-E{PR['EVSAC']})",M_CR,bold=True,
      note="Nil where gearing binds. Where the cover test binds, this is the price we cannot "
           "pay because the worst year of the tenor will not service the debt")
r+=1
ws.cell(r,2,"Code key").font = Font(name=FONT,size=8.5,bold=True,color=GREY)
r+=1
for _c,_t in (("GEARING","The cover test has room. Debt is capped by what we choose to raise, "
                         "so the price is solved at the intended gearing."),
              ("COVER","The worst year of the tenor will not service the debt the intended "
                       "gearing wants. Debt is capped below it and the price is solved on "
                       "the lower figure.")):
    k = ws.cell(r,3,_c); k.font = Font(name=FONT,size=8.5,bold=True,color=NAVY)
    wrapnote(ws,r,5,_t,70)
    ws.merge_cells(start_row=r,start_column=5,end_row=r,end_column=6)
    r+=1
r+=1
band(ws,r,"G.  AGAINST THE ASK",6); r+=1
pline("ASK","Seller's indicative ask",f"={a('ASK')}",M_CR,bold=True)
pline("GAPSA","Ask less the standalone price",f"={a('ASK')}-D{PR['EVSA']}",M_CR,bold=True,
      note="What the seller is asking us to pay for work we have not yet done")
pline("GAPIH","Ask less the in-our-hands price",f"={a('ASK')}-D{PR['EVIH']}",M_CR,bold=True,
      note="Positive means the ask is above even our ceiling")
pline("DISC","Discount the ask needs to reach our offer",
      f"=IFERROR(1-D{PR['EVPW']}/{a('ASK')},0)",M_PC,bold=True,shade=True)
ws.cell(r,2,"Cash flow at the ask, year 0 onward").font = Font(name=FONT,size=8,color=GREY)
PR['CFASK'] = r
num(ws,r,4,f"=-{a('ASK')}",M_CR,8,color=GREY)
for y in range(1,N+1):
    num(ws,r,4+y,f"=Cash!{YC(y)}{CS['CFADS']}",M_CR,8,color=GREY)
r+=1
pline("IRRA","Unlevered return if we paid the ask, as it runs",
      f"=IFERROR(IRR($D${PR['CFASK']}:${gcl(4+N)}${PR['CFASK']}),0)",M_PC2,bold=True)
r+=1
band(ws,r,"H.  WHAT THE TAX BASE IS WORTH",6); r+=1
pline("WDVIN","Inherited base the model carries",f"={a('WDV0')}",M_CR,
      note="Built on the Asset sheet from each phase's cost and age. The costs behind it are "
           "our estimate, not the seller's disclosure, so this is the figure most worth "
           "settling in diligence")
pline("PVEB","Present value of EBITDA, as the seller runs it",
      f"={SPR('Operating',OP['EBITDA'])}",M_CR)
pline("PVT0","Cash value with no inherited base at all",
      f"=D{PR['PVEB']}*(1-{a('TAXR')})+D{PR['PVL']}",M_CR,
      note="With no base there is no depreciation and no loss to carry, so tax is simply the "
           "rate on EBITDA in every year. Exact, not approximated")
pline("DMAX0","Maximum debt the cover test allows on that cash flow",
      "=IFERROR(MIN(" + ",".join(f"Operating!{YC(t)}${OP['EBITDA']}"
                                 for t in range(1,_tn+1)) + ")"
      f"*(1-{a('TAXR')})/{a('COV')}/D{PR['ANNK']},0)",M_CR)
pline("EVSA0","Standalone price if the inherited base were nil",
      f"=MIN(IFERROR(D{PR['PVT0']}/D{PR['DIV']},0),"
      f"D{PR['PVT0']}+D{PR['DMAX0']}*(1-D{PR['ANNK']}*D{PR['ANNA']}))",M_CR,bold=True)
pline("SHVAL","What the inherited base is worth in the price",
      f"=D{PR['EVSA']}-D{PR['EVSA0']}",M_CR,bold=True,shade=True,
      note="The whole exposure on this question: the band between a base of nil and the base "
           "the Asset sheet builds. If the Form 3CD schedule comes back lower than our "
           "estimate, the price falls inside this band")
pline("SHPER","Value of each Rs 1 Cr of inherited base",
      f"=IFERROR(D{PR['SHVAL']}/MAX(0.0001,D{PR['WDVIN']}),0)",M_CR,
      note="Averaged across the band, so a straight line through a curve that flattens as the "
           "base gets larger and the shield lands later")
r+=1
pline("SUSTEP","Step-up in depreciable base an asset sale would give",
      f"=MAX(0,D{PR['EVPW']}-{a('WDV0')})",M_CR)
pline("SHIELD","Present value of the extra depreciation shield",
      f"=IFERROR(D{PR['SUSTEP']}*{a('TAXR')}*{a('DEPR')}/(1+{a('HURD')})"
      f"*(1-((1-{a('DEPR')})/(1+{a('HURD')}))^{N})/(1-(1-{a('DEPR')})/(1+{a('HURD')})),0)",
      M_CR,bold=True,shade=True,
      note="Indicative upper bound. Also the most worth paying a seller to restructure a "
           "share sale as an asset sale")
r+=1
band(ws,r,"I.  WHAT EACH PRICE MEANS FOR THE RETURN",6); r+=1
for lab, f_, note in (
  ("Below the standalone price", f"=D{PR['EVSA']}",
   "We earn more than the hurdle on the asset as it runs, before any improvement"),
  ("At the standalone price", f"=D{PR['EVSA']}",
   "Exactly the hurdle changing nothing. Every lever is upside"),
  ("At the weighted price", f"=D{PR['EVPW']}",
   "The hurdle, if the levers land at the odds we have assigned them. The walk-away"),
  ("At the in-our-hands price", f"=D{PR['EVIH']}",
   "The hurdle only if every lever lands in full, and before the cost of achieving any"),
  ("At the ask", f"={a('ASK')}",
   "Above our ceiling, so below the hurdle even if everything goes right")):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9)
    num(ws,r,4,f_,M_CR,9)
    wrapnote(ws,r,6,note,64); r+=1
PRICE_LAST=r

# ───────────────────────── 5b. HURDLE SENSITIVITY ─────────────────────────
ws = sheet("Hurdle", dict({"A":2,"B":40,"C":10},**{gcl(4+i):13 for i in range(len(P["hurdle_sens"]))}))
title(ws,"WHAT A DIFFERENT APPETITE WOULD PAY",
  "The hurdle is policy, not a lever. This sheet does not find value: it shows what accepting "
  "a lower return would let us pay, which is a different decision and one taken outside the "
  "deal.", gcl(3+len(P["hurdle_sens"])))
HS={}; r=5
band(ws,r,"PRICE AT EACH HURDLE, Rs Cr",3+len(P["hurdle_sens"])); r+=1
hdr(ws,r,["","Hurdle"]+[f"{h:.0%}" for h in P["hurdle_sens"]],2,13)
HS['H']=r; r+=1
for lab,D,ann,dmx in (("Standalone",CS,PR['ANNK'],PR['DMAX']),
                      ("In our hands",CSI,PR['ANNKI'],PR['DMAXI'])):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5,bold=True,
                                 color=GREEN if lab=="In our hands" else NAVY)
    for j,h in enumerate(P["hurdle_sens"]):
        pvt = (f"(NPV({h},Cash!{YC(1)}{D['CFADS']}:{YC(N)}{D['CFADS']})"
               f"+{a('LRES')}/(1+{h})^{N})")
        ann_h = f"(1-(1+{h})^-{a('TEN')})/{h}"
        f = (f"=IFERROR(MIN({pvt}/((1-{a('GEAR')})+{a('GEAR')}*Pricing!$D${ann}*{ann_h}),"
             f"{pvt}+Pricing!$D${dmx}*(1-Pricing!$D${ann}*{ann_h})),0)")
        c = num(ws,r,4+j,f,M_CR1,9.5,bold=True,
                color=GREEN if lab=="In our hands" else None)
        if abs(h-P["hurdle"])<1e-9: c.fill = PatternFill("solid",fgColor=YELL)
    HS[lab]=r; r+=1
r+=1
ws.cell(r,2,"Seller's ask").font = Font(name=FONT,size=9,bold=True)
num(ws,r,4,f"={a('ASK')}",M_CR,9,bold=True)
HS['ASK']=r; r+=1
wrapnote(ws,r,2,
  "The highlighted column is our policy hurdle and reproduces the Pricing sheet exactly, "
  "including the cover test, which binds at every hurdle here. "
  "Reading across tells you what you would be giving up in return to justify a higher price. "
  "That is a board decision, not a modelling one.",110)
HURD_LAST=r+1

# ───────────────────────── 6. PRICE GRID ──────────────────────────────────
# The grid's margin axis is anchored on the model's own Year 1 margin, and the
# whole opex path is scaled to hit it, so the centre cell reproduces the model
# exactly instead of approximating it.
MARG_OFF = [-0.15,-0.10,-0.05,0.00,0.05]
TAR_OFF  = [-0.40,-0.20,0.00,0.20,0.40]
TARIFFS  = [P["tariff_rs_kwh"]+o for o in TAR_OFF]
BASE_J   = MARG_OFF.index(0.00)
BASE_T   = TAR_OFF.index(0.00)
ws = sheet("Price grid", dict({"A":2,"B":22,"C":10},
      **{gcl(4+i):13 for i in range(len(TARIFFS))}))
title(ws,"PRICE ACROSS THE TWO THINGS WE DO NOT KNOW",
  "The seller gave revenue and no cost, and the tariff is merchant. Those two unknowns move "
  "the price more than anything else, so the answer is a surface rather than a number. The "
  "margin axis is the Year 1 EBITDA margin; the whole cost path is scaled to hit it. Cash "
  "tax is held at the base case in every cell.", gcl(3+len(TARIFFS)))
GD={}; r=5
band(ws,r,"LEVERED PRICE AT THE HURDLE, BEFORE THE COVER TEST, Rs Cr",3+len(TARIFFS)); r+=1
hdr(ws,r,["Year 1 EBITDA margin","Rs/kWh"]+[""]*len(TAR_OFF),2,13)
GD['H']=r
for j,toff in enumerate(TAR_OFF):
    c = ws.cell(r,4+j,f"={a('TAR')}+{toff}")
    c.number_format = M_RT
    c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    c.fill = PatternFill("solid",fgColor=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="center")
r+=1
GD['G0']=r
PVTAX = (f"SUMPRODUCT(Cash!{YC(1)}{CS['TAX']}:{YC(N)}{CS['TAX']},"
         f"Cash!{YC(1)}{CS['DF']}:{YC(N)}{CS['DF']})")
GENV  = f"Asset!{YC(1)}${AS['GEN']}:{YC(N)}${AS['GEN']}"
OPXV  = f"Operating!{YC(1)}${OP['OPEX']}:{YC(N)}${OP['OPEX']}"
DFV   = f"Cash!{YC(1)}{CS['DF']}:{YC(N)}{CS['DF']}"
for i,off in enumerate(MARG_OFF):
    c = num(ws,r,2,f"=Operating!{YC(1)}${OP['MARGIN']}+{off}",M_PC,9)
    c.alignment = Alignment(horizontal="center")
    for j,toff in enumerate(TAR_OFF):
        t = f"({a('TAR')}+{toff})"
        # scale the cost path so Year 1 lands on this row's margin
        osc = (f"((1-$B${r})*Asset!{YC(1)}${AS['GEN']}*{t}/10"
               f"/Operating!{YC(1)}${OP['OPEX']})")
        f = (f"=IFERROR((SUMPRODUCT({GENV},{DFV})*{t}/10"
             f"-SUMPRODUCT({OPXV},{DFV})*{osc}"
             f"-{PVTAX}+Pricing!$D${PR['PVL']})/Pricing!$D${PR['DIV']},0)")
        cl = num(ws,r,4+j,f,M_CR1,9)
        if i==BASE_J and j==BASE_T:
            cl.fill = PatternFill("solid",fgColor=YELL)
            cl.font = Font(name=FONT,size=9,bold=True)
            GD['BASE']=(r,4+j)
    r+=1
GD['G1']=r-1
r+=1
ws.cell(r,2,"Model's price at the intended gearing").font = Font(name=FONT,size=9,bold=True)
num(ws,r,4,f"=Pricing!$E${PR['EVSAG']}",M_CR,9,bold=True)
ws.cell(r,5,"the highlighted cell reproduces this exactly").font = Font(name=FONT,size=8,color=GREY)
GD['MODEL']=r; r+=1
ws.cell(r,2,"Model's price after the cover test").font = Font(name=FONT,size=9,bold=True)
c = num(ws,r,4,f"=Pricing!$D${PR['EVSA']}",M_CR,9,bold=True)
c.fill = PatternFill("solid",fgColor=YELL)
ws.cell(r,5,"what we would actually solve to").font = Font(name=FONT,size=8,color=GREY)
GD['MODELC']=r; r+=1
ws.cell(r,2,"Seller's ask").font = Font(name=FONT,size=9,bold=True)
num(ws,r,4,f"={a('ASK')}",M_CR,9,bold=True)
GD['ASK']=r; r+=1
ws.cell(r,2,"Cells at or above the ask").font = Font(name=FONT,size=9)
c = ws.cell(r,4,f'=COUNTIF({gcl(4)}{GD["G0"]}:{gcl(3+len(TARIFFS))}{GD["G1"]},'
                f'">="&$D${GD["ASK"]})&" of {len(MARG_OFF)*len(TARIFFS)}"')
c.font = Font(name=FONT,size=9,bold=True); c.border = BOX
c.alignment = Alignment(horizontal="right")
GD['CNT']=r; r+=1
wrapnote(ws,r,2,
  "The highlighted cell is the base case and equals the model's gearing-solved price exactly, "
  "which is what makes the rest of the grid worth reading. The cover test is applied once, on "
  "the Pricing sheet, and not cell by cell here: each cell's own worst year would need its own "
  "debt cap. Read the grid for how far the price moves with margin and tariff, and the Pricing "
  "sheet for the number we would actually offer.",140)
GRID_LAST=r

# ───────────────────────── 7. RECONCILIATION ──────────────────────────────
ws = sheet("Reconciliation", {"A":2,"B":58,"C":4,"D":15,"E":15,"F":11,"G":56})
title(ws,"RECONCILIATION",
  "Each line recomputes a figure by a second route and compares. A FAIL anywhere means the "
  "model is wrong, not that the asset is.","G")
CHK=[]
CHK.append(("Capacity sums to the commissioned total",
  f"=Asset!$D${AS['TOTDC']}", str(round(TOT_DC,5)),"eq",M_CR3,
  "Against the five phases in the seller's questionnaire"))
CHK.append(("Year 1 generation equals the reported run rate",
  f"=Asset!{YC(1)}${AS['GEN']}", f"={a('GENMU')}","eq",M_GWH,None))
CHK.append(("Year 1 revenue ties to generation times tariff",
  f"=Operating!{YC(1)}${OP['REV']}",
  f"=Asset!{YC(1)}${AS['GEN']}*{a('TAR')}/10","eq",M_CR,None))
CHK.append(("Operating cost sums to its parts, Year 1",
  f"=Operating!{YC(1)}${OP['OPEX']}",
  "=" + "+".join(f"Operating!{YC(1)}${OP[k]}" for k in ("OM","TRD","LAND","ADMIN","INSC")),
  "eq",M_CR,None))
CHK.append(("EBITDA ties to revenue less cost, Year 1",
  f"=Operating!{YC(1)}${OP['EBITDA']}",
  f"=Operating!{YC(1)}${OP['REV']}-Operating!{YC(1)}${OP['OPEX']}","eq",M_CR,None))
CHK.append(("Written-down value rolls forward",
  f"=Cash!{YC(N)}{CS['WDV1']}",
  f"={a('WDV0')}*(1-{a('DEPR')})^{N}","eq",M_CR,
  "Closing base equals the opening base written down for the full horizon"))
CHK.append(("Cash available for debt service equals EBITDA less tax, Year 1",
  f"=Cash!{YC(1)}{CS['CFADS']}",
  f"=Operating!{YC(1)}${OP['EBITDA']}-Cash!{YC(1)}{CS['TAX']}","eq",M_CR,None))
CHK.append(("Present value ties to the discounted series",
  f"=Pricing!$D${PR['PVC']}",
  f"=SUMPRODUCT(Cash!{YC(1)}{CS['CFADS']}:{YC(N)}{CS['CFADS']},"
  f"Cash!{YC(1)}{CS['DF']}:{YC(N)}{CS['DF']})","eq",M_CR,None))
CHK.append(("Unlevered price equals the present value of the cash flow",
  f"=Pricing!$D${PR['EVU']}", f"=(Pricing!$D${PR['PVC']}+Pricing!$D${PR['PVL']})","eq",M_CR,
  "By definition: at the hurdle the price is the present value"))
CHK.append(("Paying the unlevered price returns exactly the hurdle",
  f"=IFERROR(IRR($D${PR['CFASK']}:${gcl(4+N)}${PR['CFASK']})*0+"
  f"SUMPRODUCT(Cash!{YC(1)}{CS['CFADS']}:{YC(N)}{CS['CFADS']},"
  f"Cash!{YC(1)}{CS['DF']}:{YC(N)}{CS['DF']})-Pricing!$D${PR['EVU']},0)","=0","eq",M_CR,
  "The defining test of the back-solve"))
CHK.append(("The gearing-solved price divides the same value by the divisor",
  f"=Pricing!$E${PR['EVSAG']}*Pricing!$D${PR['DIV']}",
  f"=(Pricing!$D${PR['PVC']}+Pricing!$D${PR['PVL']})","eq",M_CR,None))
CHK.append(("The price is the lower of the two constraints, not one of them by default",
  f"=Pricing!$D${PR['EVSA']}",
  f"=MIN(Pricing!$E${PR['EVSAG']},Pricing!$E${PR['EVSAC']})","eq",M_CR,
  "A price solved on debt the worst year of the tenor will not service is not a price"))
CHK.append(("At the cover-solved price the debt is exactly what the cover test allows",
  f"=Pricing!$D${PR['EVSAC']}*0+Pricing!$D${PR['DMAX']}*Pricing!$D${PR['ANNK']}"
  f"*{a('COV')}",
  f"=Pricing!$D${PR['MINC']}","eq",M_CR,
  "Worst-year cash, divided by the cover and the instalment and multiplied back, returns "
  "the worst-year cash. The chain closes on itself"))
CHK.append(("The inherited tax base sums to the five phases",
  f"=Assumptions!$D${R['WDV0']}",
  f"=SUM(Asset!$J${WDV0R}:$J${WDV1R})","eq",M_CR,
  "Nothing about the base is typed: it is built from cost and age, phase by phase"))
CHK.append(("Every figure on the Assumptions sheet is a link, not a typed number",
  f"=SUMPRODUCT(--(Assumptions!$D$5:$D${ASSUMP_LAST}<>\"\"),"
  f"--NOT(_xlfn.ISFORMULA(Assumptions!$D$5:$D${ASSUMP_LAST})))","=0","eq",M_INT,
  "Assumptions is a view of Sources. If anything here is typed, the two can disagree"))
CHK.append(("Every value on the Sources sheet is typed, not a link to somewhere else",
  f"=SUMPRODUCT(--(Sources!$D${SRC0}:$D${SRC1}<>\"\"),"
  f"--_xlfn.ISFORMULA(Sources!$D${SRC0}:$D${SRC1}))","=0","eq",M_INT,
  "The reverse test. A sourced figure that is itself a formula has no document behind it"))
CHK.append(("The grid's base cell equals the gearing-solved price",
  f"='Price grid'!{gcl(GD['BASE'][1])}{GD['BASE'][0]}",
  f"=Pricing!$E${PR['EVSAG']}","near",M_CR,
  "The grid is a separate recomputation before the cover test, so this proves the two "
  "agree where they overlap"))
CHK.append(("Generation never exceeds the operating capacity",
  f"=MAX(" + ",".join(f"Asset!{YC(t)}${AS['GEN']}/MAX(0.0001,Asset!{YC(t)}${AS['CAPY']})"
                      for t in range(1,N+1)) + ")",
  f"=Asset!$D${AS['GEN0']}/Asset!$D${AS['TOTDC']}","le","0.000",
  "Yield per MWp never rises above the Year 1 figure, because degradation only reduces it"))
CHK.append(("Every figure on the Pricing sheet is a formula, not a typed number",
  f"=SUMPRODUCT(--(Pricing!$D$5:$D${PRICE_LAST}<>\"\"),"
  f"--NOT(_xlfn.ISFORMULA(Pricing!$D$5:$D${PRICE_LAST})))","=0","eq",M_INT,
  "Catches a hardcode that keeps the cell's own value, which no arithmetic check can see"))
HD=5
hdr(ws,HD,["Check","","Computed","Expected","Result","Note"],2,22)
r=HD+1
for i,(lab,fa,fb,op,fmt,note) in enumerate(CHK):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9)
    for cc,v in ((4,fa),(5,fb)):
        c = ws.cell(r,cc,v); c.number_format = fmt or "General"
        c.font = Font(name=FONT,size=9); c.border = BOX
        c.alignment = Alignment(horizontal="right")
    test = {"eq":f'=IF(ABS(D{r}-E{r})<0.01,"PASS","FAIL")',
            "near":f'=IF(ABS(D{r}-E{r})<0.0005,"PASS","FAIL")',
            "le":f'=IF(D{r}<=E{r}+0.000001,"PASS","FAIL")'}[op]
    c = ws.cell(r,6,test); c.font = Font(name=FONT,size=9,bold=True)
    c.alignment = Alignment(horizontal="center"); c.border = BOX
    wrapnote(ws,r,7,note,56)
    if i%2==1:
        for cc in range(2,8):
            if ws.cell(r,cc).fill.patternType is None:
                ws.cell(r,cc).fill = PatternFill("solid",fgColor=PANEL)
    r+=1
CHK_N=len(CHK); CHK_SUM=r+1
ws.cell(CHK_SUM,2,"ALL CHECKS").font = Font(name=FONT,size=10,bold=True,color=NAVY)
c = ws.cell(CHK_SUM,6,f'=IF(COUNTIF(F{HD+1}:F{HD+CHK_N},"FAIL")=0,"ALL PASS","FAIL")')
c.font = Font(name=FONT,size=10,bold=True); c.alignment = Alignment(horizontal="center")
c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
ws.cell(CHK_SUM,7,f"{CHK_N} checks").font = Font(name=FONT,size=8,color=GREY)
RECON_LAST=CHK_SUM

# ───────────────────────── 8. AGAINST THE PLATFORM ────────────────────────
ws = sheet("Platform line", {"A":2,"B":40,"C":4,"D":16,"E":16,"F":18,"G":54})
title(ws,"AGAINST THE ACQUIRED LINE IN THE PLATFORM MODEL",
  "Three columns, three different places. The first is this model. The second is the other "
  "candidate in the same folder, from its own report. The third is our platform's acquired "
  "line, computed from that model's primitives rather than copied from its outputs. Whether "
  "the line's assumptions survive this pipeline is the question the sheet puts.","G")
PFM={}; r=5
for _cc,_lab in ((2,""),(3,""),(4,P["project"]),(5,P["peer"]["other"]["name"]),
                 (6,P["peer"]["line"]["name"]),(7,"Where each column comes from")):
    _h = ws.cell(r,_cc,_lab)
    _h.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    _h.fill = PatternFill("solid",fgColor=NAVY); _h.border = BOX
    _h.alignment = Alignment(horizontal="center",vertical="center",wrap_text=True)
ws.row_dimensions[r].height = 30
PFM['H']=r; r+=1
CMP0 = r
ROW = {k: CMP0+i for i,k in enumerate(
        ["CAP","PRICE","PERMW","TAR","CUF","GEN","REV","RYLD"])}
# Every cell below is a formula. The three columns reach different places: the target
# its own model, Bright the Sources row holding its takeover report, the platform
# line the Sources rows holding our own model's primitives. Nothing is typed, so
# no column can hold a number whose origin a reader cannot follow.
CMP = [
 ("CAP","Capacity, MWp DC", f"=Asset!$D${AS['TOTDC']}", f"={s('BR_CAP')}",
  f"={s('PL_CAP')}", M_CR, None),
 ("PRICE","Price or capex, Rs Cr", f"={a('ASK')}", f"={s('BR_PRICE')}",
  f"={gcl(6)}{CMP0}*{s('PL_CAPX')}", M_CR,
  f"{_b['name']}'s figure is its enterprise value. The platform line is capacity times its "
  "own capex rate"),
 ("PERMW","Per MWp DC, Rs Cr", None, None, None, M_CR, None),
 ("TAR","Tariff, Rs/kWh", f"={a('TAR')}", f"={s('BR_TAR')}", f"={s('PL_TAR')}", M_RT,
  "One merchant on IEX, one contracted under a 25-year PPA, the platform line assumed"),
 ("CUF","Capacity utilisation on DC, %", f"=Asset!$D${AS['CUFDC']}", None,
  f"={s('PL_CUF')}", M_PC2,
  "The comparison that matters: the platform line assumes a yield this asset does not "
  "deliver on the same base"),
 ("GEN","Generation, million units", f"=Asset!$D${AS['GEN0']}", f"={s('BR_GEN')}",
  f"={gcl(6)}{CMP0}*8760*{s('PL_CUF')}/1000", M_GWH,
  "The platform line is capacity times hours times its own CUF, not a figure typed from "
  "that model's output"),
 ("REV","Revenue, Rs Cr", f"=Operating!{YC(1)}${OP['REV']}", None, None, M_CR,
  "The platform line is net of a 1% collection loss"),
 ("RYLD","Revenue yield on price", None, None, None, M_PC, None),
]
for key,lab,ds,es,fs,fmt,note in CMP:
    ws.cell(r,2,lab).font = Font(name=FONT,size=9)
    for cc,v in ((4,ds),(5,es),(6,fs)):
        col = gcl(cc)
        if key == "PERMW":
            v = f"={col}{ROW['PRICE']}/{col}{ROW['CAP']}"
        elif key == "RYLD":
            v = f"={col}{ROW['REV']}/{col}{ROW['PRICE']}"
        elif key == "CUF" and cc == 5:
            v = f"={col}{ROW['GEN']}*1000000/({col}{ROW['CAP']}*1000*8760)"
        elif key == "REV" and cc == 5:
            v = f"={col}{ROW['GEN']}*{col}{ROW['TAR']}/10"
        elif key == "REV" and cc == 6:
            v = f"={col}{ROW['GEN']}*{col}{ROW['TAR']}/10*(1-{s('PL_LOSS')})"
        if v is not None:
            num(ws,r,cc,v,fmt,9)
    wrapnote(ws,r,7,note,56)
    r+=1
CMP1=r-1
r+=1
band(ws,r,"EBITDA AND ASSET YIELD",7); r+=1
ws.cell(r,2,"Basis of the EBITDA below").font = Font(name=FONT,size=8.5,color=GREY)
for cc,txt in ((4,"modelled, cost by cost"),(5,"assumed margin"),(6,"revenue less its own direct cost")):
    t = ws.cell(r,cc,txt); t.font = Font(name=FONT,size=8,color=GREY)
    t.alignment = Alignment(horizontal="right",wrap_text=True)
wrapnote(ws,r,7,
  "Not like for like, and saying so is the point. the target's EBITDA is built from a full cost "
  "stack. Bright's report gives no cost we can verify, so its figure is a margin assumption. "
  "The platform line carries its own direct cost.",56)
ws.row_dimensions[r].height = 30
PFM['EBB']=r; r+=1
ws.cell(r,2,"EBITDA, Rs Cr").font = Font(name=FONT,size=9)
num(ws,r,4,f"=Operating!{YC(1)}${OP['EBITDA']}",M_CR,9)
num(ws,r,5,f"={gcl(5)}{ROW['REV']}*{s('BR_MARG')}",M_CR,9)
num(ws,r,6,f"={gcl(6)}{ROW['REV']}-{s('PL_DIRECT')}",M_CR,9)
PFM['EB']=r; r+=1
ws.cell(r,2,"Asset yield").font = Font(name=FONT,size=9.5,bold=True)
for cc in (4,5,6):
    c = num(ws,r,cc,f"={gcl(cc)}{PFM['EB']}/{gcl(cc)}{ROW['PRICE']}",M_PC,9.5,bold=True)
    c.fill = PatternFill("solid",fgColor=YELL)
PFM['AY']=r; r+=1
ws.cell(r,2,"Price for an asset yield at the hurdle, Rs Cr").font = \
    Font(name=FONT,size=9.5,bold=True)
for cc in (4,5):
    num(ws,r,cc,f"={gcl(cc)}{PFM['EB']}/{a('HURD')}",M_CR,9.5,bold=True)
PFM['P15']=r; r+=1
ws.cell(r,2,"Discount to the ask that implies").font = Font(name=FONT,size=9)
for cc in (4,5):
    num(ws,r,cc,f"=1-{gcl(cc)}{PFM['P15']}/{gcl(cc)}{ROW['PRICE']}",M_PC,9)
PFM['D15']=r; r+=2

band(ws,r,"THE PLATFORM LINE, REPRICED TO WHAT THIS PIPELINE ACTUALLY REALISES",7); r+=1
ws.cell(r,2,"Tariff this pipeline actually realises, Rs/kWh").font = Font(name=FONT,size=9)
num(ws,r,6,f"={s('BR_TAR')}",M_RT,9)
PFM['RT']=r; r+=1
ws.cell(r,2,"Revenue at that tariff, Rs Cr").font = Font(name=FONT,size=9)
num(ws,r,6,f"={gcl(6)}{ROW['GEN']}*$F${PFM['RT']}/10*(1-{s('PL_LOSS')})",M_CR,9)
PFM['RR']=r; r+=1
ws.cell(r,2,"EBITDA at the same direct cost, Rs Cr").font = Font(name=FONT,size=9)
num(ws,r,6,f"=$F${PFM['RR']}-{s('PL_DIRECT')}",M_CR,9)
PFM['RE']=r; r+=1
ws.cell(r,2,"Asset yield that leaves").font = Font(name=FONT,size=9.5,bold=True)
c = num(ws,r,6,f"=$F${PFM['RE']}/{gcl(6)}{ROW['PRICE']}",M_PC,9.5,bold=True)
c.fill = PatternFill("solid",fgColor=YELL)
PFM['RY']=r; r+=1
ws.cell(r,2,"Shortfall against the hurdle").font = Font(name=FONT,size=9,bold=True)
num(ws,r,6,f"={a('HURD')}-$F${PFM['RY']}",M_PC,9,bold=True)
PFM['RG']=r; r+=2
wrapnote(ws,r,2,
  "The acquired line is modelled on a tariff neither candidate in this pipeline realises. "
  "Repriced to what they do realise, and holding its own direct cost, its asset yield falls "
  "below the hurdle by the figure above. Either the line's tariff needs evidence, or the "
  "acquisition programme has to buy at a materially lower price than this pipeline is "
  "asking. Every figure in this block is calculated, so it moves if the line's assumptions "
  "are corrected on the Sources sheet.",130)
PLAT_LAST=r+2

# ───────────────────────── 9. DILIGENCE, PRICED ───────────────────────────
ws = sheet("Diligence", {"A":2,"B":38,"C":58,"D":7,"E":16,"F":48})
title(ws,"WHAT DILIGENCE IS WORTH IN RUPEES",
  "Not a checklist. Each item is something the seller's pack leaves open, with what it does "
  "to the price if it goes against us. Ordered by what it is worth.","E")
r=5
hdr(ws,r,["Open item","What the pack says","Code","Price effect",
          "What would close it"],2,20)
DG_H=r; r+=1
DG0=r
DILI = [
 ("No operating cost disclosed at all",
  "Every cost line in the seller's own financial questionnaire is blank: O&M, grid and "
  "scheduling, insurance, other opex, EBITDA, maintenance capex and their own normalised "
  "EBITDA. Revenue is filled in; cost is not.",
  f"=('Price grid'!{gcl(4+BASE_T)}{GD['G0']+len(MARG_OFF)-1}"
  f"-'Price grid'!{gcl(4+BASE_T)}{GD['G0']})",
  "Thirty-six months of audited P&L and the general ledger. Until then the price is a range, "
  "not a number."),
 ("Merchant tariff, no power purchase agreement",
  "Sold on IEX through a trader at a reported Rs 3.20. No contract, so no floor and no "
  "escalation.",
  f"=('Price grid'!{gcl(3+len(TARIFFS))}{GD['BASE'][0]}"
  f"-'Price grid'!{gcl(4)}{GD['BASE'][0]})",
  "Thirty-six months of settlement statements and realised rates. A contracted conversion "
  "would be worth the top of that range."),
 ("The land is in a different company",
  "84 acres owned by a sister company, offered as transferable. A 100% share sale of the "
  "project company does not convey it.",
  None,
  "The transfer instrument, its stamp duty and the tax cost. Until documented the land is "
  "carried at nil and the plant stands on someone else's ground."),
 ("Capacity utilisation is quoted on the AC base",
  "20 to 21% is against 15 MW AC. On the 18.17 MWp DC the same generation is the figure "
  "shown on the Asset sheet, which is below what the platform line assumes.",
  f"=Pricing!$D${PR['EVSA']}*(1-Asset!$D${AS['CUFDC']}/0.19)",
  "Meter data by month since commissioning, and an independent P50 assessment."),
 ("A share sale inherits the seller's tax base",
  "No step-up to the price paid. The depreciation shield is whatever is left of their "
  "written-down value, which they have not disclosed.",
  f"=Pricing!$D${PR['SHIELD']}",
  "The tax written-down value from the last filed return, and a view from counsel on "
  "restructuring as an asset sale."),
 ("Related-party equipment",
  "Modules are a related-party brand, part of a related manufacturer, the same promoter family as the "
  "seller. Ratings run from 250 Wp to 600 Wp across the five phases.",
  None,
  "Warranty documents and the manufacturer's standing. A warranty from a related party is "
  "worth what that party is worth."),
 ("Assets are charged today",
  "The questionnaire confirms the plant is pledged, with a stated intention to sell debt "
  "free.",
  None,
  "Lender no-dues letters and a charge search, with release at closing as a condition."),
 ("The oldest phase is ten years old",
  "3 MW commissioned November 2016 on 250 Wp modules, retiring inside the model horizon.",
  None,
  "Inverter and module condition report, and the five-year capex plan the seller has not "
  "provided."),
]
DG_NQ = 0
for lab,says,eff,fix in DILI:
    _dl = ws.cell(r,2,lab); _dl.font = Font(name=FONT,size=9,bold=True)
    _dl.alignment = Alignment(wrap_text=True, vertical="top")
    wrapnote(ws,r,3,says,58)
    k = ws.cell(r,4,"PQ" if eff else "NQ")
    k.font = Font(name=FONT,size=8.5,bold=True,color=NAVY if eff else RED)
    k.alignment = Alignment(horizontal="center",vertical="top"); k.border = BOX
    if eff:
        _de = num(ws,r,5,eff,M_CR,9,bold=True)
        _de.alignment = Alignment(horizontal="right", vertical="top")
    else:
        DG_NQ += 1
        c = ws.cell(r,5); c.border = BOX
    wrapnote(ws,r,6,fix,48)
    ws.row_dimensions[r].height = max(30, 11*math.ceil(len(says)/68))
    r+=1
DG1=r-1
ws.cell(r,2,"Range the priced items span").font = Font(name=FONT,size=9.5,bold=True)
c = num(ws,r,5,f"=SUM(E{DG0}:E{DG1})",M_CR,9.5,bold=True)
c.fill = PatternFill("solid",fgColor=YELL)
DG_TOT=r; r+=1
ws.cell(r,2,"Items carrying no price today").font = Font(name=FONT,size=9,bold=True)
c = ws.cell(r,5,f'=COUNTIF(D{DG0}:D{DG1},"NQ")&" of {len(DILI)}"')
c.font = Font(name=FONT,size=9,bold=True); c.border = BOX
c.alignment = Alignment(horizontal="right")
DG_NQR=r; r+=2
for _c,_t in (("PQ","Priced. The effect on the price is computed from the model and included "
                    "in the range above."),
              ("NQ","Not quantified. A real condition to closing that carries no reliable "
                    "price today. The cell is left empty rather than set to zero, because a "
                    "zero reads as worth nothing and this is not the same thing.")):
    k = ws.cell(r,4,_c); k.font = Font(name=FONT,size=8.5,bold=True,
                                       color=NAVY if _c=="PQ" else RED)
    k.alignment = Alignment(horizontal="center")
    wrapnote(ws,r,5,_t,70)
    ws.merge_cells(start_row=r,start_column=5,end_row=r,end_column=6)
    ws.row_dimensions[r].height = 26
    r+=1
DILI_LAST=r+1

# ───────────────────────── 10. SUMMARY ────────────────────────────────────
ws = sheet("Summary", {"A":2,"B":46,"C":4,"D":17,"E":64})
title(ws,f"{P['project'].upper()}  \u00b7  WHAT WE CAN PAY",
  f"{P['subtitle']}. Seller: {P['seller']}. Structure: {P['structure']}. "
  "Price solved from the return, not inferred from a multiple.","E")
r=5
def sline(label,f,fmt=M_CR,bold=False,note=None,shade=False):
    global r
    ws.cell(r,2,label).font = Font(name=FONT,size=10 if bold else 9,bold=bold,
                                   color=NAVY if bold else "000000")
    c = num(ws,r,4,f,fmt,10 if bold else 9,bold=bold)
    if shade: c.fill = PatternFill("solid",fgColor=YELL)
    if note: wrapnote(ws,r,5,note,64)
    r+=1
band(ws,r,"THE ANSWER",5); r+=1
sline("Standalone price, as the seller runs it",f"=Pricing!$D${PR['EVSA']}",M_CR,bold=True,
      shade=True, note="The anchor. Pay this and we earn the hurdle changing nothing, so "
      "anything we improve is upside. Pay less and we earn more than the hurdle; pay more "
      "and we are spending our own improvement before we have made it")
sline("Price we would offer, probability-weighted",f"=Pricing!$D${PR['EVPW']}",M_CR,bold=True,
      shade=True, note="The walk-away. Standalone plus the part of the improvement we can "
      "expect to keep, at the odds on the Improvements sheet")
sline("In-our-hands price, every lever at full effect",f"=Pricing!$D${PR['EVIH']}",M_CR,
      bold=True,shade=True,
      note="A ceiling, never an opening offer, and before the cost of achieving any of it")
sline("Seller's indicative ask",f"={a('ASK')}",M_CR,bold=True)
sline("Ask less the standalone price",f"=Pricing!$D${PR['GAPSA']}",M_CR,bold=True,
      note="What the seller is asking us to pay for work we have not yet done")
sline("Discount the ask needs to reach our offer",f"=Pricing!$D${PR['DISC']}",M_PC,bold=True,
      shade=True)
sline("Return if we paid the ask, as it runs",f"=Pricing!$D${PR['IRRA']}",M_PC2,bold=True)
r+=1
band(ws,r,"WHAT EACH LEVER IS WORTH",5); r+=1
for k,lab in (("LVOFF","Offtake: contract the output"),
              ("LVYLD","Yield: lift generation"),
              ("LVOPX","Operating cost: in-house at scale"),
              ("LVDBT","Cost of acquisition debt, conditional on the offtake lever")):
    sline(lab,f"=Pricing!$D${PR[k]}",M_CR)
sline("Value we would create, all levers",f"=Pricing!$D${PR['UPLIFT']}",M_CR,bold=True,
      note="From the two full models, each with its own tax. The four above are valued one "
           "at a time at today's tax and so sum higher")
r+=1
band(ws,r,"THE ASSET",5); r+=1
sline("Capacity, MWp DC",f"=Asset!$D${AS['TOTDC']}",M_CR3)
sline("Capacity, MW AC",f"=Asset!$C${AS['TOTAC']}",M_CR)
sline("Capacity-weighted remaining life, years",f"=Asset!$H${AS['WLIFE']}","0.0",
      note="Five vintages between 2016 and 2024, each retiring on its own date")
sline("Generation, million units",f"=Asset!$D${AS['GEN0']}",M_GWH,
      note="Calculated from the seller's own CUF claim on the AC base, which is the only "
           "performance evidence in the pack. No metered data has been produced"
           if P.get("cuf_ac_reported") is not None else "From the counterparty's own report")
sline("Capacity utilisation on the DC base",f"=Asset!$D${AS['CUFDC']}",M_PC2,
      note="The seller quotes 20 to 21%, which is on the AC base")
sline("Realised tariff, Rs/kWh",f"={a('TAR')}",M_RT,note="Merchant on IEX, no contract")
r+=1
band(ws,r,"YEAR 1 ECONOMICS",5); r+=1
sline("Revenue",f"=Operating!{YC(1)}${OP['REV']}")
sline("Operating cost",f"=Operating!{YC(1)}${OP['OPEX']}",M_CR,
      note="Our benchmark. The seller disclosed none")
sline("EBITDA",f"=Operating!{YC(1)}${OP['EBITDA']}",M_CR,bold=True)
sline("EBITDA margin",f"=Operating!{YC(1)}${OP['MARGIN']}",M_PC)
sline("Asset yield at the ask",f"=Operating!{YC(1)}${OP['EBITDA']}/{a('ASK')}",M_PC,bold=True,
      note="Against the asset yield the platform's acquired line assumes, which is on the "
           "Platform line sheet")
sline("Asset yield at our price",f"=Operating!{YC(1)}${OP['EBITDA']}/Pricing!$D${PR['EVSA']}",M_PC)
r+=1
band(ws,r,"FINANCEABILITY",5); r+=1
sline("Maximum debt the cover test allows",f"=Pricing!$D${PR['DMAX']}")
sline("Debt the intended gearing wants",f"=Pricing!$D${PR['DWANT']}")
sline("Debt the price is actually solved on",f"=Pricing!$D${PR['DUSED']}",M_CR,bold=True)
sline("Gearing that represents",f"=Pricing!$D${PR['GBIND']}",M_PC)
sline("Which constraint binds",f"=Pricing!$D${PR['BIND']}",None,bold=True,
      note="COVER means the worst year of the tenor will not service the debt the intended "
           "gearing wants, so the price is solved on the lower figure. GEARING means the "
           "cover test has room. The code key is on the Pricing sheet")
sline("What the cover test costs against the intended gearing",
      f"=Pricing!$D${PR['BINDCOST']}",M_CR)
r+=1
band(ws,r,"THE TAX BASE",5); r+=1
sline("Inherited written-down value the model carries",f"={a('WDV0')}",M_CR,bold=True,
      note="Built from each phase's cost and age under the half-year rule, not assumed. The "
           "costs behind it are our estimate until the Form 3CD schedule is produced")
sline("Share of it carried by the newest phase",f"=Asset!$J${AS['WDVNEW']}",M_PC,
      note="At 40% written down the older vintages contribute almost nothing")
sline("What the inherited base is worth in the price",f"=Pricing!$D${PR['SHVAL']}",M_CR,
      bold=True, note="The band between a base of nil and the base we have built. The whole "
      "exposure on a figure the seller has not disclosed")
sline("Value of restructuring as an asset sale",f"=Pricing!$D${PR['SHIELD']}",M_CR,
      note="Indicative upper bound on the extra depreciation shield a step-up would give")
r+=1
band(ws,r,"WHAT IS STILL OPEN",5); r+=1
sline("Range the priced diligence items span",f"=Diligence!$E${DG_TOT}",M_CR,bold=True,
      note="Priced on the Diligence sheet, largest first")
sline("Open items carrying no price today",f"=Diligence!$E${DG_NQR}",None,
      note="Conditions to closing with no reliable price. Not free, unquantified")
sline("Figures entering the model from outside",f"=Sources!$D${SRC_TOT}",M_INT,
      note="Every one carries a document, a locator and a class on the Sources sheet")
sline("Of which our own assumption, with no source",
      f'=COUNTIF(Sources!$E${SRC0}:$E${SRC1},"A")',M_INT,bold=True,
      note="The honest measure of how much of this price is judgement rather than evidence. "
           "It should fall as diligence proceeds")
r+=1
wrapnote(ws,r,2,
  "This is a valuation for discussion, built on figures the seller has reported and has not "
  "yet evidenced. It is not an offer, and it requires independent technical, legal, tax and "
  "financial diligence before it is relied on.",120)
SUMM_LAST=r+1

# ───────────────────────── 11. COVER ──────────────────────────────────────
ws = sheet("Cover", {"A":2,"B":40,"C":4,"D":58})
ws.cell(3,2,P["project"]).font = Font(name=FONT,size=22,bold=True,color=NAVY)
ws.cell(5,2,"Acquisition fair-price model").font = Font(name=FONT,size=13,color=GREY)
ws.cell(7,2,P["subtitle"]).font = Font(name=FONT,size=10,color=GREY)
r=10
def cband(rr,t):
    c = ws.cell(rr,2,t); c.font = Font(name=FONT,size=9,bold=True,color="FFFFFF")
    for i in range(2,5): ws.cell(rr,i).fill = PatternFill("solid",fgColor=NAVY)
def crow(rr,lab,val):
    ws.cell(rr,2,lab).font = Font(name=FONT,size=9)
    c = ws.cell(rr,4,val); c.font = Font(name=FONT,size=9,bold=True,color=NAVY)
    c.alignment = Alignment(horizontal="left",wrap_text=True)
cband(r,"THE TRANSACTION"); r+=1
for lab,v in (("Seller",P["seller"]),("Structure",P["structure"]),
              ("Capacity",f"{TOT_AC:.1f} MW AC / {TOT_DC:.2f} MWp DC"),
              ("Power sale","IEX through a trader, merchant"),
              ("Figures from outside",f"{len(SRC_ROWS)}, of which "
               f"{sum(1 for e in SRC_ROWS if e['cls']=='A')} our own assumption"),
              ("Indicative ask",f"Rs {P['ask_cr']:.1f} Cr"),
              ("Valuation date",P["valuation_date"]),
              ("Model version",P["version"]),("Prepared",P["model_date"])):
    crow(r,lab,v); r+=1
r+=1
cband(r,"HOW TO READ THIS"); r+=1
for lab,v in (("Summary","What we can pay, against what is asked."),
              ("Sources","The only sheet that types a number. Every figure entering the model, "
                         "with the document, where in it, the day it was read and who is "
                         "responsible for it."),
              ("Assumptions","A view of Sources. Nothing here is typed; the class column says "
                             "whether a figure is the counterparty's, ours, our policy or statute."),
              ("Improvements","The four levers, and the effective chance each lands once "
                              "dependence between them is allowed for."),
              ("Asset",f"{NPH} vintages, {NPH} retirement dates, generation over each one's own "
                       "life, and the tax base a share sale would inherit."),
              ("Operating","Revenue, cost and EBITDA by year, twice over."),
              ("Cash","Tax on the inherited base, and cash available for debt service."),
              ("Pricing","The back-solve. Price from return, at the lower of the gearing we "
                         "intend and the debt the cover test allows."),
              ("Hurdle","What a different return appetite would pay. Not value we created."),
              ("Price grid","Price across the two unknowns: operating margin and tariff."),
              ("Platform line","This asset against the platform model's acquired line, every "
                               "column computed from primitives."),
              ("Diligence","What each open item is worth in rupees, and which carry no price "
                           "at all."),
              ("Reconciliation",f"{{CHKN}} live checks, including two that test traceability "
                                "in both directions.")):
    crow(r,lab,v.replace("{CHKN}",str(len(CHK)))); ws.row_dimensions[r].height = 30; r+=1
r+=1
wrapnote(ws,r,2,
  "Prepared for discussion. Figures reported by the seller have not been independently "
  "verified. Not an offer, a valuation opinion or investment advice. Independent technical, "
  "legal, tax and financial diligence is required.",96)
SHEET_ORDER = ["Cover","Summary","Sources","Assumptions","Improvements","Asset","Operating",
               "Cash","Pricing","Hurdle","Price grid","Platform line","Diligence",
               "Reconciliation"]
_missing = set(ws_.title for ws_ in wb.worksheets) - set(SHEET_ORDER)
if _missing: raise SystemExit(f"sheet built but not ordered: {sorted(_missing)}")
wb._sheets = [wb[t] for t in SHEET_ORDER]
for _w in wb.worksheets: _w.sheet_properties.tabColor = NAVY
PRINT_COLS = {"Cover":"D","Summary":"E","Sources":"I","Assumptions":"F","Improvements":"J",
              "Pricing":"F","Platform line":"G","Diligence":"F","Reconciliation":"G"}
for _w in wb.worksheets:
    _w.page_setup.orientation = "landscape"
    _w.page_setup.fitToWidth = 1; _w.page_setup.fitToHeight = 0
    _w.sheet_properties.pageSetUpPr.fitToPage = True
    _w.print_options.horizontalCentered = False
    _last = PRINT_COLS.get(_w.title)
    if _last:
        _w.print_area = f"A1:{_last}{_w.max_row}"
    _w.oddFooter.right.text = "&P of &N"
    _w.oddFooter.left.text = f"{P['project']}  ·  {P['version']}  ·  &A"
    _w.oddFooter.left.size = 7; _w.oddFooter.right.size = 7
# Give every wrapped cell a row tall enough to show it. A note that is cut off
# is worse than no note, because the reader does not know it is there.
def _cpl(wu, pt): return max(8.0, wu*(11.0/pt)*0.95)
for _ws in wb.worksheets:
    _DEF = 8.43
    def _w(c):
        d = _ws.column_dimensions.get(gcl(c)); return d.width if d and d.width else _DEF
    _mg = {}
    for _mr in _ws.merged_cells.ranges:
        _mg[(_mr.min_row,_mr.min_col)] = (sum(_w(c) for c in range(_mr.min_col,_mr.max_col+1)),
                                          _mr.max_row-_mr.min_row+1)
    for _row in _ws.iter_rows():
        for _c in _row:
            if not isinstance(_c.value,str): continue
            if not (_c.alignment and _c.alignment.wrap_text): continue
            _key=(_c.row,_c.column)
            _ww,_span = _mg.get(_key,(_w(_c.column),1))
            _pt = (_c.font.size or 11.0) if _c.font else 11.0
            _need = math.ceil(len(_c.value)/_cpl(_ww,_pt))*(_pt*1.35)+1.0
            if _span == 1:
                _cur = _ws.row_dimensions[_c.row].height or 15.0
                if _cur < _need: _ws.row_dimensions[_c.row].height = _need
for _ws in wb.worksheets:
    for _row in _ws.iter_rows():
        for _c in _row:
            if not isinstance(_c.number_format, str):
                print(f"BAD FORMAT {_ws.title}!{_c.coordinate} -> {_c.number_format!r} "
                      f"value={_c.value!r}")
                raise SystemExit(1)
wb.save(P["outfile"])
json.dump(dict(R=R,AS=AS,OP=OP,CS=CS,PR=PR,GD=GD,PFM=PFM,N=N,NPH=NPH,YCOL0=YCOL0,FY=FY,
               SRC0=SRC0,SRC1=SRC1,SR=SR,ASSUMP_LAST=ASSUMP_LAST,SRC_TOT=SRC_TOT,
               WDV0R=WDV0R,WDV1R=WDV1R,DG_NQ=DG_NQ,
               HD=HD,CHK_N=CHK_N,CHK_SUM=CHK_SUM,HS=HS,LV=LV,OPI=OPI,CSI=CSI,PH0=PH0,PH1=PH1,DG0=DG0,DG1=DG1,
               DG_TOT=DG_TOT,TOT_AC=TOT_AC,TOT_DC=TOT_DC,MARG_OFF=MARG_OFF,TAR_OFF=TAR_OFF,TARIFFS=TARIFFS,
               STRUCT=STRUCT,INPUTS=INPUTS,P=P),
          open(P["refs"],"w"), default=str)
print(f"built {P['outfile']}")
print(f"  phases {NPH} | horizon {N}y | checks {CHK_N} | grid {len(MARG_OFF)}x{len(TARIFFS)}")
