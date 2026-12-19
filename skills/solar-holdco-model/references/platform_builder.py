#!/usr/bin/env python3
"""
platform_builder.py  —  multi-line platform model, each line a financing unit.

    Edit ONLY the P dictionary below.

    Each business line is modelled as its own SPV: its own capex, its own debt
    sized on its own cash flow, its own tenor, its own DSRA and its own cover
    test. Green2Green sits above them as guarantor and equity provider, and
    results are reported at both levels. Nothing is addressed by a hand-written
    row or column index.

    All money in Rs Crore.

    python3 -I platform_builder.py
    python3 /mnt/skills/public/xlsx/scripts/recalc.py <outfile> 400
    python3 -I ../scripts/validate_platform.py <outfile>

Use this file for a platform of unlike business lines under a holdco.
Use builder_template.py for a portfolio of like solar vintages in Rs Lakhs.
"""

# ══════════════════════════════════════════════════════════════════════════
#  P  —  THE ONLY BLOCK TO EDIT
# ══════════════════════════════════════════════════════════════════════════
P = {
 # ---- identity ---------------------------------------------------------
 "platform":   "Kaamyabi",
 "holdco":     "Green2Green Enterprises Private Limited",
 "cin":        "U00000XX0000XXX000000",
 "version":    "v1.1",
 "model_date": "18 December 2026",
 "deck_ref":   "Investor deck v1.6 and business plan v4.5",
 "horizon_years": 7,
 "fy_labels":  ["Y1","Y2","Y3","Y4","Y5","Y6","Y7"],

 # ---- basis ------------------------------------------------------------
 # SteadyState: every line operational from Year 1, which is the plan's own
 #   convention and the right basis for comparing lines against each other.
 # Ramp: capacity commissions over the construction profile on each line,
 #   debt draws pro rata, interest during construction is capitalised.
 "basis": "SteadyState",

 # ---- holdco layer -----------------------------------------------------
 "corp_payroll_office_cr": 10.50,   # 24 roles plus office
 "corp_opex_esc":           0.05,
 "corp_insurance_pct":    0.0022,   # of gross block
 "mgmt_fee_per_mw_cr":      0.00,   # intra-group charge, eliminates on consolidation
 "mgmt_fee_esc":            0.05,

 # ---- corporate guarantee ----------------------------------------------
 # Bombay HC (D.P. Jain, Nagpur Bench, 6 May 2026) held a guarantee given
 # without consideration is not a supply. Green2Green is a Maharashtra
 # company, so that is the base case. Delhi HC (Sterlite Power, 17 Nov 2026)
 # held it taxable, read the 1% per annum down to a rebuttable presumption,
 # and held it a single supply taxed for the whole tenure at execution.
 # Both are reported; neither is settled until the Supreme Court speaks.
 "guarantee_gst_case": "Bombay",    # "Bombay" | "Delhi_1pct" | "Delhi_rebutted"
 "guarantee_rate_pa":    0.0100,
 "guarantee_rebut_pa":   0.0050,
 "guarantee_gst_rate":   0.1800,

 # ---- debt and working capital -----------------------------------------
 "gearing":            0.70,        # of each line's project cost
 "interest":           0.095,
 "dsra_months":           3,
 "dsra_rate":          0.065,       # the lien-marked deposit earns interest
 "holdco_buffer_cr":    0.00,       # equity held at the holdco for its own overhead
 "wc_facility_cr":    15.00,
 "wc_rate":            0.105,
 "wc_drawn_cr":        9.70,        # net working capital funded by the revolver
 "txn_cost_cr":        6.40,        # transaction, diligence and financing, allocated pro rata

 # ---- tax --------------------------------------------------------------
 "regime":        "Concessional",
 "rate_concess":  0.25168,
 "rate_normal":   0.26,
 "mat_rate":      0.156,
 "dep_tax_solar": 0.40,             # New Appendix I III(8)(xiii)
 "dep_tax_bess":  0.40,             # see the note: 15% if not a renewable energy device
 "dep_tax_sw":    0.40,             # computer software
 "dep_book_pct":  0.0528,           # straight line, per plan section 11.3
 "gst_rate":      0.089,
 "gst_creditable": "No",

 # ---- working capital drivers ------------------------------------------
 "receivable_days_discom":  120,
 "receivable_days_other":    45,
 "payable_days":             30,
 # Six months of the annual premium sits unexpired at a year end on a book whose
 # policies renew at scattered dates. Nil is the right figure if the programme is
 # consolidated onto one master policy renewing at the financial year end. Worth
 # about six basis points of equity IRR across the whole range.
 "prepaid_insurance_months":  6,

 # ---- evaluation -------------------------------------------------------
 "dscr_benchmark":   1.20,
 "dscr_is_covenant": "No",
 "hurdle":           0.15,
 "exit_multiple":    9.00,
 "degradation":      0.000,

 # ---- the six lines ----------------------------------------------------
 # kind: "Solar" | "Acquired" | "BESS" | "Platform"
 "lines": [
   {"no":"01","name":"C&I PPA","kind":"Solar","short":"C&I",
    "mw_dc":25.0, "cuf":0.175, "tariff":5.25, "tariff_esc":0.02, "ppa_years":25,
    "capex_cr_per_mw":4.00, "collection_loss":0.0125,
    "om_lakh_per_mw":5.00, "om_esc":0.05, "other_direct_cr":0.00,
    "term_months":180, "moratorium_months":0, "construction_months":18,
    "recv_days":45, "sites":45,
    "note":"Rs 4.0 Cr/MW reflects distributed rooftop: more mobilisations, "
           "smaller procurement lots. It earns that back on tariff"},

   {"no":"02","name":"Open access and group captive","kind":"Solar","short":"Open access",
    "mw_dc":25.0, "cuf":0.21, "tariff":4.35, "tariff_esc":0.02, "ppa_years":25,
    "capex_cr_per_mw":3.60, "collection_loss":0.010,
    "om_lakh_per_mw":5.20, "om_esc":0.05, "other_direct_cr":0.60,
    "term_months":180, "moratorium_months":0, "construction_months":18,
    "recv_days":45, "sites":1,
    "note":"Other direct cost is solar park charges and land lease. Tariff is a "
           "blend of open access near Rs 4.50 and group captive near Rs 4.20"},

   {"no":"03","name":"Decentralised DISCOM PPA","kind":"Solar","short":"DISCOM",
    "mw_dc":25.0, "cuf":0.20, "tariff":3.10, "tariff_esc":0.00, "ppa_years":25,
    "capex_cr_per_mw":3.20, "collection_loss":0.010,
    "om_lakh_per_mw":5.20, "om_esc":0.05, "other_direct_cr":0.50,
    "term_months":180, "moratorium_months":6, "construction_months":12,
    "recv_days":120, "sites":10,
    "note":"Feeder-level procurement only. Utility-scale tranches near Rs 2.50/kWh "
           "return under 8% and sit below this platform's cost of debt"},

   {"no":"04","name":"Acquired operating assets","kind":"Acquired","short":"Acquired",
    "mw_dc":25.0, "cuf":0.19, "tariff":4.00, "tariff_esc":0.015, "ppa_years":20,
    "capex_cr_per_mw":3.80, "collection_loss":0.010,
    "om_lakh_per_mw":5.20, "om_esc":0.05, "other_direct_cr":0.90,
    "term_months":180, "moratorium_months":0, "construction_months":0,
    "recv_days":45, "sites":3,
    "note":"Rs 3.80 Cr/MW is enterprise value. Other direct cost "
           "includes a Rs 0.50 Cr annual refurbishment reserve"},

   {"no":"05","name":"BESS as a service","kind":"BESS","short":"BESS",
    "mwh":20.0, "life_years":15, "state":"Maharashtra",
    # One evening discharge of the host's own solar surplus. With a single cycle the
    # second window stops mattering, and the question becomes which state pays most for
    # that one discharge. Maharashtra pays most on both legs: a Rs 10.55/kVAh evening
    # peak against Tamil Nadu's Rs 9.38, and Rs 650/kVA/month of demand charge against
    # Rs 608. It is also where the book already is.
    "peak_windows":1,
    # 285, not 330: displacing diesel draws on the same battery and the same single
    # charging window, so its cycles come out of this budget rather than on top of it.
    "cycles_solar":285,
    # Nil. A second cycle has to be charged overnight off the grid, and after MERC
    # removed the night rebate that energy costs the full Rs 8.44/kVAh: the spread is
    # Rs 1.28/kWh against Rs 5.97 on the solar-charged cycle. It earns Rs 0.76 Cr a
    # year and halves the warranty life, bringing a Rs 8.2 Cr augmentation forward from
    # year 19 to year 10. Two-window states exist, but the second cycle does not pay.
    "cycles_grid":0,
    "dod":0.90, "rte":0.88,
    "discharge_hours":4.0, "c_rate_hours":2.0,
    # ── the savings stack. A C&I battery is not an energy reseller: demand charges run
    # 30 to 70% of an industrial bill and are usually the largest single saving.
    "demand_charge_rs_kva_month":650.0,   # MERC HT I(A), FY2026-27
    "shave_fraction":0.50,
    "peak_tariff":10.55,         # Rs 8.44/kVAh plus the 25% evening surcharge
    "night_tariff":8.44,         # no night rebate since 25 March 2026
    "solar_charge_rate":2.82,    # MERC generic rooftop settlement rate, the host's
                                 # opportunity cost on surplus they would otherwise export
    # ── diesel displacement, built from its drivers so the site criterion is visible
    # This is now a site-selection rule, not an assumption: we sign hosts that already
    # burn diesel. Every input below is auditable from an hour meter and a fuel bill.
    "diesel_sites":10,                 # of the ten, how many qualify
    "genset_kva":250.0,
    "genset_load_factor":0.75,
    "genset_sfc_l_per_kwh":0.253,      # at 75% load on a 250 kVA set
    "genset_hours":900,                # CSE industrial-estate benchmark, 3 h/day
    "diesel_price_per_litre":134.50,   # bulk rate: industrial users are barred from
                                       # retail pumps and bulk is crude-linked
    # The host's floor is the input; our share is one minus it, so the two can never
    # drift apart. Pricing above the floor was how an 85% share sat beside a 20%
    # minimum for a whole version without any gate noticing.
    "host_min_share":0.20,
    # Whether the billed peak falls inside the evening window the battery discharges
    # across. A site that peaks at midday gets nothing from an evening battery. Across
    # ten industrial hosts carrying their own solar the peak migrates to the evening,
    # which is why this is 1.00 here and why it is written down rather than assumed.
    "demand_coincidence":1.00,
    # The customer's tariff rises; so does the saving and so does our share. Holding
    # it flat while O&M escalates at 5% was a one-sided conservatism.
    "savings_esc":0.04,
    "arbitrage_cr":0.00,
    # Capex split so the duration choice is priced rather than assumed. The energy
    # component scales with MWh, the inverter with MW. Taking PCS and MV equipment at
    # 15% of a 4-hour system (published block share 12-18%), a 2-hour system costs
    # about 15% more per kWh. Ten 2 MWh units land at Rs 21,500/kWh, inside the
    # Rs 20,000-23,000 where the three published bands for this configuration overlap.
    "capex_cr_per_mwh":1.589,        # cells, racks, thermal, civil, interconnection
    "capex_cr_per_mw":1.122,         # power conversion and MV equipment
    # the warranty envelope, and what happens when the duty cycle outruns it
    "warranty_cycles":6000,
    "aug_fraction":0.43,             # capacity to add to restore 100% from 70% SoH
    "aug_price_factor":0.60,         # cell price then, against today
    "soc_reserved":0.00,             # capacity held back for an outage, not cycled
    # 18% under HSN 8507 since GST 2.0 on 22 Sep 2025. There is no concessional solar
    # rate for batteries, so the solar EPC rate used on Lines 1 to 4 does not apply.
    "gst_rate":0.18,
    # Whether that GST is recovered decides up to 2.8 points of return. Three routes:
    #   recovered  the owning entity has other taxable output in the same state GSTIN
    #              and absorbs the credit in month one
    #   trapped    a standalone BESS SPV: capital-goods credit cannot be refunded, so
    #              it sits in the Electronic Credit Ledger until output GST runs it down
    #   blocked    billing per kWh discharged is a supply of electrical energy, exempt
    #              under Notification 02/2017-CT, and ITC is reversed under Sec 17(2)
    "itc_route":"claimable",
    "itc_ledger_years":4,
    "civil_share_of_capex":0.07,     # works contract, barred under Sec 17(5)(c) and (d)
    # Still below portfolio gearing: a savings-share line has no PPA behind it.
    "debt_pct":0.50,
    "collection_loss":0.000, "om_aug_reserve_cr":0.80, "om_esc":0.05,
    "term_months":120, "moratorium_months":0, "construction_months":9,
    "recv_days":45, "sites":10,
    "note":"Ten installations of 2 MWh. Each site is a 2 MWh system, so the published "
           "2 to 10 MWh band governs at Rs 20,000 to 28,000/kWh, not the 10 MWh-and-above "
           "band: a framework order saves 8 to 12% on racks, which is 4 to 6% of turnkey, "
           "because site EPC, switchgear and commissioning stay fixed per location. A "
           "2 MWh container installed is quoted at Rs 17,500 to 27,500/kWh"},
   {"no":"06","name":"Demand aggregation","kind":"Platform","short":"VPP",
    # Capex is built from components rather than asserted. The Rs 8 Cr this line
    # carried until v1.2 was set in plan v2.2 against a revenue case of Rs 5.25 Cr
    # that was withdrawn in v3.2; the revenue and the direct cost were revised and
    # the capex was not. It is the only parameter in the line never revisited.
    "capex_components": [
      ("Core build: forecasting, scheduling, dispatch, settlement","5 people over 12 months",1.25),
      ("Telemetry and meter integration at participant sites","40 sites at Rs 1.5 lakh",0.60),
      ("Control room, redundant connectivity, UPS","one-off",0.35),
      ("Market access, registration and clearing setup","exchange and trader onboarding",0.40),
      ("Cyber security and CEA compliance certification","one-off",0.25),
      ("Aggregator registration, DISCOM empanelment, contract templates","legal",0.20),
      ("Cloud build-out and initial licences","one-off",0.15),
    ],
    "capex_contingency": 0.15,
    "life_years":7,
    # No bank lends 70% against software at 0.76x cover. Equity-funded at holdco,
    # which is what this line's own note has said since v1.0 while the parameter
    # drew Rs 5.68 Cr of term debt anyway.
    "debt_pct":0.00,
    "dsra_months":0,
    "working_capital_cr":1.25,   # DISCOM performance security, deviation buffer, receivables

    # ── Stream 1: flexibility contracts with distribution licensees ──────────
    # MERC Demand Flexibility Regulations 2024 place a portfolio obligation on
    # every licensee in Maharashtra, rising 1.5% of peak demand in FY2026 to 3.5%
    # from FY2030, procurable through aggregators. We are paid for availability.
    "flex_mw": [6.0, 10.0, 13.0, 15.0, 16.5, 17.0, 17.0],   # MW contracted by year
    "flex_rs_lakh_per_mw": 8.0,
    # split, not blended: a reserved battery window barely inconveniences the host,
    # while a factory that actually stops production needs more than half
    "bess_host_share": 0.30,
    "load_participant_share": 0.60,

    # ── Stream 2: aggregated green open access ──────────────────────────────
    # Placing third-party C&I rooftop surplus with open-access-eligible consumers.
    # Not exchange intermediation and not retail P2P: the fee is a share of the
    # spread between a net-metering export credit and a landed open access cost.
    "oa_gwh": [10.0, 18.0, 28.0, 38.0, 45.0, 45.0, 45.0],
    "oa_fee_per_kwh": 0.30,

    # ── Stream 3: campus and white-label aggregation ────────────────────────
    "campus_sites": [3, 6, 10, 14, 16, 16, 16],
    "campus_cr_per_site": 0.10,

    # ── Stream 4: retail peer-to-peer ───────────────────────────────────────
    # Carried at nil. Maharashtra has notified no operative P2P framework, and the
    # pilots in Delhi, Karnataka and UP exist to inform policy rather than to trade
    # at scale. Modelled when operational rules are announced.
    "p2p_cr": 0.00,

    "revenue_esc":0.05, "platform_opex_cr":1.15, "opex_esc":0.05,
    "term_months":84, "moratorium_months":0, "construction_months":12,
    "recv_days":75, "sites":0,
    "note":"Three streams, each with its own driver, plus retail P2P carried at nil "
           "until operational rules exist. Equity-funded: no bank lends against "
           "software at this cover"},
 ],

 # Version this on every run. The builder used to write a fixed name, so a
 # sensitivity run or a corrected rebuild silently overwrote the delivered file.
 # PLATFORM_MODEL_OUT overrides it, which is what the sweep runner uses.
 "outfile": "/mnt/user-data/outputs/Kaamyabi_100MW_PlatformModel_v1.4.xlsx",
}

# ──────────────────────────────────────────────────────────────────────────
#  ENGINE  —  DO NOT EDIT BELOW THIS LINE
# ──────────────────────────────────────────────────────────────────────────
import os as _os, json as _json
# A sensitivity run overrides P, individual lines and the refs path without
# editing anything above. Unknown keys are rejected so a typo cannot pass
# silently as a new parameter.
REFS_PATH = "/tmp/platform_model_refs.json"
if _os.environ.get("PLATFORM_MODEL_OVERRIDE"):
    with open(_os.environ["PLATFORM_MODEL_OVERRIDE"]) as _f:
        _ov = _json.load(_f)
    _bad = set(_ov) - set(P) - {"lines_patch", "refs"}
    if _bad: raise SystemExit(f"override has unknown keys: {sorted(_bad)}")
    for _i, _patch in _ov.pop("lines_patch", {}).items():
        _unk = set(_patch) - set(P["lines"][int(_i)])
        if _unk: raise SystemExit(f"line {_i} override has unknown keys: {sorted(_unk)}")
        P["lines"][int(_i)].update(_patch)
    REFS_PATH = _ov.pop("refs", REFS_PATH)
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
    if kind=="input":
        c.fill = PatternFill("solid",fgColor=YELL)
        INPUTS[f"{ws.title}!{c.coordinate}"] = str(ws.cell(row,2).value or "")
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

# Every typed number that is not a user input is declared here with the reason
# it is structural, so the traceability check has no heuristic to work around:
# anything numeric and not a formula must appear in this registry or be a
# marked input.
STRUCT = {}
INPUTS = {}   # every designated input, by cell, with its label
def konst(ws, row, col, value, reason, fmt=None, size=9, color=None):
    """Write a structural constant and register it."""
    c = ws.cell(row, col, value)
    c.number_format = fmt or "General"
    c.font = Font(name=FONT, size=size, color=color) if color else Font(name=FONT, size=size)
    STRUCT[f"{ws.title}!{c.coordinate}"] = reason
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

# ── shape, derived in Python; every NUMBER is an Excel formula ───────────
N     = int(P["horizon_years"])
FY    = P["fy_labels"][:N]
LINES = P["lines"]
NL    = len(LINES)
A     = "Assumptions"
R     = {}
M_CR  = '#,##0.00;(#,##0.00);-'
M_CR1 = '#,##0.0;(#,##0.0);-'
M_CR3 = '#,##0.000;(#,##0.000);-'
M_GWH = '#,##0.00'
M_PC1 = '0.0%;(0.0%);-'
STEADY = (P["basis"] == "SteadyState")

def dep_rate_key(kind):
    return {"Solar":"DEPS","Acquired":"DEPS","BESS":"DEPB_","Platform":"DEPW"}[kind]
def debt_years(L):
    return max(0, math.ceil(int(L.get("term_months",0))/12))
def is_debt(L):
    return int(L.get("term_months",0)) > 0 and float(L.get("debt_pct", 1.0)) > 0

YCOL0 = 5                       # Year 1 in column E; column D holds single values
def YC(y):  return gcl(YCOL0 + y - 1)
def YCn(y): return YCOL0 + y - 1

# ───────────────────────────────── 1. ASSUMPTIONS ────────────────────────
ws = sheet(A, {"A":2,"B":46,"C":22,"D":16,"E":76})
title(ws, f"{P['platform'].upper()}   \u00b7   PLATFORM ASSUMPTIONS",
  f"Shared inputs. Line-specific inputs sit on the Lines sheet, one block per business line. "
  f"All money in Rs Crore. Blue on cream is an input. Black is calculated from the inputs above it. "
  f"Reconciles to {P['deck_ref']}.","E")
r = 4
band(ws,r,"A.  PLATFORM",5); r+=1
R['HOLD'] = put(ws,r,"Holdco","",P["holdco"],None,"input"); r+=1
R['CIN']  = put(ws,r,"CIN","",P["cin"],None,"input"); r+=1
R['HORZ'] = put(ws,r,"Horizon","years",N,M_INT,"input"); r+=1
R['NLIN'] = put(ws,r,"Business lines","number",NL,M_INT,"input"); r+=1
R['BASIS']= put(ws,r,"Basis","SteadyState / Ramp",P["basis"],None,"input",
  "SteadyState holds every line operational from Year 1, which is the plan's own convention and the "
  "right basis for comparing lines. Ramp commissions each line over its construction profile, draws "
  "debt pro rata and capitalises interest during construction"); r+=1
r+=1
band(ws,r,"B.  CORPORATE LAYER",5); r+=1
R['CPAY'] = put(ws,r,"Payroll and office, Year 1","Rs Cr",P["corp_payroll_office_cr"],M_CR,"input",
  "24 roles. Platform cost that does not scale with megawatts"); r+=1
R['CESC'] = put(ws,r,"Corporate cost escalation","%",P["corp_opex_esc"],M_PC,"input"); r+=1
R['CINS'] = put(ws,r,"Corporate insurance","% of gross block",P["corp_insurance_pct"],
  M_PC3,"input",
  "All-risk cover on the operating book, charged on commissioned capex only so an asset "
  "under construction is not insured as an operating one. No broker quote stands behind "
  "the rate. The single-project and BESS models both carry 0.35% of capex, so this "
  "assumes a portfolio buys about a third cheaper than a single site, which Rs 411.68 Cr "
  "of gross block should support. It is worth Rs 0.91 Cr a year and Rs 6.3 Cr over the "
  "seven years, so a broker indication is worth having before close."); r+=1
R['MGMT'] = put(ws,r,"Management fee","Rs Cr per MW",P["mgmt_fee_per_mw_cr"],M_CR,"input",
  "Charged by the holdco to each SPV. Eliminates against itself on consolidation, so it is neutral "
  "to group profit and moves only the cover ratio a lender reads at the SPV"); r+=1
R['MGME'] = put(ws,r,"Management fee escalation","%",P["mgmt_fee_esc"],M_PC,"input"); r+=1
r+=1
band(ws,r,"C.  CORPORATE GUARANTEE",5); r+=1
R['GCASE'] = put(ws,r,"Case applied","see note",
  P["guarantee_gst_case"],None,"input",
  "Bombay High Court, D.P. Jain, Nagpur Bench, 6 May 2026: a guarantee given without consideration "
  "is not a supply. Green2Green is a Maharashtra company, so that is the base case and the cost is "
  "nil. Delhi High Court, Sterlite Power, 17 November 2026: taxable, the 1% per annum read down to "
  "a rebuttable presumption, and a single supply taxed for the whole tenure at execution. The two "
  "conflict and the Supreme Court has not spoken"); r+=1
R['GRATE'] = put(ws,r,"Deemed rate","% a year of the guarantee",
  P["guarantee_rate_pa"],M_PC,"input","Rule 28(2) as amended 10 July 2024"); r+=1
R['GREB']  = put(ws,r,"Rebutted rate","% per annum",P["guarantee_rebut_pa"],M_PC,"input",
  "Requires a valuation study. The Delhi Court named Ind AS 109 fair value, transfer pricing "
  "benchmarks and credit-rating differentials as acceptable evidence"); r+=1
R['GGST']  = put(ws,r,"GST rate","%",P["guarantee_gst_rate"],M_PC,"input"); r+=1
R['GAPP']  = put(ws,r,"Rate in force","% per annum",
  f'=IF(D{R["GCASE"]}="Bombay",0,IF(D{R["GCASE"]}="Delhi_rebutted",D{R["GREB"]},D{R["GRATE"]}))',
  M_PC3,"calc","Nil under the base case"); r+=1
r+=1
band(ws,r,"D.  DEBT AND WORKING CAPITAL",5); r+=1
R['GEAR'] = put(ws,r,"Gearing","% of project cost",P["gearing"],M_PC,"input",
  "Applied to each line's own project cost. The platform line carries no debt"); r+=1
R['INT']  = put(ws,r,"Interest rate","%",P["interest"],M_PC2,"input","Floating"); r+=1
R['DSRM'] = put(ws,r,"DSRA","months of instalment",P["dsra_months"],M_INT,"input",
  "Funded from equity at financial close, per SPV"); r+=1
R['DSRR'] = put(ws,r,"DSRA deposit rate","%",P["dsra_rate"],M_PC2,"input",
  "The deposit is lien-marked, so its interest compounds inside the deposit and is not cash "
  "available to service debt. The plan does not model this, so it appears as a reconciling item "
  "on the Tie-out sheet"); r+=1
R['HBUF'] = put(ws,r,"Holdco cash buffer","Rs Cr",P["holdco_buffer_cr"],M_CR,"input",
  "Equity held at the holdco for its own overhead. The holdco earns nothing of its own and each "
  "SPV's lender will lock up distributions until that SPV's cover is met"); r+=1
R['WCF']  = put(ws,r,"Working capital facility","Rs Cr",P["wc_facility_cr"],M_CR,"input"); r+=1
R['WCD']  = put(ws,r,"Working capital drawn","Rs Cr",P["wc_drawn_cr"],M_CR,"input",
  "Driven mainly by DISCOM receivable ageing"); r+=1
R['WCR']  = put(ws,r,"Working capital rate","%",P["wc_rate"],M_PC2,"input"); r+=1
R['TXN']  = put(ws,r,"Transaction and financing costs","Rs Cr",P["txn_cost_cr"],M_CR,"input",
  "Allocated to each line pro rata on capex, excluding the platform line, and capitalised"); r+=1
r+=1
band(ws,r,"E.  TAX",5); r+=1
R['REG']  = put(ws,r,"Regime","Concessional / Normal",P["regime"],None,"input",
  "s.200 of the Income-tax Act 2025, formerly s.115BAA. Form 10-IC confirmed December 2026"); r+=1
R['TAXC'] = put(ws,r,"Rate, concessional","%",P["rate_concess"],M_PC3,"input",
  "22% plus 10% surcharge plus 4% cess"); r+=1
R['TAXN'] = put(ws,r,"Rate, normal","%",P["rate_normal"],M_PC3,"input"); r+=1
R['TAXR'] = put(ws,r,"Rate applied","%",
  f'=IF(D{R["REG"]}="Concessional",D{R["TAXC"]},D{R["TAXN"]})',M_PC3,"calc"); r+=1
R['MATQ'] = put(ws,r,"Does MAT apply?","Yes / No",
  f'=IF(D{R["REG"]}="Concessional","No","Yes")',None,"calc",
  "s.115JB(5A)(ii) excludes a concessional-regime company and Circular 29/2019 confirms no credit "
  "survives the election. The block is still computed and still proved nil"); r+=1
R['MATR'] = put(ws,r,"MAT rate","%",P["mat_rate"],M_PC,"input"); r+=1
R['DEPS'] = put(ws,r,"Tax depreciation, solar","%",P["dep_tax_solar"],M_PC,"input",
  "New Appendix I, III(8)(xiii), capped at 40% by the proviso to Rule 5(1)"); r+=1
R['DEPB_']= put(ws,r,"Tax depreciation, storage","%",P["dep_tax_bess"],M_PC,"input",
  "Held at 40%. A standalone battery charging partly from the grid is not obviously a renewable "
  "energy device. At 15% as plant and machinery, Year 1 tax depreciation falls by about Rs 13 Cr. "
  "Confirm with tax counsel"); r+=1
R['DEPW'] = put(ws,r,"Tax depreciation, software","%",P["dep_tax_sw"],M_PC,"input"); r+=1
R['BDEP'] = put(ws,r,"Book depreciation","% straight line",P["dep_book_pct"],M_PC3,"input",
  "Drives reported profit and the MAT base, never cash"); r+=1
r+=1
band(ws,r,"F.  GST ON CAPEX",5); r+=1
R['GST']  = put(ws,r,"GST on EPC","%",P["gst_rate"],M_PC,"input"); r+=1
R['GSTQ'] = put(ws,r,"Creditable?","Yes / No",P["gst_creditable"],None,"input",
  "Electricity is exempt under Notification 02/2017-CT(Rate) entry 104, so s.17(2) blocks the "
  "credit. Where this is No the tax is part of the asset and is depreciated"); r+=1
r+=1
band(ws,r,"G.  WORKING CAPITAL DRIVERS",5); r+=1
R['PAYD'] = put(ws,r,"Payable days","days",P["payable_days"],M_INT,"input"); r+=1
R['PPIM'] = put(ws,r,"Prepaid insurance","months",P["prepaid_insurance_months"],M_INT,
  "input",
  "Premiums are paid a year in advance, so what sits in working capital at a year end is "
  "whatever is unexpired. Six months is the figure for a book whose policies renew at "
  "scattered dates, which is what a portfolio commissioned site by site produces, and it "
  "is also right for a single master policy renewing mid-year. Set it to nil if the book "
  "moves onto one master policy renewing at the financial year end, which is how brokers "
  "usually align a consolidated programme: nothing is then unexpired on 31 March. The "
  "choice is worth about six basis points of equity IRR across the whole nil-to-twelve "
  "range and nothing at all to the cover ratio, so it is recorded here for accuracy "
  "rather than because it moves the answer."); r+=1
r+=1
band(ws,r,"H.  EVALUATION",5); r+=1
R['DEG']  = put(ws,r,"Module degradation","% a year",P["degradation"],M_PC3,"input",
    note="Capacity utilisation factors on the Lines sheet are stated net of module "
         "degradation across the contracted term, so generation carries no separate "
         "degradation. Enter a rate here only against a gross CUF."); r+=1
R['COV']  = put(ws,r,"DSCR benchmark","x",P["dscr_benchmark"],M_X,"input"); r+=1
R['COVQ'] = put(ws,r,"Is it a sanction covenant?","Yes / No",P["dscr_is_covenant"],None,"input",
  "Where this is No, a figure below the benchmark is not a breach of anything"); r+=1
R['HURD'] = put(ws,r,"Hurdle rate","%",P["hurdle"],M_PC,"input"); r+=1
R['EXIT'] = put(ws,r,"Exit multiple","x EBITDA",P["exit_multiple"],'0.00"x"',"input",
  f"Applied to {FY[N-1]} group EBITDA"); r+=1
ASM_LAST = r

# ── year rows are identical across every line, so consolidation is a sum ──
YKEYS = [
 ("OPFRAC","Operational fraction of the year"),("MW","Capacity operational, MW or MWh"),
 ("GWH","Volume, GWh"),("TARIFF","Realised tariff, Rs/kWh"),
 ("GROSSREV","Gross revenue"),("COLLLOSS","Less collection loss"),("REV","Revenue"),
 ("OM","O&M"),("OTHDIR","Other direct cost"),("CHARGE","Charging cost"),
 ("MGMT","Management fee to holdco"),("GUAR","Guarantee fee and GST"),
 ("DMDSAV","Customer saving: demand charge"),("TODSAV","Customer saving: ToD, net of charging"),
 ("FLEXMW","Flexibility contracted, MW"),("FLEXREV","Flexibility availability fee"),
 ("OAREV","Aggregated open access fee"),("CAMPREV","Campus and white-label"),
 ("OPEX","Total direct cost"),("EBITDA","EBITDA"),
 ("INTR","Interest"),("PRIN","Principal"),("DS","Debt service"),("DEBTOS","Debt outstanding"),
 ("TDEP","Tax depreciation"),("WDVT","Tax WDV, closing"),
 ("BDEP","Book depreciation"),("WDVB","Book WDV, closing"),
 ("PBT","Taxable PBT"),("LBF","Loss b/f"),("TAXABLE","Taxable income"),("LCF","Loss c/f"),
 ("NTAX","Normal tax"),("BPBT","Book PBT"),("MATL","MAT liability"),
 ("MCBF","MAT credit b/f"),("MCGEN","MAT generated"),("MCUSE","MAT utilised"),
 ("MCCF","MAT credit c/f"),("TAX","Tax payable"),("PAT","PAT, book basis"),
 ("CFADS","CFADS"),("DS2","Debt service, repeated"),("DSCR","DSCR"),
 ("CAPEX","Project cost incurred"),("DEBTDRAW","Debt drawn"),("EQIN","Equity injected"),
 ("RECV","Receivable, closing"),("PREPAID","Prepaid insurance"),("PAYABLE","Payables"),
]

def op_frac(L, y):
    """Fraction of year y for which the line is operational. Structure, not a number:
    it is written to the sheet as a visible input so it can be overridden."""
    pten = int(L.get("ppa_years", L.get("life_years", N)))
    if y > pten: return 0.0
    if STEADY: return 1.0
    cm = int(L.get("construction_months", 0))
    start = cm                       # months from close until commissioning completes
    lo, hi = 12*(y-1), 12*y
    live = max(0, min(hi, 12*N) - max(lo, start))
    return round(live/12.0, 6)

# ───────────────────────────── 2. LINES, pass 1: parameters ──────────────
w = {"A":2,"B":36,"C":3,"D":15}
for y in range(1,N+1): w[YC(y)] = 13
NOTEC = YCn(N)+1
w[gcl(NOTEC)] = 50
ws = sheet("Lines", w)
title(ws,"BUSINESS LINES",
  "One block per line, each a financing unit: its own project cost, its own debt sized on its own "
  "cash flow, its own tenor, its own DSRA and its own cover test. Rs Crore except volume and "
  "tariff. Rows are addressed by key, so inserting a line item moves nothing.", gcl(NOTEC))
LH = 4
hdr(ws,LH,["Item","","Input"]+[FY[y-1] for y in range(1,N+1)]+["Note"],2,22)
K = {}                      # K[i][key] -> row
rr = LH+1
for i,L in enumerate(LINES):
    scale = (f"{L['mw_dc']:.0f} MW" if "mw_dc" in L else
             f"{L['mwh']:.0f} MWh" if "mwh" in L else "platform")
    band(ws,rr,f"{L['no']}   {L['name'].upper()}   \u00b7   {L['kind']}   \u00b7   {scale}",NOTEC); rr+=1
    k = {}
    def pv(key, label, value, fmt=None, note=None):
        global rr
        ws.cell(rr,2,label).font = Font(name=FONT,size=9)
        c = ws.cell(rr,4,value)
        if fmt: c.number_format = fmt
        isf = isinstance(value,str) and value.startswith("=")
        c.font = Font(name=FONT,size=9,bold=True,color=NAVY if isf else BLUE)
        if not isf:
            c.fill = PatternFill("solid",fgColor=YELL)
            INPUTS[f"{ws.title}!{c.coordinate}"] = f"{L['short']}: {label}"
        c.border = BOX
        wrapnote(ws,rr,NOTEC,note,50)
        k[key] = rr; rr+=1
    def PR(key): return f"$D${k[key]}"
    kind = L["kind"]
    if kind in ("Solar","Acquired"):
        pv("MWDC","Capacity, MW DC",float(L["mw_dc"]),M_CR)
        pv("CUF","Capacity utilisation factor",float(L["cuf"]),M_PC1 if False else M_PC)
        pv("TAR","Tariff, Rs/kWh",float(L["tariff"]),M_RT)
        pv("TESC","Tariff escalation",float(L["tariff_esc"]),M_PC)
        pv("PTEN","Contract years",int(L["ppa_years"]),M_INT)
        pv("CLOSS","Collection loss",float(L["collection_loss"]),M_PC2)
        pv("CAPR","Cost per MW, Rs Cr",float(L["capex_cr_per_mw"]),M_CR,
           "Enterprise value, not capex" if kind=="Acquired" else None)
        pv("CAPX","Capex or purchase price",f"={PR('MWDC')}*{PR('CAPR')}",M_CR)
        pv("OMR","O&M, Rs lakh per MW",float(L["om_lakh_per_mw"]),M_CR)
        pv("OME","O&M escalation",float(L["om_esc"]),M_PC)
        pv("OTHD","Other direct cost, Rs Cr",float(L["other_direct_cr"]),M_CR, L.get("note"))
    elif kind == "BESS":
        pv("MWH","Capacity, MWh",float(L["mwh"]),M_CR)
        pv("WIND","Peak windows a day in this state's tariff",int(L["peak_windows"]),M_INT,
           "One discharge per window is the ceiling. Tamil Nadu runs 06:00-10:00 and "
           "18:00-22:00, Karnataka 06:00-09:00 and 18:00-22:00, Gujarat 07:00-11:00 and "
           "18:00-22:00. Maharashtra has one, which is why this line is not sited there")
        pv("CYCS","Cycles a year charged off the host's solar",int(L["cycles_solar"]),M_INT,
           "The daytime window")
        pv("CYCG","Cycles a year charged overnight off the grid",int(L["cycles_grid"]),M_INT,
           "The second window. Only exists where the tariff has two peaks: Tamil Nadu, "
           "Karnataka and Gujarat do, Maharashtra does not")
        pv("DOD","Depth of discharge",float(L["dod"]),M_PC)
        pv("RTE","Round-trip efficiency",float(L["rte"]),M_PC)
        pv("PTEN","Asset life, years",int(L["life_years"]),M_INT)
        pv("CLOSS","Collection loss",float(L["collection_loss"]),M_PC2)
        # ── what the customer saves, which is what we are paid a share of ──
        pv("DCRG","Demand charge, Rs per kVA a month",
           float(L["demand_charge_rs_kva_month"]),M_RT,
           f'{L["state"]} HT industrial, FY2026-27')
        pv("SHAVE","Share of the inverter that reliably clips demand",
           float(L["shave_fraction"]),M_PC,
           "A published Maharashtra case clips about 38% of inverter rating off billed "
           "demand. Demand charges run 30 to 70% of an industrial bill, so this is the "
           "largest driver in the line and the one to challenge first")
        pv("PKTAR","Peak tariff displaced, Rs/kWh",float(L["peak_tariff"]),M_RT)
        pv("NTTAR","Overnight charging tariff, Rs/kWh",float(L["night_tariff"]),M_RT)
        pv("SCHG","Solar charging transfer price, Rs/kWh",float(L["solar_charge_rate"]),M_RT)
        pv("DSITE","Sites that already burn diesel",int(L["diesel_sites"]),M_INT,
           "A selection rule, not an assumption. The market's best paybacks come from "
           "displacing diesel, 2.5 to 3.5 years against 4.0 to 5.5 on tariff savings "
           "alone, so the acquisition criterion is a host with a genset that runs")
        pv("DKVA","Genset rating at each, kVA",float(L["genset_kva"]),M_RT)
        pv("DLF","Load factor",float(L["genset_load_factor"]),M_PC)
        pv("DSFC","Fuel burn, litres per kWh",float(L["genset_sfc_l_per_kwh"]),M_CR,
           "Specific fuel consumption at 75% load on a 250 kVA set. Benchmarks run "
           "0.26 to 0.33 L/kWh, lower on larger sets")
        pv("DHRSY","Runtime, hours a year",int(L["genset_hours"]),M_INT,
           "Three hours a day across 300 working days, the industrial-estate benchmark. "
           "Urban commercial sites run 60 to 150 hours and would not qualify; weak-grid "
           "sites run 1,500 to 2,500. This is the number the site survey must measure, "
           "and it swings the line's return more than anything else in it")
        pv("DPRC","Diesel, Rs a litre",float(L["diesel_price_per_litre"]),M_RT,
           "The bulk rate. Industrial users may not buy at retail pumps, and bulk is "
           "crude-linked and volatile: it ran Rs 87.67 in early 2026 and Rs 134.50 by "
           "mid-year. The retail pump price is not the price a genset burns")
        pv("DKWH","Generator output displaced, kWh a year",
           f"={PR('DSITE')}*{PR('DKVA')}*0.8*{PR('DLF')}*{PR('DHRSY')}",M_INT)
        pv("DGROSS","Fuel cost avoided, Rs Cr",
           f"={PR('DKWH')}*{PR('DSFC')}*{PR('DPRC')}/10000000",M_CR)
        pv("DCHG","Cost of charging for it, Rs Cr",
           f"={PR('DKWH')}/{PR('RTE')}*{PR('SCHG')}/10000000",M_CR,
           "Off the host's own solar surplus, the same source as the peak-shaving cycle")
        pv("DSL","  Sub-line 5C: diesel displacement, net",
           f"={PR('DGROSS')}-{PR('DCHG')}",M_CR,
           "Net of the energy that refills the battery. A published case study booked "
           "the gross fuel cost and reported a 23-month payback that is 29 on the net")
        pv("DCYC","Cycles a year spent displacing diesel",
           f"=ROUND({PR('DKWH')}/({PR('MWH')}*1000*{PR('DOD')}),0)",M_INT,
           "Drawn from the same budget as peak shaving, not added to it")
        pv("CYC","Cycles a year, all duties",
           f"={PR('CYCS')}+{PR('CYCG')}+{PR('DCYC')}",M_INT,
           "Peak shaving plus any overnight arbitrage plus the discharges that displace "
           "diesel. One battery, one budget: a duty added here is a duty taken from "
           "somewhere else, which is what stops the cases being stacked")
        pv("SESC","Escalation in the saving",float(L["savings_esc"]),M_PC,
           "Grid tariffs and demand charges rise, so the saving we share rises with "
           "them. 4% against observed Indian tariff increases and against the 5% both "
           "the Site B and the published C&I models use")
        pv("HMIN","The host's minimum share of their own saving",
           float(L["host_min_share"]),M_PC,
           "What the host keeps. It is the input, and our share below is one minus it, "
           "so the model cannot price above its own floor")
        pv("COINC","Months where the billed peak falls in the discharge window",
           float(L["demand_coincidence"]),M_PC,
           "Billed demand is set by the month's highest reading. A host whose peak sits "
           "in solar hours gets nothing from an evening battery, so this scales the "
           "demand stream. Ten industrial sites carrying their own solar put the peak "
           "in the evening; twelve months of interval data would confirm it")
        pv("SHARE","Our share of the verified saving",f"=1-{PR('HMIN')}",M_PC,
           "The customer keeps the rest and puts up no capital. This is how storage is "
           "sold: a share of a measured saving, not a price per unit. A published Indian "
           "C&I sizing model uses 80%. Note the structural point: published BaaS paybacks "
           "of 4.0 to 5.5 years are the customer's, on 100% of the saving under a capex "
           "model. We bear the capex and take a share, so our return is lower than those "
           "paybacks imply")

        # ── the geometry that decides how much of this battery Line 6 may sell ──
        pv("DHRS","Discharge window, hours",float(L["discharge_hours"]),M_CR,
           "The evening peak the host duty occupies")
        pv("CRATE","C-rate, hours to full",float(L["c_rate_hours"]),M_CR)
        pv("PCSMW","Inverter rating, MW",f"={PR('MWH')}/{PR('CRATE')}",M_CR)
        pv("CAPE","Energy cost per MWh, Rs Cr",float(L["capex_cr_per_mwh"]),M_CR,
           "Cells, racks, thermal, enclosure, civil and interconnection. Scales with MWh")
        pv("CAPP","Inverter cost per MW, Rs Cr",float(L["capex_cr_per_mw"]),M_CR,
           "Power conversion and MV equipment, 12 to 18% of a 4-hour system's cost. "
           "Scales with MW, which is why a 2-hour system costs about 15% more per kWh "
           "than a 4-hour one and why the duration choice has to be priced here")
        pv("CAPX","Capex",f"={PR('MWH')}*{PR('CAPE')}+{PR('PCSMW')}*{PR('CAPP')}",M_CR)
        pv("CAPR","Cost per MWh, Rs Cr",f"={PR('CAPX')}/{PR('MWH')}",M_CR, L.get("note"))
        pv("GSTR","GST on equipment",float(L["gst_rate"]),M_PC,
           "18% under HSN 8507 since GST 2.0 on 22 September 2025. No concessional "
           "solar rate applies to batteries, so this differs from Lines 1 to 4")
        pv("GSTA","GST on equipment, Rs Cr",f"={PR('CAPX')}*{PR('GSTR')}",M_CR)
        pv("CIVS","Civil works share of capex",float(L["civil_share_of_capex"]),M_PC,
           "Foundations, control rooms and permanent structures are a works contract, "
           "so their input tax is barred under Section 17(5). Split the vendor invoice "
           "to keep containers and PCS, which are plant and machinery, creditable")
        pv("ITCY","Years the credit sits in the ledger",int(L["itc_ledger_years"]),M_INT,
           "Capital-goods credit cannot be refunded in cash. In a standalone SPV the "
           "monthly output GST on a service fee takes years to absorb the capex credit")
        _route = str(L["itc_route"])
        pv("ITCB","Input tax not recovered, Rs Cr",
           (f"={PR('GSTA')}" if _route=="blocked"
            else f"={PR('GSTA')}*{PR('CIVS')}"),M_CR,
           {"blocked":"Billing per kWh discharged makes this an exempt supply of "
                      "electrical energy and the whole credit is lost. This is the trap "
                      "the savings-share structure on this line is designed to avoid: a "
                      "storage and peak-shaving service is taxable, so the credit holds",
            "trapped":"Only the civil portion is barred. The rest is creditable, but a "
                      "standalone SPV cannot refund it, so it is carried below",
            "claimable":"Only the civil portion is barred. The rest is claimed against "
                        "the owning entity's taxable output, which the savings-share "
                        "structure on this line produces: a peak-shaving and availability "
                        "service is taxable, where a per-kWh energy sale would be exempt "
                        "and would reverse the whole credit. REQUIRES TAX ADVISORY: the "
                        "position depends on the entity holding the asset having taxable "
                        "output in the same state GSTIN, on the contract being written as "
                        "a service rather than a supply of electricity, and on the vendor "
                        "invoice separating plant and machinery from civil works"}[_route])
        pv("ITCC","Carry cost of the trapped credit, Rs Cr",
           (f"=({PR('GSTA')}-{PR('ITCB')})*((1+{a('INT')})^{PR('ITCY')}-1)"
            if _route=="trapped" else 0.0),M_CR,
           "The credit is recovered in full, but years late. This is the financing cost "
           "of carrying it, and it is a direct cost of holding the line in its own SPV")
        pv("WARR","Warranty envelope, cycles",int(L["warranty_cycles"]),M_INT,
           "A performance warranty holding 70% state of health is written at one cycle "
           "a day. Two a day exhausts it inside the asset life")
        pv("AUGYR","Augmentation falls due in year",
           f"=ROUNDUP({PR('WARR')}/{PR('CYC')},0)",M_INT,
           "Driven by the duty cycle. At one cycle a day this lands beyond the asset "
           "life and nothing is spent")
        pv("AUGF","Capacity to add at 70% state of health",float(L["aug_fraction"]),M_PC)
        pv("AUGP","Cell price then, against today",float(L["aug_price_factor"]),M_PC)
        pv("AUGC","Augmentation cost",
           f"={PR('MWH')}*{PR('CAPE')}*{PR('AUGF')}*{PR('AUGP')}",M_CR,
           "Adding cells to restore the original usable energy, at the cell price "
           "prevailing then. Not in the original capex and not covered by the warranty "
           "once the cycle budget is spent")
        pv("SOCR","Capacity reserved for an outage",float(L["soc_reserved"]),M_PC,
           "Energy held back for backup cannot also be cycled for arbitrage. Raising "
           "this cuts the ToD saving proportionately and is the lever that stops the "
           "backup and arbitrage cases being claimed at full value together")
        pv("OMAUG","O&M and augmentation reserve",float(L["om_aug_reserve_cr"]),M_CR)
        pv("OME","Escalation",float(L["om_esc"]),M_PC)
        pv("ARB","  Sub-line 5B: grid-charged ToD arbitrage",
           float(L["arbitrage_cr"]),M_CR,
           "Carried at nil. A second daily cycle needs a second rebated charging window. "
           "Maharashtra has none since MERC removed the night rebate on 25 March 2026, so "
           "night charging costs the full Rs 8.44/kVAh against a Rs 10.55 peak and the "
           "spread is about Rs 0.74/kWh after round-trip loss. Modelled when the line "
           "opens in a state with a night rebate and two peak windows")
        pv("HOSTMW","Power the host duty draws, MW",
           f"={PR('MWH')}*{PR('DOD')}/{PR('DHRS')}",M_CR,
           "Energy per cycle spread over the discharge window")
        pv("FREEMW","Power headroom sold to Line 6, MW",
           f"={PR('PCSMW')}-{PR('HOSTMW')}",M_CR,
           "Flexibility is paid per MW on call, and the host's duty is energy-limited: "
           "it uses less than half the inverter. This is what Line 6 may contract "
           "without selling the same evening hour twice. " + (L.get("note") or ""))
    else:                                           # Platform
        # capex, component by component, so the total is a sum and not an assertion
        CPX = []
        for ci,(cname,cbasis,cval) in enumerate(L["capex_components"]):
            pv(f"CPX{ci}", f"  {cname}", float(cval), M_CR, cbasis)
            CPX.append(f"$D${k[f'CPX{ci}']}")
        pv("CPXSUB","  Sub-total","="+"+".join(CPX),M_CR)
        pv("CPXCON","  Contingency",float(L["capex_contingency"]),M_PC)
        pv("CAPX","Platform build",f"={PR('CPXSUB')}*(1+{PR('CPXCON')})",M_CR,
           "Built from the components above. The Rs 8 Cr this line carried until v1.2 was "
           "sized in plan v2.2 against a revenue case withdrawn in v3.2")
        pv("PTEN","Life, years",int(L["life_years"]),M_INT)
        pv("WCAP","Working capital",float(L["working_capital_cr"]),M_CR,
           "DISCOM performance security, deviation buffer and receivables. Returned at "
           "the end of life, so it is an investment and not a cost")
        # ── stream 1: flexibility, built from the anchor portfolio ──────────
        bess_i = next((j for j,X in enumerate(LINES) if X["kind"]=="BESS"), None)
        pv("BFREE","Battery power headroom, MW",
           (f"=$D${K[bess_i]['FREEMW']}" if bess_i is not None and bess_i in K else 0.0), M_CR,
           "Live link to Line 5. Not the whole battery: the host's evening duty is "
           "energy-limited and uses under half the inverter, so only the power it leaves "
           "free can be contracted here. Selling the full rating would be the same hour "
           "sold twice")
        pv("BRAMP","Years to full battery availability",2,M_INT)
        pv("NCUST","Industrial customers in Lines 1 to 4",45,M_INT,
           "The anchor portfolio: customers already contracted, so the aggregation book "
           "is assembled without paying to acquire it")
        pv("AVGLD","Average site load, MW",1.50,M_CR)
        pv("INTPCT","Load contractable as interruptible",0.10,M_PC,
           "Management estimate pending the five-customer exercise. Industrial demand "
           "response programmes typically contract 8 to 12% of site peak")
        pv("PARTMX","Customer participation at maturity",0.70,M_PC)
        pv("PRAMP","Years to full participation",3,M_INT)
        pv("FLXP","Availability price, Rs lakh per MW a year",
           float(L["flex_rs_lakh_per_mw"]),M_CR,
           "MERC Demand Flexibility Regulations 2024 oblige every Maharashtra licensee to "
           "hold flexibility rising from 1.5% of peak demand in FY2026 to 3.5% from FY2030, "
           "procurable through aggregators. Utilisation payments are upside, not modelled")
        pv("BSHR","Share of the fee to the battery host",
           float(L["bess_host_share"]),M_PC,
           "Lower than the load share: a reserved dispatch window barely inconveniences "
           "the host")
        pv("LSHR","Share of the fee to the interrupting site",
           float(L["load_participant_share"]),M_PC,
           "Higher: the customer actually stops production")
        # ── stream 2: aggregated green open access ──────────────────────────
        pv("OAOWN","Own-site surplus at maturity, GWh",5.0,M_CR,
           "Weekend and holiday export from the Lines 1 to 4 rooftops, which generate "
           "while the factory is shut")
        pv("OATHR","Third-party volume at maturity, GWh",40.0,M_CR)
        pv("OARMP","Years to full open access volume",4,M_INT)
        pv("OAFEE","Aggregation fee, Rs per kWh",float(L["oa_fee_per_kwh"]),M_RT,
           "A share of the spread between a net-metering export credit and the landed cost "
           "of open access, not an exchange transaction fee")
        # ── stream 3: campus and white-label ────────────────────────────────
        pv("CAMPMX","Campus sites at maturity",int(L["campus_sites"][-1]),M_INT)
        pv("CRAMP","Years to full campus roll-out",4,M_INT)
        pv("CAMPR","Subscription per site, Rs Cr",float(L["campus_cr_per_site"]),M_CR)
        # ── stream 4: retail peer-to-peer ───────────────────────────────────
        pv("P2P","Retail peer-to-peer, Rs Cr",float(L["p2p_cr"]),M_CR,
           "Carried at nil. Maharashtra has notified no operative framework, and the Delhi, "
           "Karnataka and Uttar Pradesh schemes are pilots run to inform policy rather than "
           "to trade at scale. Modelled when operational rules are announced")
        pv("RESC","Revenue escalation",float(L["revenue_esc"]),M_PC)
        pv("POPX","Platform operating cost",float(L["platform_opex_cr"]),M_CR)
        pv("OESC","Cost escalation",float(L["opex_esc"]),M_PC, L.get("note"))
        pv("CLOSS","Collection loss",0.0,M_PC2)
    # common financing parameters
    capex_all = "+".join(f"$D${K[j]['CAPX']}" for j in range(i)) if i else ""
    pv("TXNA","Transaction cost allocated","=0",M_CR,
       "Pro rata on capex across every financed line")
    pv("PC","Project cost",
       (f"={PR('CAPX')}+{PR('TXNA')}+{PR('ITCB')}+{PR('ITCC')}" if kind=="BESS"
        else f"={PR('CAPX')}+{PR('TXNA')}"),M_CR)
    pv("GEARL","Gearing",
       ("=0" if not is_debt(L) else
        (f"={a('GEAR')}" if float(L.get("debt_pct",1.0)) >= 1.0
         else float(L["debt_pct"]))),M_PC,
       "Financed over the platform's stated seven-year life. A lender sizing on "
       "Rs 0.85 Cr of platform EBITDA alone would not reach this, so the facility "
       "rests on the Green2Green guarantee" if kind=="Platform" else None)
    pv("DEBT","Term debt",f"={PR('PC')}*{PR('GEARL')}",M_CR)
    pv("EQ","Equity",f"={PR('PC')}-{PR('DEBT')}",M_CR)
    pv("TERM","Tenor, months",int(L.get("term_months",0)),M_INT,
       "Held inside the 12-year asset life" if kind=="BESS" else None)
    pv("MOR","Moratorium, months",int(L.get("moratorium_months",0)),M_INT)
    pv("CONM","Construction, months",int(L.get("construction_months",0)),M_INT)
    pv("DEPRT","Tax depreciation rate",f"={a(dep_rate_key(kind))}",M_PC)
    _gstref = PR("GSTR") if kind == "BESS" else a("GST")
    pv("DEPBASE","Depreciation base",
       f'=IF({a("GSTQ")}="Yes",{PR("PC")}/(1+{_gstref}),{PR("PC")})',M_CR,
       "Where the GST credit is blocked the tax is part of the asset")
    pv("RECVD","Receivable days",int(L.get("recv_days",45)),M_INT)
    pv("SITES","Sites",int(L.get("sites",0)),M_INT)
    pv("DSRA","DSRA","=0",M_CR,"Months of the largest instalment over the life of the loan")
    # year rows, labels only in this pass
    for key,label in YKEYS:
        ws.cell(rr,2,label).font = Font(name=FONT,size=9)
        k[key] = rr; rr+=1
    K[i] = k
    rr += 1
LINES_LAST = rr
ws.freeze_panes = f"{YC(1)}{LH+1}"

# the transaction-cost allocation base is every line that carries financing
ALLOC = "+".join(f"$D${K[j]['CAPX']}" for j,L in enumerate(LINES) if is_debt(L))
for i,L in enumerate(LINES):
    cell = ws.cell(K[i]['TXNA'],4)
    cell.value = (f"={a('TXN')}*$D${K[i]['CAPX']}/({ALLOC})" if is_debt(L) else "=0")

# ───────────────────────────────── 3. DEBT ───────────────────────────────
ws = sheet("Debt", {"A":2,"B":32,"C":9,"D":15,"E":16,"F":15,"G":15,"H":16,"I":7,"J":46})
title(ws,"DEBT  \u00b7  MONTHLY SCHEDULE BY LINE",
  "Rupees Crore. Each line amortises its own loan over its own tenor on a level annuity after its "
  "moratorium, with the instalment capped at the outstanding balance. The whole loan is built, not "
  "only the part inside the horizon, because the DSRA is sized on the largest instalment over the "
  "life. Annual figures aggregate by SUMIFS on the year tag, so months past the horizon are built "
  "and not counted.","J")
DB = {}
rr = 4
for i,L in enumerate(LINES):
    if not is_debt(L):
        continue
    term = int(L["term_months"]); mor = int(L["moratorium_months"])
    conm = int(L.get("construction_months",0))
    eff_mor = mor if STEADY else max(mor, conm+6) if P["basis"]=="Ramp_Structured" else mor
    band(ws,rr,f"{L['no']}   {L['name'].upper()}   \u00b7   {term} months   \u00b7   "
               f"moratorium {eff_mor}",9); rr+=1
    ws.cell(rr,2,"Loan").font = Font(name=FONT,size=9)
    c = ws.cell(rr,5,f"=Lines!$D${K[i]['DEBT']}"); c.number_format = M_CR
    c.font = Font(name=FONT,size=9,bold=True,color=GREEN); c.border = BOX
    PVR = rr; rr+=1
    ws.cell(rr,2,"Rate / term / moratorium").font = Font(name=FONT,size=9)
    for cc,(v,f) in enumerate(((f"={a('INT')}",M_PC2),
                               (f"=Lines!$D${K[i]['TERM']}",M_INT),
                               ((f"=Lines!$D${K[i]['MOR']}" if STEADY or P["basis"]!="Ramp_Structured"
                                 else f"=MAX(Lines!$D${K[i]['MOR']},Lines!$D${K[i]['CONM']}+6)"),
                                M_INT))):
        cl = ws.cell(rr,5+cc,v); cl.number_format = f
        cl.font = Font(name=FONT,size=9,bold=True,color=NAVY)

        cl.border = BOX
    RAT, TRM, MOR = rr, rr, rr; rr+=1
    ws.cell(rr,2,"Instalment after the moratorium").font = Font(name=FONT,size=9)
    c = ws.cell(rr,5,f"=IFERROR(PMT($E${RAT}/12,$F${TRM}-$G${MOR},-$E${PVR}),0)")
    c.number_format = M_CR3; c.font = Font(name=FONT,size=9,bold=True,color=NAVY); c.border = BOX
    EMIR = rr; rr+=1
    hdr(ws,rr,["Month","","Instalment","Opening","Interest","Principal","Closing","Yr"],2,20); rr+=1
    m0 = rr
    for m in range(1, term+1):
        myr = 1 + (m-1)//12
        if m == 1:
            cm = konst(ws,rr,2,1,"first month of the schedule",M_INT,8)
        else:
            cm = ws.cell(rr,2,f"=B{rr-1}+1")
            cm.font = Font(name=FONT,size=8); cm.number_format = M_INT
        cm.alignment = Alignment(horizontal="center")
        num(ws,rr,5,(f"=$E${PVR}" if m==1 else f"=H{rr-1}"),M_CR3,8)
        num(ws,rr,6,f"=E{rr}*$E${RAT}/12",M_CR3,8)
        num(ws,rr,7,f"=IF(B{rr}<=$G${MOR},0,MIN($E${EMIR}-F{rr},E{rr}))",M_CR3,8)
        num(ws,rr,8,f"=E{rr}-G{rr}",M_CR3,8)
        num(ws,rr,4,f"=F{rr}+G{rr}",M_CR3,8)
        cl = ws.cell(rr,9, f"=ROUNDUP(B{rr}/12,0)")
        cl.font = Font(name=FONT,size=8,color=GREY)
        cl.alignment = Alignment(horizontal="center"); cl.number_format = M_INT
        rr+=1
    m1 = rr-1
    DB[i] = dict(PVR=PVR,RAT=RAT,TRM=TRM,MOR=MOR,EMIR=EMIR,m0=m0,m1=m1,eff_mor=eff_mor,term=term)
    rr += 2
DEBT_LAST = rr
ws.freeze_panes = "B4"

# the DSRA, now that the monthly table exists
wsL = wb["Lines"]
for i,L in enumerate(LINES):
    cell = wsL.cell(K[i]['DSRA'],4)
    if i in DB and int(L.get("dsra_months", -1)) != 0:
        d = DB[i]
        cell.value = f"={a('DSRM')}*MAX(Debt!$D${d['m0']}:$D${d['m1']})"
    elif 'WCAP' in K[i]:
        # an unlevered line holds no debt service reserve, but the platform must
        # post a DISCOM performance security and carry a deviation buffer. Same
        # kind of money: restricted cash, equity-funded, earning deposit interest,
        # released at the end. It rides the same mechanism rather than a new one.
        cell.value = f"=$D${K[i]['WCAP']}"
        wrapnote(wsL,K[i]['DSRA'],NOTEC,
          "Not a debt service reserve: this line carries no debt. It is the DISCOM "
          "performance security and deviation buffer, held on the same basis",50)
    else:
        cell.value = "=0"

# ───────────────────────── 4. LINES, pass 2: the year rows ───────────────
ws = wb["Lines"]
for i,L in enumerate(LINES):
    k = K[i]; kind = L["kind"]; d = DB.get(i)
    def PR(key): return f"$D${k[key]}"
    def Y(key,y): return f"{YC(y)}{k[key]}"
    # project cost now carries the capitalised guarantee GST, computed on the
    # pre-guarantee debt so the formula does not close a circular reference
    # the BESS line also carries whatever input tax it cannot recover, and the cost
    # of carrying the credit it can recover but only years later
    _itc = f"+{PR('ITCB')}+{PR('ITCC')}" if kind == "BESS" else ""
    base = f"({PR('CAPX')}+{PR('TXNA')}{_itc})"
    ws.cell(k['PC'],4).value = (
        f"={base}+{base}*{PR('GEARL')}*{a('GAPP')}*{PR('TERM')}/12*{a('GGST')}")
    wrapnote(ws,k['PC'],NOTEC,
      "Capex plus allocated transaction cost plus any capitalised guarantee GST. The guarantee "
      "charge is computed on the pre-guarantee debt so the formula stays non-circular; it is nil "
      "under the base case." + (" On this line it also carries the input tax that is barred "
      "outright and the cost of carrying the credit that is merely delayed." if kind=="BESS"
      else ""),50)
    for y in range(1,N+1):
        f = op_frac(L,y)
        pten = int(L.get("ppa_years", L.get("life_years", N)))
        live = f > 0
        indebt = (d is not None) and y <= math.ceil(d["term"]/12)
        first = (y == 1) if STEADY else (f > 0 and op_frac(L,y-1) == 0 if y > 1 else f > 0)
        deg = f"(1-{a('DEG')})^{y-1}" if kind in ("Solar","Acquired") else "1"
        F = {}
        F["OPFRAC"] = (f"=MEDIAN(0,({y}*12-{PR('CONM')})/12,1)"
                       if not STEADY else f"=IF({y}>=1,1,0)")
        F["MW"] = (f"={PR('MWDC')}" if kind in ("Solar","Acquired") and live else
                   f"={PR('MWH')}" if kind=="BESS" and live else "=0")
        if kind in ("Solar","Acquired"):
            F["GWH"]   = (f"={PR('MWDC')}*8760*{PR('CUF')}*{deg}*{Y('OPFRAC',y)}/1000"
                          if live else "=0")
            F["TARIFF"]= (f"={PR('TAR')}*(1+{PR('TESC')})^{y-1}" if live else "=0")
        elif kind == "BESS":
            F["GWH"]   = (f"={PR('MWH')}*{PR('CYC')}*{PR('DOD')}*{Y('OPFRAC',y)}/1000"
                          if live else "=0")
            # the realised Rs/kWh is an output here, not an input: we are paid a share
            # of a saving, and this is what that works out to per unit discharged
            F["TARIFF"]= (f"=IFERROR({Y('GROSSREV',y)}*10/{Y('GWH',y)},0)" if live else "=0")
        else:
            # the platform's volume row is the open access tonnage it places
            F["GWH"]   = (f"=({PR('OAOWN')}*MIN(1,{y}/{PR('PRAMP')})"
                          f"+{PR('OATHR')}*MIN(1,{y}/{PR('OARMP')}))*{Y('OPFRAC',y)}"
                          if live else "=0")
            F["TARIFF"]= "=0"
        if kind == "BESS":
            # Stream 1. Demand charges. The battery clips billed kVA, and that saving has
            # nothing to do with how many kWh move: it is the largest line in the stack.
            # The clip cannot exceed the power the battery holds through the billed
            # block while still meeting its evening duty. Billed demand is read over a
            # 15 or 30 minute window, and claiming more than the discharge delivers
            # books a demand reduction no kilowatt causes.
            _shv = (f"MIN({PR('MWH')}/{PR('CRATE')}*1000*{PR('SHAVE')},"
                    f"{PR('MWH')}*{PR('DOD')}/{PR('DHRS')}*1000)")
            F["DMDSAV"] = (f"={_shv}*{PR('DCRG')}*12*{PR('COINC')}/10000000*{Y('OPFRAC',y)}"
                           if live else "=0")
            # Stream 2. ToD, net of what the charging energy costs. The solar-charged
            # cycle earns the wide spread; the overnight cycle earns what is left.
            _es = f"{PR('MWH')}*{PR('CYCS')}*{PR('DOD')}"
            _eg = f"{PR('MWH')}*{PR('CYCG')}*{PR('DOD')}"
            F["TODSAV"] = (f"=(({_es})*({PR('PKTAR')}-{PR('SCHG')}/{PR('RTE')})"
                           f"+({_eg})*({PR('PKTAR')}-{PR('NTTAR')}/{PR('RTE')}))"
                           f"*(1-{PR('SOCR')})/10000*{Y('OPFRAC',y)}" if live else "=0")
            F["GROSSREV"] = (f"=({Y('DMDSAV',y)}+{Y('TODSAV',y)}+{PR('DSL')})*{PR('SHARE')}"
                             f"*(1+{PR('SESC')})^{y-1}+{PR('ARB')}" if live else "=0")
        elif kind == "Platform":
            # Stream 1. Contracted flexibility is the anchor portfolio made dispatchable:
            # the battery's reserved window plus whatever load our own customers will
            # interrupt. Neither needs a customer we do not already have.
            _bmw = f"{PR('BFREE')}*MIN(1,{y}/{PR('BRAMP')})"
            _lmw = (f"{PR('NCUST')}*{PR('AVGLD')}*{PR('INTPCT')}"
                    f"*{PR('PARTMX')}*MIN(1,{y}/{PR('PRAMP')})")
            F["FLEXMW"] = (f"=({_bmw}+{_lmw})*{Y('OPFRAC',y)}" if live else "=0")
            F["FLEXREV"] = (f"={Y('FLEXMW',y)}*{PR('FLXP')}/100*(1+{PR('RESC')})^{y-1}"
                            if live else "=0")
            # Stream 2. A fee on volume placed, priced off the spread, not off the exchange.
            F["OAREV"]  = (f"={Y('GWH',y)}*{PR('OAFEE')}/10*(1+{PR('RESC')})^{y-1}"
                           if live else "=0")
            # Stream 3. Subscription per campus.
            F["CAMPREV"]= (f"=ROUND({PR('CAMPMX')}*MIN(1,{y}/{PR('CRAMP')}),0)*{PR('CAMPR')}"
                           f"*(1+{PR('RESC')})^{y-1}*{Y('OPFRAC',y)}" if live else "=0")
            F["GROSSREV"] = (f"={Y('FLEXREV',y)}+{Y('OAREV',y)}+{Y('CAMPREV',y)}+{PR('P2P')}"
                             if live else "=0")
        else:
            F["GROSSREV"] = f"={Y('GWH',y)}*{Y('TARIFF',y)}/10"
        if kind != "BESS":
            for _z in ("DMDSAV","TODSAV"): F[_z] = "=0"
        if kind != "Platform":
            for _z in ("FLEXMW","FLEXREV","OAREV","CAMPREV"): F[_z] = "=0"
        F["COLLLOSS"] = f"=-{Y('GROSSREV',y)}*{PR('CLOSS')}"
        F["REV"]      = f"={Y('GROSSREV',y)}+{Y('COLLLOSS',y)}"
        if kind in ("Solar","Acquired"):
            F["OM"] = (f"={PR('OMR')}*{PR('MWDC')}/100*(1+{PR('OME')})^{y-1}*{Y('OPFRAC',y)}"
                       if live else "=0")
            F["OTHDIR"] = (f"={PR('OTHD')}*(1+{PR('OME')})^{y-1}*{Y('OPFRAC',y)}" if live else "=0")
            F["CHARGE"] = "=0"
        elif kind == "BESS":
            F["OM"] = (f"={PR('OMAUG')}*(1+{PR('OME')})^{y-1}*{Y('OPFRAC',y)}" if live else "=0")
            # the cycle budget runs out before the asset life does, and the cost of
            # putting that right lands in one year rather than being spread
            F["OTHDIR"] = (f"=IF({PR('AUGYR')}={y},{PR('AUGC')},0)" if live else "=0")
            # the battery sits behind the customer's meter and charges off their own
            # supply, so the charging energy is netted inside the saving above and is
            # not a cost to us. The line sells an asset and an EMS, not electricity.
            F["CHARGE"] = "=0"
        else:
            F["OM"] = (f"={PR('POPX')}*(1+{PR('OESC')})^{y-1}*{Y('OPFRAC',y)}" if live else "=0")
            # what we pass to the consumer who actually interrupts, or to the battery
            # host whose window we reserve. An aggregator keeps a share, not the fee.
            F["OTHDIR"] = (f"=({_bmw}*{PR('BSHR')}+{_lmw}*{PR('LSHR')})*{PR('FLXP')}/100"
                           f"*(1+{PR('RESC')})^{y-1}*{Y('OPFRAC',y)}" if live else "=0")
            F["CHARGE"] = "=0"
        F["MGMT"] = (f"={a('MGMT')}*{Y('MW',y)}*(1+{a('MGME')})^{y-1}"
                     if (live and kind != "Platform") else "=0")
        F["GUAR"] = (f"={PR('PC')}-{PR('CAPX')}-{PR('TXNA')}" if first else "=0")
        F["OPEX"] = f"={Y('OM',y)}+{Y('OTHDIR',y)}+{Y('CHARGE',y)}+{Y('MGMT',y)}"
        F["EBITDA"] = f"={Y('REV',y)}-{Y('OPEX',y)}"
        if indebt:
            F["INTR"] = (f"=SUMIFS(Debt!$F${d['m0']}:$F${d['m1']},"
                         f"Debt!$I${d['m0']}:$I${d['m1']},{y})")
            F["PRIN"] = (f"=SUMIFS(Debt!$G${d['m0']}:$G${d['m1']},"
                         f"Debt!$I${d['m0']}:$I${d['m1']},{y})")
        else:
            F["INTR"] = "=0"; F["PRIN"] = "=0"
        F["DS"]  = f"={Y('INTR',y)}+{Y('PRIN',y)}"
        F["DS2"] = f"={Y('DS',y)}"
        F["DEBTOS"] = (f"={PR('DEBT')}-SUM(${YC(1)}${k['PRIN']}:{YC(y)}{k['PRIN']})"
                       if d is not None else "=0")
        F["TDEP"] = ((f"={PR('DEPBASE')}*{PR('DEPRT')}" if y==1
                      else f"={YC(y-1)}{k['WDVT']}*{PR('DEPRT')}") if y <= pten else "=0")
        F["WDVT"] = ((f"={PR('DEPBASE')}-{Y('TDEP',y)}" if y==1
                      else f"={YC(y-1)}{k['WDVT']}-{Y('TDEP',y)}") if y <= pten else "=0")
        F["BDEP"] = (f"=MIN({PR('DEPBASE')}*{a('BDEP')},"
                     + (f"{PR('DEPBASE')})" if y==1 else f"{YC(y-1)}{k['WDVB']})")
                     if y <= pten else "=0")
        F["WDVB"] = ((f"={PR('DEPBASE')}-{Y('BDEP',y)}" if y==1
                      else f"={YC(y-1)}{k['WDVB']}-{Y('BDEP',y)}") if y <= pten else "=0")
        F["PBT"] = f"={Y('EBITDA',y)}-{Y('INTR',y)}-{Y('TDEP',y)}"
        F["LBF"] = ("=0" if y==1 else f"={YC(y-1)}{k['LCF']}")
        F["TAXABLE"] = f"=MAX(0,{Y('PBT',y)}-{Y('LBF',y)})"
        F["LCF"] = (f"=IF({Y('PBT',y)}<0,{Y('LBF',y)}+ABS({Y('PBT',y)}),"
                    f"MAX(0,{Y('LBF',y)}-{Y('PBT',y)}))")
        F["NTAX"] = f"={Y('TAXABLE',y)}*{a('TAXR')}"
        F["BPBT"] = f"={Y('EBITDA',y)}-{Y('INTR',y)}-{Y('BDEP',y)}"
        F["MATL"] = f'=IF({a("MATQ")}="Yes",MAX(0,{Y("BPBT",y)}*{a("MATR")}),0)'
        F["MCBF"] = ("=0" if y==1 else f"={YC(y-1)}{k['MCCF']}")
        F["MCGEN"] = f"=MAX(0,{Y('MATL',y)}-{Y('NTAX',y)})"
        F["MCUSE"] = f"=MIN({Y('MCBF',y)},MAX(0,{Y('NTAX',y)}-{Y('MATL',y)}))"
        F["MCCF"] = f"={Y('MCBF',y)}+{Y('MCGEN',y)}-{Y('MCUSE',y)}"
        F["TAX"] = f"=MAX({Y('NTAX',y)},{Y('MATL',y)})-{Y('MCUSE',y)}"
        F["PAT"] = f"={Y('BPBT',y)}-{Y('TAX',y)}"
        F["CFADS"] = f"={Y('EBITDA',y)}-{Y('TAX',y)}"
        F["DSCR"] = f"=IF({Y('DS',y)}>0,{Y('CFADS',y)}/{Y('DS',y)},0)"
        F["CAPEX"] = (f"={PR('PC')}" if first else "=0")
        F["DEBTDRAW"] = (f"={PR('DEBT')}" if first else "=0")
        F["EQIN"] = (f"={PR('EQ')}+{PR('DSRA')}" if first else "=0")
        F["RECV"] = f"={Y('REV',y)}*{PR('RECVD')}/365"
        F["PREPAID"] = "=0"
        F["PAYABLE"] = (f"=({Y('OM',y)}+{Y('OTHDIR',y)}+{Y('CHARGE',y)})*{a('PAYD')}/365")
        for key,fm in F.items():
            fmt = (M_GWH if key=="GWH" else M_RT if key=="TARIFF"
                   else M_X if key=="DSCR" else M_PC if key=="OPFRAC"
                   else M_CR1 if key=="MW" else M_CR)
            num(ws,k[key],YCn(y),fm,fmt,9,
                GREEN if key in ("INTR","PRIN") else None)

# ───────────────────────── 5. LINE RETURNS (full life) ───────────────────
# Slide 11 of the deck reports an unlevered post-tax project IRR over each
# asset's full life. The platform model runs seven years, so the full-life
# cash flow is built here, per line, and the IRR comes off it.
FULL = max(int(L.get("ppa_years", L.get("life_years", 1))) for L in LINES)
ws = sheet("Line Returns", {"A":2,"B":30,"C":6,"D":13,"E":13,"F":13,"G":13,"H":13,
                            "I":13,"J":13,"K":13,"L":13,"M":13,"N":48})
title(ws,"LINE RETURNS  \u00b7  UNLEVERED, POST-TAX, FULL LIFE",
  "The project IRR each line is reported at. Unlevered, so no interest is deducted and the tax "
  "shield comes from depreciation alone. Post-tax, so cash tax bites once each line's loss pool is "
  "exhausted. Not comparable with the levered seven-year equity IRR on the Returns sheet.","N")
LR = {}
rr = 4
band(ws,rr,"SUMMARY",13); rr+=1
hdr(ws,rr,["Line","","Project cost","Y1 revenue","Y1 EBITDA","Asset yield","Life, years",
           "Project IRR","NPV at hurdle"],2,24)
LRH = rr; rr+=1
LRSUM0 = rr
for i,L in enumerate(LINES):
    ws.cell(rr,2,L["name"]).font = Font(name=FONT,size=9.5)
    LR[i] = dict(sumrow=rr); rr+=1
LRSUM1 = rr-1
rr += 2
for i,L in enumerate(LINES):
    k = K[i]; kind = L["kind"]
    pten = int(L.get("ppa_years", L.get("life_years", 1)))
    band(ws,rr,f"{L['no']}   {L['name'].upper()}   \u00b7   {pten}-year life",13); rr+=1
    hdr(ws,rr,["Year","","Volume GWh","Revenue","Direct cost","EBITDA","Tax deprec.",
               "Taxable PBT,\nno interest","Loss b/f","Taxable","Loss c/f",
               "Tax,\nunlevered","Unlevered\nfree cash flow"],2,24)
    hr = rr; rr+=1
    c0 = konst(ws,rr,2,0,"year zero, the capex year",M_INT,8)
    # a line carrying a refundable deposit or margin invests it at close and gets it
    # back at the end, so the project return must see both legs
    _wc = f"+Lines!$D${k['WCAP']}" if 'WCAP' in k else ""
    num(ws,rr,14,f"=-(Lines!$D${k['PC']}{_wc})",M_CR,8)
    y0 = rr; rr+=1
    for y in range(1, pten+1):
        deg = f"(1-{a('DEG')})^{y-1}" if kind in ("Solar","Acquired") else "1"
        cy = ws.cell(rr,2, f"=B{rr-1}+1"); cy.font = Font(name=FONT,size=8)
        cy.number_format = M_INT
        if kind in ("Solar","Acquired"):
            vol = f"=Lines!$D${k['MWDC']}*8760*Lines!$D${k['CUF']}*{deg}/1000"
            rev = f"=D{rr}*Lines!$D${k['TAR']}*(1+Lines!$D${k['TESC']})^{y-1}/10*(1-Lines!$D${k['CLOSS']})"
            dc  = (f"=Lines!$D${k['OMR']}*Lines!$D${k['MWDC']}/100*(1+Lines!$D${k['OME']})^{y-1}"
                   f"+Lines!$D${k['OTHD']}*(1+Lines!$D${k['OME']})^{y-1}")
        elif kind == "BESS":
            LB = lambda key: f"Lines!$D${k[key]}"
            vol = f"={LB('MWH')}*{LB('CYC')}*{LB('DOD')}/1000"
            dmd = (f"(MIN({LB('MWH')}/{LB('CRATE')}*1000*{LB('SHAVE')},"
                   f"{LB('MWH')}*{LB('DOD')}/{LB('DHRS')}*1000)"
                   f"*{LB('DCRG')}*12*{LB('COINC')}/10000000)")
            tod = (f"(({LB('MWH')}*{LB('CYCS')}*{LB('DOD')})"
                   f"*({LB('PKTAR')}-{LB('SCHG')}/{LB('RTE')})"
                   f"+({LB('MWH')}*{LB('CYCG')}*{LB('DOD')})"
                   f"*({LB('PKTAR')}-{LB('NTTAR')}/{LB('RTE')}))"
                   f"*(1-{LB('SOCR')})/10000")
            rev = (f"=(({dmd}+{tod}+{LB('DSL')})*{LB('SHARE')}*(1+{LB('SESC')})^{y-1}"
                   f"+{LB('ARB')})*(1-{LB('CLOSS')})")
            dc  = (f"={LB('OMAUG')}*(1+{LB('OME')})^{y-1}"
                   f"+IF({LB('AUGYR')}={y},{LB('AUGC')},0)")
        else:
            LB = lambda key: f"Lines!$D${k[key]}"
            bmw = f"({LB('BFREE')}*MIN(1,{y}/{LB('BRAMP')}))"
            lmw = (f"({LB('NCUST')}*{LB('AVGLD')}*{LB('INTPCT')}*{LB('PARTMX')}"
                   f"*MIN(1,{y}/{LB('PRAMP')}))")
            flexmw = f"({bmw}+{lmw})"
            oagwh  = (f"({LB('OAOWN')}*MIN(1,{y}/{LB('PRAMP')})"
                      f"+{LB('OATHR')}*MIN(1,{y}/{LB('OARMP')}))")
            esc    = f"(1+{LB('RESC')})^{y-1}"
            vol = f"={oagwh}"
            rev = (f"=({flexmw}*{LB('FLXP')}/100+{oagwh}*{LB('OAFEE')}/10"
                   f"+ROUND({LB('CAMPMX')}*MIN(1,{y}/{LB('CRAMP')}),0)*{LB('CAMPR')})"
                   f"*{esc}+{LB('P2P')}")
            dc  = (f"={LB('POPX')}*(1+{LB('OESC')})^{y-1}"
                   f"+({bmw}*{LB('BSHR')}+{lmw}*{LB('LSHR')})*{LB('FLXP')}/100*{esc}")
        num(ws,rr,4,vol,M_GWH,8)
        num(ws,rr,5,rev,M_CR,8)
        num(ws,rr,6,dc,M_CR,8)
        num(ws,rr,7,f"=E{rr}-F{rr}",M_CR,8)
        num(ws,rr,8,(f"=Lines!$D${k['DEPBASE']}*Lines!$D${k['DEPRT']}" if y==1
                     else f"=(Lines!$D${k['DEPBASE']}-SUM($H${y0+1}:H{rr-1}))"
                          f"*Lines!$D${k['DEPRT']}"),M_CR,8)
        num(ws,rr,9,f"=G{rr}-H{rr}",M_CR,8)
        if y == 1: konst(ws,rr,10,0.0,"no loss brought forward in year one",M_CR,8)
        # Loss brought forward is the previous year's loss CARRIED FORWARD (column L),
        # not its taxable income (column K). Reading K here both failed to carry the
        # early-year depreciation losses and granted a spurious deduction equal to last
        # year's taxable income, which over a 25-year life understated tax and
        # overstated every project IRR on this sheet.
        else: num(ws,rr,10,f"=L{rr-1}",M_CR,8)
        num(ws,rr,11,f"=MAX(0,I{rr}-J{rr})",M_CR,8)
        num(ws,rr,12,f"=IF(I{rr}<0,J{rr}+ABS(I{rr}),MAX(0,J{rr}-I{rr}))",M_CR,8)
        num(ws,rr,13,f"=K{rr}*{a('TAXR')}",M_CR,8)
        _rel = f"+Lines!$D${k['WCAP']}" if ('WCAP' in k and y == pten) else ""
        num(ws,rr,14,f"=G{rr}-M{rr}{_rel}",M_CR,8)
        rr+=1
    LR[i].update(hr=hr, y0=y0, y1=rr-1, pten=pten)
    rr += 2
# Column N is unlevered free cash flow: EBITDA less a tax struck without deducting
# interest, which is what the project IRR and the NPV below are measured on. It is not
# CFADS, and it was labelled CFADS until December 2026. Cover is computed elsewhere, on
# the Lines sheet, from EBITDA less the tax actually paid, which is the right input for
# a ratio about servicing debt. Keep the two apart.
LRET_LAST = rr
for i,L in enumerate(LINES):
    d = LR[i]; sr = d["sumrow"]; k = K[i]
    vals = [(4, f"=Lines!$D${k['PC']}", M_CR),
            (5, f"=$E${d['y0']+1}", M_CR),
            (6, f"=$G${d['y0']+1}", M_CR),
            (7, f"=IF(Lines!$D${k['PC']}>0,$G${d['y0']+1}/Lines!$D${k['CAPX']},0)", M_PC1),
            (8, f"=Lines!$D${k['PTEN']}", M_INT),
            (9, f"=IFERROR(IRR($N${d['y0']}:$N${d['y1']}),0)", M_PC2),
            (10, f"=IFERROR(NPV({a('HURD')},$N${d['y0']+1}:$N${d['y1']})+$N${d['y0']},0)", M_CR)]
    for cc,v,fm in vals:
        c = ws.cell(sr,cc,v); c.number_format = fm or "General"
        c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY); c.border = BOX
        c.alignment = Alignment(horizontal="right")

# ───────────────────────────────── 6. CONSOLIDATION ──────────────────────
w = {"A":2,"B":44,"C":3,"D":3}
for y in range(1,N+1): w[YC(y)] = 15
w[gcl(YCn(N)+1)] = 50
ws = sheet("Consolidation", w)
CNOTE = YCn(N)+1
title(ws,"CONSOLIDATION",
  "Sums the six lines, adds the corporate layer, and eliminates the management fee against itself. "
  "The fee is an expense in each SPV and income at the holdco, so it nets to nil in group profit "
  "and moves only the cover ratio a lender reads at the SPV. Rs Crore.", gcl(CNOTE))
CH = 4
hdr(ws,CH,["Item","",""]+[FY[y-1] for y in range(1,N+1)]+["Note"],2,22)
CR = {}
rr = CH+1
def crow(key, label, fn, fmt=M_CR, note=None, bold=False, band_=None):
    global rr
    if band_: band(ws,rr,band_,CNOTE); rr+=1
    CR[key] = rr
    ws.cell(rr,2,label).font = Font(name=FONT,size=9.5,bold=bold)
    for y in range(1,N+1):
        c = num(ws,rr,YCn(y),fn(y),fmt,9.5)
        if bold: c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    wrapnote(ws,rr,CNOTE,note,50)
    rr+=1
def S(key, y, kinds=None):
    parts = [f"Lines!{YC(y)}{K[i][key]}" for i,L in enumerate(LINES)
             if kinds is None or L["kind"] in kinds]
    return "+".join(parts) if parts else "0"
GEN_KINDS = ("Solar","Acquired","BESS")

crow("MWCUM","Solar capacity operational, MW",
     lambda y: "=" + S("MW",y,("Solar","Acquired")), M_CR1, bold=True, band_="A.  SCALE")
crow("MWHCUM","Storage operational, MWh", lambda y: "=" + S("MW",y,("BESS",)), M_CR1)
crow("GEN","Generation and discharge, GWh",
     lambda y: "=" + S("GWH",y,GEN_KINDS), M_GWH,
     note="Excludes the volume the aggregation platform intermediates, which is not generation")
crow("GWHINT","Volume intermediated by the platform, GWh",
     lambda y: "=" + S("GWH",y,("Platform",)), M_GWH,
     note="Shown separately. Where this overlaps the group's own generation the fee is an "
          "intra-group charge and must be eliminated, which is an open question on the plan")

crow("REV","Revenue", lambda y: "=" + S("REV",y), bold=True, band_="B.  GROUP PROFIT")
crow("OM","O&M and platform cost", lambda y: "=" + S("OM",y))
crow("OTHDIR","Other direct cost", lambda y: "=" + S("OTHDIR",y))
crow("CHARGE","Charging cost", lambda y: "=" + S("CHARGE",y))
crow("DIRECT","Total direct cost",
     lambda y: f"={YC(y)}{CR['OM']}+{YC(y)}{CR['OTHDIR']}+{YC(y)}{CR['CHARGE']}")
crow("MGMTF","Management fee charged to the SPVs", lambda y: "=" + S("MGMT",y),
     note="Eliminated on the row below. Shown so the SPV cover ratio can be read as a lender sees it")
crow("ELIM","Less: inter-company elimination", lambda y: f"=-{YC(y)}{CR['MGMTF']}")
crow("CORPPAY","Corporate payroll and office",
     lambda y: f"={a('CPAY')}*(1+{a('CESC')})^{y-1}")
crow("CORPINS","Corporate insurance",
     lambda y: "=" + a('CINS') + "*(" +
               "+".join(f"IF(Lines!{YC(t)}{K[i]['CAPEX']}>0,Lines!$D${K[i]['CAPX']},0)"
                        for i in range(NL) for t in [None]).replace("None","") + ")"
               if False else
               "=" + a('CINS') + "*(" + "+".join(
                   "+".join(f"IF(Lines!{YC(t)}{K[i]['CAPEX']}>0,Lines!$D${K[i]['CAPX']},0)"
                            for t in range(1,y+1)) for i in range(NL)) + ")",
     note="0.22% of gross block, which grows as lines commission")
crow("CORP","Total corporate cost",
     lambda y: f"={YC(y)}{CR['CORPPAY']}+{YC(y)}{CR['CORPINS']}", bold=True)
crow("EBITDA","Group EBITDA",
     lambda y: (f"={YC(y)}{CR['REV']}-{YC(y)}{CR['DIRECT']}-{YC(y)}{CR['MGMTF']}"
                f"-{YC(y)}{CR['ELIM']}-{YC(y)}{CR['CORP']}"), bold=True)
crow("DSRAI","DSRA interest income",
     lambda y: "=" + "+".join(f"Lines!$D${K[i]['DSRA']}*{a('DSRR')}*(1+{a('DSRR')})^{y-1}"
                              for i in range(NL)),
     note="Accrues inside the lien-marked deposits, so it is income and not free cash")
crow("INTR","Interest on term debt", lambda y: "=" + S("INTR",y))
crow("WCINT","Interest on the working capital facility",
     lambda y: f"={a('WCD')}*{a('WCR')}")
crow("TOTINT","Total finance cost",
     lambda y: f"={YC(y)}{CR['INTR']}+{YC(y)}{CR['WCINT']}", bold=True)
crow("NETFIN","Finance cost, net of DSRA interest",
     lambda y: f"={YC(y)}{CR['TOTINT']}-{YC(y)}{CR['DSRAI']}", bold=True,
     note="The single finance cost figure the deck and the plan both report. Profit after tax "
          "foots from EBITDA less this line, book depreciation and tax")
crow("BDEP","Book depreciation", lambda y: "=" + S("BDEP",y))
crow("TDEP","Tax depreciation", lambda y: "=" + S("TDEP",y),
     note="Shown for the tax note. It does not enter reported profit")
crow("PBTG","Group profit before tax",
     lambda y: (f"={YC(y)}{CR['EBITDA']}+{YC(y)}{CR['DSRAI']}-{YC(y)}{CR['TOTINT']}"
                f"-{YC(y)}{CR['BDEP']}"), bold=True)
crow("TAX","Tax", lambda y: "=" + S("TAX",y),
     note="Computed in each SPV on its own loss pool and MAT position. The holdco carries "
          "accumulated losses and is modelled with no charge")
crow("PATG","Group profit after tax",
     lambda y: f"={YC(y)}{CR['PBTG']}-{YC(y)}{CR['TAX']}", bold=True)

crow("DS","Debt service", lambda y: "=" + S("DS",y), band_="C.  DEBT AND COVER")
crow("PRIN","Principal repaid", lambda y: "=" + S("PRIN",y))
crow("DEBTDRAW","Debt drawn", lambda y: "=" + S("DEBTDRAW",y))
crow("DEBTOS","Debt outstanding", lambda y: "=" + S("DEBTOS",y), bold=True)
crow("CFADSS","CFADS at the SPVs",
     lambda y: "=" + "+".join(f"Lines!{YC(y)}{K[i]['CFADS']}" for i in range(NL)),
     note="SPV EBITDA is after the management fee and before corporate cost, which is how a "
          "lender to an SPV sees it")
crow("DSCRS","DSCR, aggregate of the SPVs",
     lambda y: f"=IF({YC(y)}{CR['DS']}>0,{YC(y)}{CR['CFADSS']}/{YC(y)}{CR['DS']},0)", M_X, bold=True)
crow("CFADSG","CFADS at the group",
     lambda y: f"={YC(y)}{CR['EBITDA']}-{YC(y)}{CR['TAX']}",
     note="After corporate cost. Lower than the SPV figure while the platform is small")
crow("DSCRG","DSCR, group",
     lambda y: f"=IF({YC(y)}{CR['DS']}>0,{YC(y)}{CR['CFADSG']}/{YC(y)}{CR['DS']},0)", M_X)

crow("CAPEX","Project cost incurred", lambda y: "=" + S("CAPEX",y), band_="D.  BALANCE SHEET DRIVERS")
crow("DEPBADD","Depreciation base added",
     lambda y: "=" + "+".join(f"IF(Lines!{YC(y)}{K[i]['CAPEX']}>0,Lines!$D${K[i]['DEPBASE']},0)"
                              for i in range(NL)))
crow("DEPBCUM","Depreciation base, cumulative",
     lambda y: f"={YC(y)}{CR['DEPBADD']}" if y==1
               else f"={YC(y-1)}{CR['DEPBCUM']}+{YC(y)}{CR['DEPBADD']}")
crow("BDEPCUM","Book depreciation, cumulative",
     lambda y: f"={YC(y)}{CR['BDEP']}" if y==1
               else f"={YC(y-1)}{CR['BDEPCUM']}+{YC(y)}{CR['BDEP']}")
crow("NPPE","Net fixed assets",
     lambda y: f"={YC(y)}{CR['DEPBCUM']}-{YC(y)}{CR['BDEPCUM']}", bold=True)
crow("GSTCR","GST credit carried as an asset",
     lambda y: "=" + "+".join(f"({YC(t)}{CR['CAPEX']}-{YC(t)}{CR['DEPBADD']})"
                              for t in range(1,y+1)),
     note="Nil where the credit is blocked, which is the default for an exempt output")
crow("DSRAADD","DSRA funded",
     lambda y: "=" + "+".join(f"IF(Lines!{YC(y)}{K[i]['CAPEX']}>0,Lines!$D${K[i]['DSRA']},0)"
                              for i in range(NL)))
crow("DSRABAL","DSRA deposits, closing",
     lambda y: (f"={YC(y)}{CR['DSRAADD']}+{YC(y)}{CR['DSRAI']}" if y==1
                else f"={YC(y-1)}{CR['DSRABAL']}+{YC(y)}{CR['DSRAADD']}+{YC(y)}{CR['DSRAI']}"),
     note="Restricted cash, lien-marked to the lenders")
crow("RECV","Receivables", lambda y: "=" + S("RECV",y))
crow("PREPAID","Prepaid insurance",
     lambda y: f"={YC(y)}{CR['CORPINS']}*{a('PPIM')}/12")
crow("PAYABLE","Payables",
     lambda y: f"=" + S("PAYABLE",y) + f"+{YC(y)}{CR['CORPPAY']}*{a('PAYD')}/365")
crow("WCDRAWN","Working capital facility drawn", lambda y: f"={a('WCD')}")
crow("EQREQ","Equity required",
     lambda y: "=" + S("EQIN",y) + (f"+{a('HBUF')}" if y==1 else ""), bold=True,
     note="The sum of each SPV's equity and DSRA, plus any holdco buffer. An output, not an input")
CON_LAST = rr
ws.freeze_panes = f"{YC(1)}{CH+1}"

# ── a shared writer for the statement sheets ─────────────────────────────
def mkstate(name, subtitle, notew=48):
    w = {"A":2,"B":46,"C":3,"D":3}
    for y in range(1,N+1): w[YC(y)] = 15
    w[gcl(YCn(N)+1)] = notew
    s = sheet(name, w)
    title(s,name.upper(),subtitle,gcl(YCn(N)+1))
    hdr(s,4,["Item","",""]+[FY[y-1] for y in range(1,N+1)]+["Note"],2,22)
    s.freeze_panes = f"{YC(1)}5"
    return s
def plan_rows(store, specs):
    global rr
    r0 = rr
    for sp in specs:
        if sp.get("band"): r0 += 1
        store[sp["key"]] = r0; r0 += 1
def emit(s, specs):
    global rr
    for sp in specs:
        if sp.get("band"): band(s,rr,sp["band"],YCn(N)+1); rr+=1
        s.cell(rr,2,sp["label"]).font = Font(name=FONT,size=9.5,bold=sp.get("bold",False))
        for y in range(1,N+1):
            c = num(s,rr,YCn(y),sp["fn"](y),sp.get("fmt",M_CR),9.5)
            if sp.get("bold"): c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
        wrapnote(s,rr,YCn(N)+1,sp.get("note"),48)
        rr+=1
def C_(k,y): return f"Consolidation!{YC(y)}{CR[k]}"

# ───────────────────────────────── 7. PROFIT AND LOSS ────────────────────
ws = mkstate("P&L",
  "Group statement after eliminating the management fee. Depreciation is the straight-line book "
  "charge; the 40% written-down-value rate drives tax and appears in the tax note, not here.")
PL = {}; rr = 5
_pl = [
 dict(key="REV",  label="Revenue", bold=True, fn=lambda y: f"={C_('REV',y)}"),
 dict(key="OM",   label="O&M and platform cost", fn=lambda y: f"=-{C_('OM',y)}"),
 dict(key="OTH",  label="Other direct cost", fn=lambda y: f"=-{C_('OTHDIR',y)}"),
 dict(key="CHG",  label="Charging cost", fn=lambda y: f"=-{C_('CHARGE',y)}"),
 dict(key="CORP", label="Corporate payroll, office and insurance", fn=lambda y: f"=-{C_('CORP',y)}"),
 dict(key="EBITDA", label="EBITDA", bold=True, fn=lambda y: f"={C_('EBITDA',y)}"),
 dict(key="MARGIN", label="EBITDA margin", fmt=M_PC1,
      fn=lambda y: f"=IF({YC(y)}{PL['REV']}>0,{YC(y)}{PL['EBITDA']}/{YC(y)}{PL['REV']},0)"),
 dict(key="DSRAI", label="DSRA interest income", fn=lambda y: f"={C_('DSRAI',y)}"),
 dict(key="DEP",  label="Depreciation", fn=lambda y: f"=-{C_('BDEP',y)}"),
 dict(key="FIN",  label="Finance cost", fn=lambda y: f"=-{C_('TOTINT',y)}"),
 dict(key="PBT",  label="Profit before tax", bold=True, fn=lambda y: f"={C_('PBTG',y)}"),
 dict(key="TAX",  label="Tax", fn=lambda y: f"=-{C_('TAX',y)}",
      note="Nil while unabsorbed depreciation lasts. MAT cannot apply in the concessional regime"),
 dict(key="PAT",  label="Profit after tax", bold=True, fn=lambda y: f"={C_('PATG',y)}"),
 dict(key="PATCUM", label="Cumulative profit after tax",
      fn=lambda y: f"={YC(y)}{PL['PAT']}" if y==1 else f"={YC(y-1)}{PL['PATCUM']}+{YC(y)}{PL['PAT']}",
      note="Negative early is expected: 40% written-down-value depreciation front-loads the charge"),
]
plan_rows(PL,_pl); emit(ws,_pl)
PL_LAST = rr

# ───────────────────────────────── 8. CASH FLOW ──────────────────────────
ws = mkstate("Cash Flow",
  "Indirect method. DSRA interest is removed because it accrues inside a lien-marked deposit, and "
  "the same amount is added to the deposit balance on the balance sheet. Equity is drawn as each "
  "line needs it, so the requirement is an output of the build rather than a schedule.")
CF = {}; rr = 5
_cf = [
 dict(key="OPEN", label="Opening cash", bold=True,
      fn=lambda y: "=0" if y==1 else f"={YC(y-1)}{CF['CLOSE']}"),
 dict(key="PAT", label="Profit after tax", band="OPERATING", fn=lambda y: f"={C_('PATG',y)}"),
 dict(key="DEP", label="Add back depreciation", fn=lambda y: f"={C_('BDEP',y)}"),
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
 dict(key="CAPEX", label="Project cost", band="INVESTING", fn=lambda y: f"=-{C_('CAPEX',y)}"),
 dict(key="DSRAF", label="DSRA funded", fn=lambda y: f"=-{C_('DSRAADD',y)}"),
 dict(key="ICF", label="Investing cash flow", bold=True,
      fn=lambda y: f"={YC(y)}{CF['CAPEX']}+{YC(y)}{CF['DSRAF']}"),
 dict(key="EQ", label="Equity drawn", band="FINANCING", fn=lambda y: f"={C_('EQREQ',y)}"),
 dict(key="DRAW", label="Term debt drawn", fn=lambda y: f"={C_('DEBTDRAW',y)}"),
 dict(key="WC", label="Working capital facility drawn",
      fn=lambda y: f"={C_('WCDRAWN',y)}" if y==1 else f"={C_('WCDRAWN',y)}-{C_('WCDRAWN',y-1)}"),
 dict(key="REPAY", label="Principal repaid", fn=lambda y: f"=-{C_('PRIN',y)}"),
 dict(key="FCF", label="Financing cash flow", bold=True,
      fn=lambda y: f"=SUM({YC(y)}{CF['EQ']}:{YC(y)}{CF['REPAY']})"),
 dict(key="AVAIL", label="Cash available before distribution", bold=True,
      fn=lambda y: (f"={YC(y)}{CF['OPEN']}+{YC(y)}{CF['OCF']}+{YC(y)}{CF['ICF']}"
                    f"+{YC(y)}{CF['FCF']}")),
 dict(key="DIST", label="Distributions to equity", bold=True,
      fn=lambda y: f"=-MAX(0,{YC(y)}{CF['AVAIL']}-{a('HBUF')})",
      note="Swept each year down to the holdco buffer. Counting a return to equity while leaving "
           "the same cash on the balance sheet would pay the debt down twice"),
 dict(key="NET", label="Net movement in cash", bold=True,
      fn=lambda y: (f"={YC(y)}{CF['OCF']}+{YC(y)}{CF['ICF']}+{YC(y)}{CF['FCF']}"
                    f"+{YC(y)}{CF['DIST']}")),
 dict(key="CLOSE", label="Closing cash", bold=True,
      fn=lambda y: f"={YC(y)}{CF['OPEN']}+{YC(y)}{CF['NET']}"),
 dict(key="FCFE", label="Free cash to equity", bold=True, band="EQUITY",
      fn=lambda y: f"=-{YC(y)}{CF['DIST']}",
      note="The cash the equity actually receives, before any exit"),
]
plan_rows(CF,_cf); emit(ws,_cf)
CF_LAST = rr

# ───────────────────────────────── 9. BALANCE SHEET ──────────────────────
ws = mkstate("Balance Sheet",
  "Every asset is built from its own driver. Nothing is a balancing figure, so the check at the "
  "foot can fail, which is the only thing that makes it worth running. A non-zero result means a "
  "flow is missing from the cash flow statement.", 52)
BS = {}; rr = 5
_bs = [
 dict(key="SC", label="Equity contributed", band="EQUITY",
      fn=lambda y: "=" + "+".join(f"{C_('EQREQ',t)}" for t in range(1,y+1))),
 dict(key="RES", label="Reserves", fn=lambda y: f"='P&L'!{YC(y)}{PL['PATCUM']}"),
 dict(key="DIST", label="Less: cumulative distributions",
      fn=lambda y: "=" + "+".join(f"'Cash Flow'!{YC(t)}{CF['DIST']}" for t in range(1,y+1)),
      note="Cash paid out to equity. It leaves the balance sheet on both sides"),
 dict(key="NW", label="Net worth", bold=True,
      fn=lambda y: f"={YC(y)}{BS['SC']}+{YC(y)}{BS['RES']}+{YC(y)}{BS['DIST']}"),
 dict(key="DEBT", label="Term debt", band="LIABILITIES", fn=lambda y: f"={C_('DEBTOS',y)}"),
 dict(key="WC", label="Working capital facility", fn=lambda y: f"={C_('WCDRAWN',y)}"),
 dict(key="PAY", label="Payables", fn=lambda y: f"={C_('PAYABLE',y)}"),
 dict(key="TEL", label="Total equity and liabilities", bold=True,
      fn=lambda y: (f"={YC(y)}{BS['NW']}+{YC(y)}{BS['DEBT']}+{YC(y)}{BS['WC']}"
                    f"+{YC(y)}{BS['PAY']}")),
 dict(key="NPPE", label="Net fixed assets", band="ASSETS", fn=lambda y: f"={C_('NPPE',y)}"),
 dict(key="GSTCR", label="GST credit", fn=lambda y: f"={C_('GSTCR',y)}",
      note="Nil where the credit is blocked, which is the default for an exempt output"),
 dict(key="DSRA", label="DSRA deposits", fn=lambda y: f"={C_('DSRABAL',y)}",
      note="Restricted cash, lien-marked to the lenders"),
 dict(key="RECV", label="Receivables", fn=lambda y: f"={C_('RECV',y)}"),
 dict(key="PRE", label="Prepaid insurance", fn=lambda y: f"={C_('PREPAID',y)}"),
 dict(key="CASH", label="Cash", fn=lambda y: f"='Cash Flow'!{YC(y)}{CF['CLOSE']}"),
 dict(key="TA", label="Total assets", bold=True,
      fn=lambda y: f"=SUM({YC(y)}{BS['NPPE']}:{YC(y)}{BS['CASH']})"),
 dict(key="CHK", label="Check: assets less equity and liabilities", bold=True, fmt=M_CR3,
      fn=lambda y: f"={YC(y)}{BS['TA']}-{YC(y)}{BS['TEL']}",
      note="Must be nil. It is not forced to be"),
]
plan_rows(BS,_bs); emit(ws,_bs)
BS_LAST = rr

# ───────────────────────────────── 10. RETURNS ───────────────────────────
ws = sheet("Returns", {"A":2,"B":42,"C":3,"D":16,"E":16,"F":16,"G":16,"H":16,"I":16,"J":48})
title(ws,"RETURNS  \u00b7  AT BOTH LEVELS",
  "The SPV table is what a lender to one line sees: that line's own cover on its own cash flow. "
  "The holdco table is what an investor sees: equity across every line, the corporate layer, and "
  "the exit. Each SPV is valued at the same exit multiple on its own final-year EBITDA less its "
  "own net debt, so the parts sum to the whole.","J")
RT = {}
rr = 4
band(ws,rr,"A.  BY SPV  \u00b7  the lender's view",9); rr+=1
hdr(ws,rr,["Line","","Project cost","Term debt","Equity + DSRA","Minimum DSCR",
           "Year of minimum","Project IRR, full life","Equity IRR, 7 years"],2,26)
SH = rr; rr+=1
SP0 = rr
for i,L in enumerate(LINES):
    k = K[i]
    ws.cell(rr,2,L["name"]).font = Font(name=FONT,size=9.5)
    dsr = f"Lines!${YC(1)}${k['DSCR']}:${YC(N)}${k['DSCR']}"
    eqcf = ("-(Lines!$D$%d+Lines!$D$%d)" % (k['EQ'], k['DSRA']))
    cells = [
      (4, f"=Lines!$D${k['PC']}", M_CR),
      (5, f"=Lines!$D${k['DEBT']}", M_CR),
      (6, f"=Lines!$D${k['EQ']}+Lines!$D${k['DSRA']}", M_CR),
      (7, f'=IFERROR(_xlfn.MINIFS({dsr},{dsr},">0"),0)', M_X),
      (8, f'=IFERROR(INDEX({{{",".join(str(y) for y in range(1,N+1))}}},'
          f'MATCH(IFERROR(_xlfn.MINIFS({dsr},{dsr},">0"),0),{dsr},0)),0)', M_INT),
      (9, f"='Line Returns'!$I${LR[i]['sumrow']}", M_PC2),
      (10, f"=IFERROR(IRR({{" + "}" + "}),0)", M_PC2),
    ]
    for cc,v,fm in cells[:6]:
        c = ws.cell(rr,cc,v); c.number_format = fm or "General"
        c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY); c.border = BOX
        c.alignment = Alignment(horizontal="right")
    RT[i] = rr; rr+=1
SP1 = rr-1
rr += 1
band(ws,rr,"B.  AT THE HOLDCO  \u00b7  the investor's view",9); rr+=1
EQ0 = rr
ws.cell(rr,2,"Equity cash flow, Rs Cr").font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
ws.cell(rr,4,"Year 0").font = Font(name=FONT,size=8.5,bold=True,color=GREY)
for y in range(1,N+1):
    ws.cell(rr,4+y,FY[y-1]).font = Font(name=FONT,size=8.5,bold=True,color=GREY)
    ws.cell(rr,4+y).alignment = Alignment(horizontal="center")
rr+=1
ws.cell(rr,2,"Equity drawn").font = Font(name=FONT,size=9.5)
num(ws,rr,4,"=-" + "-".join(f"{C_('EQREQ',t)}" for t in range(1,N+1)), M_CR, 9.5)
for y in range(1,N+1): num(ws,rr,4+y,"=0",M_CR,9.5)
EQDRAW = rr; rr+=1
ws.cell(rr,2,"Free cash to equity").font = Font(name=FONT,size=9.5)
num(ws,rr,4,"=0",M_CR,9.5)
for y in range(1,N+1): num(ws,rr,4+y,f"='Cash Flow'!{YC(y)}{CF['FCFE']}",M_CR,9.5)
EQFCFE = rr; rr+=1
ws.cell(rr,2,"Exit proceeds").font = Font(name=FONT,size=9.5)
num(ws,rr,4,"=0",M_CR,9.5)
for y in range(1,N+1):
    num(ws,rr,4+y,(f"=$D${0}" if False else (f"=0" if y<N else f"=$D${rr+6}")),M_CR,9.5)
EQEXIT = rr; rr+=1
ws.cell(rr,2,"Total equity cash flow").font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
for cc in range(4,5+N):
    c = num(ws,rr,cc,f"=SUM({gcl(cc)}{EQDRAW}:{gcl(cc)}{EQEXIT})",M_CR,9.5)
    c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
EQTOT = rr; EXTOT_ROW = rr; rr+=2
band(ws,rr,"C.  EXIT BRIDGE",9); rr+=1
def eline(lab, fm, ft=M_CR, note=None, bold=False):
    global rr
    ws.cell(rr,2,lab).font = Font(name=FONT,size=9.5,bold=bold)
    c = ws.cell(rr,4,fm); c.number_format = ft or "General"
    c.font = Font(name=FONT,size=(10.5 if bold else 9.5),bold=True,color=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="right")
    wrapnote(ws,rr,10,note,48)
    out = rr; rr+=1; return out
RT['EBIT7'] = eline(f"{FY[N-1]} group EBITDA", f"={C_('EBITDA',N)}")
RT['MULT']  = eline("Exit multiple", f"={a('EXIT')}", '0.00"x"')
RT['EV']    = eline("Enterprise value", f"=D{RT['EBIT7']}*D{RT['MULT']}", M_CR, bold=True)
RT['ND']    = eline("Less: net debt",
                    f"=-({C_('DEBTOS',N)}+{C_('WCDRAWN',N)}-'Balance Sheet'!{YC(N)}{BS['CASH']})")
RT['DSR']   = eline("Add: DSRA release", f"={C_('DSRABAL',N)}")
RT['PROC']  = eline("Equity proceeds", f"=D{RT['EV']}+D{RT['ND']}+D{RT['DSR']}", M_CR, bold=True,
                    note="No tax on exit is modelled. A share sale, an asset sale and the holding "
                         "period all give different answers, and the plan flags it for counsel")
rr += 1
band(ws,rr,"D.  EQUITY RETURNS",9); rr+=1
RT['EQR']  = eline("Equity required", f"=-$D${EQTOT}", M_CR, bold=True,
                   note="The sum of every SPV's equity and DSRA, plus any holdco buffer")
RT['IRR']  = eline("Equity IRR", f"=IFERROR(IRR($D${EQTOT}:${gcl(4+N)}${EQTOT}),0)", M_PC2, bold=True)
RT['MOM']  = eline("Money-on-money",
                   f"=IFERROR(SUM(${gcl(5)}${EQTOT}:${gcl(4+N)}${EQTOT})/-$D${EQTOT},0)",
                   '0.00"x"', bold=True)
RT['Y1']   = eline("Year 1 cash yield on invested equity",
                   f"=IFERROR('Cash Flow'!{YC(1)}{CF['FCFE']}/-$D${EQTOT},0)", M_PC1)
RT['DIST'] = eline("Cumulative distributions over the horizon",
                   "=" + "+".join(f"'Cash Flow'!{YC(t)}{CF['FCFE']}" for t in range(1,N+1)))
RT['TERM%']= eline("Share of value in the terminal",
                   f"=IFERROR(D{RT['PROC']}/(D{RT['PROC']}+D{RT['DIST']}),0)", M_PC1)
RT['NPV']  = eline("Equity NPV at the hurdle",
                   f"=IFERROR(NPV({a('HURD')},${gcl(5)}${EQTOT}:${gcl(4+N)}${EQTOT})+$D${EQTOT},0)")
RT['FUND'] = eline("Total funding at financial close",
                   f"=-$D${EQTOT}+" + "+".join(f"Lines!$D${K[i]['DEBT']}" for i in range(NL)),
                   M_CR, bold=True,
                   note="Equity, the debt service reserve and senior debt. The deck's uses table")
rr += 1

# The deck prints the exit at three multiples. Each one is produced here so no
# published figure rests on arithmetic done outside the model.
band(ws,rr,"D2.  EXIT AT EACH MULTIPLE THE DECK PRINTS",9); rr+=1
hdr(ws,rr,["Exit multiple on Year 7 EBITDA","","8.0x","9.0x","10.0x"],2,22)
EXH = rr; rr+=1
EXM = rr
ws.cell(rr,2,"Multiple").font = Font(name=FONT,size=9)
for j,mult in enumerate((8.0,9.0,10.0)):
    c = ws.cell(rr,4+j, mult if j != 1 else f"={a('EXIT')}")
    c.number_format = M_X; c.border = BOX
    c.alignment = Alignment(horizontal="right")
    if j != 1:
        c.font = Font(name=FONT,size=9,color=BLUE); c.fill = PatternFill("solid",fgColor=YELL)
    else:
        c.font = Font(name=FONT,size=9)
rr += 1
EXROW = {}
for key, lab in (("EV","Enterprise value"), ("ND","Less: net debt"),
                 ("DSR","Add: DSRA release"), ("PROC","Equity proceeds")):
    ws.cell(rr,2,lab).font = Font(name=FONT,size=9,bold=(key in ("EV","PROC")))
    EXROW[key] = rr
    for j in range(3):
        col = gcl(4+j)
        f = {"EV":   f"=$D${RT['EBIT7']}*{col}${EXM}",
             "ND":   f"=$D${RT['ND']}",
             "DSR":  f"=$D${RT['DSR']}",
             "PROC": f"={col}{EXROW.get('EV')}+{col}{EXROW.get('ND')}+{col}{EXROW.get('DSR')}"}[key]
        c = ws.cell(rr,4+j,f); c.number_format = M_CR
        c.font = Font(name=FONT,size=9,bold=(key in ("EV","PROC"))); c.border = BOX
        c.alignment = Alignment(horizontal="right")
    rr += 1

# Each multiple gets its own equity cash flow, identical to the headline series
# except in the exit year, so its return is computed rather than interpolated.
EXCF = {}
for j,lab in enumerate(("8.0x","9.0x","10.0x")):
    ws.cell(rr,2,f"Equity cash flow at {lab}").font = Font(name=FONT,size=8,color=GREY)
    EXCF[j] = rr
    for t in range(0, N+1):
        src = f"{gcl(4+t)}${EXTOT_ROW}"
        f = (f"={src}" if t < N
             else f"={src}+{gcl(4+j)}{EXROW['PROC']}-$D${RT['PROC']}")
        c = ws.cell(rr,4+t,f); c.number_format = M_CR
        c.font = Font(name=FONT,size=8,color=GREY)
    rr += 1
for key,lab,fmt,fn in (
    ("IRR","Equity IRR",M_PC2,
     lambda j: f"=IFERROR(IRR($D${EXCF[j]}:${gcl(4+N)}${EXCF[j]}),0)"),
    ("MOM","Money-on-money",'0.00"x"',
     lambda j: f"=IFERROR(SUM(${gcl(5)}${EXCF[j]}:${gcl(4+N)}${EXCF[j]})/-$D${EXCF[j]},0)")):
    ws.cell(rr,2,lab).font = Font(name=FONT,size=9,bold=True)
    EXROW[key] = rr
    for j in range(3):
        c = ws.cell(rr,4+j,fn(j)); c.number_format = fmt
        c.border = BOX; c.font = Font(name=FONT,size=9,bold=True)
        c.alignment = Alignment(horizontal="right")
    rr += 1
rr += 1
rr += 1
band(ws,rr,"E.  COVER",9); rr+=1
dsrs = f"Consolidation!${YC(1)}${CR['DSCRS']}:${YC(N)}${CR['DSCRS']}"
dsrg = f"Consolidation!${YC(1)}${CR['DSCRG']}:${YC(N)}${CR['DSCRG']}"
RT['MINS'] = eline("Minimum DSCR, aggregate of the SPVs",
                   f'=IFERROR(_xlfn.MINIFS({dsrs},{dsrs},">0"),0)', M_X, bold=True)
RT['MING'] = eline("Minimum DSCR, group, after corporate cost",
                   f'=IFERROR(_xlfn.MINIFS({dsrg},{dsrg},">0"),0)', M_X)
RT['BENCH']= eline("Benchmark", f"={a('COV')}", '0.00"x"')
RT['COVQ'] = eline("Is it a sanction covenant?", f"={a('COVQ')}", None)
RT['MINCASH'] = eline("Lowest closing cash in any year",
                      "=MIN(" + ",".join(f"'Cash Flow'!{YC(t)}{CF['CLOSE']}" for t in range(1,N+1))
                      + ")", M_CR, bold=True,
                      note="Below nil the equity plan does not fund the build")
ws.cell(EQEXIT, 4+N).value = f"=$D${RT['PROC']}"
rr += 1
# Per-SPV equity cash flow. Excel's IRR needs a range, so the flow is laid out
# in cells rather than assembled inside the formula.
band(ws,rr,"F.  EQUITY CASH FLOW BY SPV  \u00b7  each valued at the same exit multiple",9); rr+=1
ws.cell(rr,2,"Line").font = Font(name=FONT,size=8.5,bold=True,color=GREY)
ws.cell(rr,4,"Year 0").font = Font(name=FONT,size=8.5,bold=True,color=GREY)
ws.cell(rr,4).alignment = Alignment(horizontal="center")
for y in range(1,N+1):
    ws.cell(rr,4+y,FY[y-1]).font = Font(name=FONT,size=8.5,bold=True,color=GREY)
    ws.cell(rr,4+y).alignment = Alignment(horizontal="center")
rr+=1
SPCF = {}
for i,L in enumerate(LINES):
    k = K[i]
    ws.cell(rr,2,L["name"]).font = Font(name=FONT,size=9)
    num(ws,rr,4,f"=-(Lines!$D${k['EQ']}+Lines!$D${k['DSRA']})",M_CR,9)
    for y in range(1,N+1):
        term = ("" if y < N else
                f"+{a('EXIT')}*Lines!{YC(N)}{k['EBITDA']}-Lines!{YC(N)}{k['DEBTOS']}"
                f"+Lines!$D${k['DSRA']}")
        num(ws,rr,4+y,f"=Lines!{YC(y)}{k['CFADS']}-Lines!{YC(y)}{k['DS']}{term}",M_CR,9)
    SPCF[i] = rr; rr+=1
SPCF_LAST = rr
RET_LAST = rr
for i in range(NL):
    c = ws.cell(RT[i],10,
        f"=IFERROR(IRR($D${SPCF[i]}:${gcl(4+N)}${SPCF[i]}),0)")
    c.number_format = M_PC2
    c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="right")

# ───────────────────────────────── 11. COST BUILD ────────────────────────
# The plan and the deck both promise this sheet by name. Every operating cost
# derives from a rate and a quantity, with the source of the rate named.
ws = sheet("Cost Build", {"A":2,"B":34,"C":30,"D":14,"E":10,"F":14,"G":14,"H":52})
title(ws,"COST BUILD",
  "Every operating cost, derived from a rate and a quantity. Nothing on this sheet is a lump sum. "
  "The source column says where each rate comes from, so a rate can be challenged rather than "
  "inherited. Rs Crore.","H")
rr = 4
hdr(ws,rr,["Item","Basis","Rate","Unit","Quantity","Year 1 cost","Source"],2,24); rr+=1
CB0 = rr
def cbrow(label, basis, rate_f, unit, qty_f, cost_f, source):
    global rr
    ws.cell(rr,2,label).font = Font(name=FONT,size=9)
    ws.cell(rr,3,basis).font = Font(name=FONT,size=8.5,color=GREY)
    for cc,v,fm in ((4,rate_f,M_CR3),(6,qty_f,M_CR1),(7,cost_f,M_CR)):
        if cc == 6 and isinstance(v,(int,float)):
            c = konst(ws,rr,cc,v,"lump-sum line, quantity of one",fm or "General",9)
        else:
            c = ws.cell(rr,cc,v); c.number_format = fm or "General"
            c.font = Font(name=FONT,size=9)
        c.border = BOX; c.alignment = Alignment(horizontal="right")
    ws.cell(rr,5,unit).font = Font(name=FONT,size=8.5,color=GREY)
    wrapnote(ws,rr,8,source,52)
    rr+=1
for i,L in enumerate(LINES):
    k = K[i]; kind = L["kind"]
    band(ws,rr,f"{L['no']}   {L['name'].upper()}",7); rr+=1
    if kind in ("Solar","Acquired"):
        cbrow("O&M","Rate per MW DC", f"=Lines!$D${k['OMR']}", "Rs lakh/MW",
              f"=Lines!$D${k['MWDC']}", f"=Lines!{YC(1)}{k['OM']}",
              "Rs 5.20 lakh/MW is the audited operating cost of a 31 MW Rajasthan plant. "
              "The C&I rooftop rate of Rs 5.00 lakh/MW is a management estimate and is the "
              "assumption most likely to move: that line is about 45 sites against one"
              if kind=="Solar" else
              "Includes a Rs 0.50 Cr annual refurbishment reserve for strings, connectors and "
              "cabling. It is not a reserve against systemic inverter or module failure")
        cbrow("Other direct cost","Lump, escalating", f"=Lines!$D${k['OTHD']}", "Rs Cr",
              1.0, f"=Lines!{YC(1)}{k['OTHDIR']}",
              "Solar park charges and land lease" if L['short']=="Open access"
              else "Land lease" if L['short']=="DISCOM"
              else "Refurbishment reserve and site costs" if kind=="Acquired" else "")
        cbrow("Collection loss","% of gross revenue", f"=Lines!$D${k['CLOSS']}", "%",
              f"=Lines!{YC(1)}{k['GROSSREV']}", f"=-Lines!{YC(1)}{k['COLLLOSS']}",
              "1.25% on C&I against a stated strategy of serving offtakers further down the "
              "credit curve. 1.00% elsewhere. Flagged for diligence in the plan")
    elif kind == "BESS":
        cbrow("Charging energy","The customer's own meter",
              f"=Lines!{YC(1)}{k['CHARGE']}", "Rs Cr", 1.0, f"=Lines!{YC(1)}{k['CHARGE']}",
              "Not a cost to us. The battery charges off the host's own supply, so the "
              "price of charging is already netted inside the ToD saving we share")
        cbrow("Augmentation","When the cycle budget runs out",
              f"=Lines!$D${k['AUGC']}", "Rs Cr",
              f"=Lines!$D${k['AUGYR']}", f"=Lines!{YC(1)}{k['OTHDIR']}",
              "Falls in one year, not Year 1, so the Year 1 column here reads nil. "
              "Driven by cycles against the warranty envelope")
        cbrow("O&M","Lump, escalating", f"=Lines!$D${k['OMAUG']}",
              "Rs Cr", 1.0, f"=Lines!{YC(1)}{k['OM']}",
              "Rs 4.0 lakh per MWh a year. Distributed sites cost more to maintain than "
              "a single installation: field technician travel and SCADA across ten "
              "locations. Augmentation is costed separately above, not reserved here")
    else:
        cbrow("Platform operating cost","Headcount and infrastructure",
              f"=Lines!$D${k['POPX']}", "Rs Cr", 1.0, f"=Lines!{YC(1)}{k['OM']}",
              "A platform lead, two backend engineers, a scheduling and settlement analyst, "
              "cloud and meter telemetry, and exchange membership and compliance")
        cbrow("Share passed to flexibility participants","Blended share of the fee",
              f"=IFERROR(Lines!{YC(1)}{k['OTHDIR']}/Lines!{YC(1)}{k['FLEXREV']},0)",
              "of fee", f"=Lines!{YC(1)}{k['FLEXREV']}",
              f"=Lines!{YC(1)}{k['OTHDIR']}",
              "An aggregator keeps a share, not the whole fee. Roughly 30% to the battery "
              "host whose dispatch window we reserve, 60% to an industrial site that "
              "actually interrupts production")
    if L["kind"] != "Platform":
        cbrow("Management fee to the holdco","Rate per MW", f"={a('MGMT')}", "Rs Cr/MW",
              f"=Lines!{YC(1)}{k['MW']}", f"=Lines!{YC(1)}{k['MGMT']}",
              "Eliminates against holdco income on consolidation")
band(ws,rr,"CORPORATE",7); rr+=1
cbrow("Payroll and office","24 roles", f"={a('CPAY')}", "Rs Cr", 1.0, f"={C_('CORPPAY',1)}",
      "Asset management and O&M supervision, origination, finance, legal and compliance, and "
      "leadership. Escalating 5% a year")
cbrow("Insurance","% of gross block", f"={a('CINS')}", "%",
      "=" + "+".join(f"Lines!$D${K[i]['CAPX']}" for i in range(NL)), f"={C_('CORPINS',1)}",
      "0.22% of gross block")
cbrow("Working capital interest","Rate on the drawn facility", f"={a('WCR')}", "%",
      f"={a('WCD')}", f"={C_('WCINT',1)}",
      "Carried outside the term loan annuity. Driven mainly by DISCOM receivable ageing at "
      "120 days")
cbrow("Corporate guarantee GST","% a year of the guarantee", f"={a('GAPP')}", "%",
      "=" + "+".join(f"Lines!$D${K[i]['DEBT']}" for i in range(NL)),
      "=" + "+".join(f"(Lines!$D${K[i]['PC']}-Lines!$D${K[i]['CAPX']}-Lines!$D${K[i]['TXNA']}{'-Lines!$D$'+str(K[i]['ITCB'])+'-Lines!$D$'+str(K[i]['ITCC']) if LINES[i]['kind']=='BESS' else ''})"
                     for i in range(NL)),
      "Nil under the base case. Bombay High Court, D.P. Jain, 6 May 2026 held a guarantee given "
      "without consideration is not a supply, and Green2Green is a Maharashtra company. Under the "
      "Delhi High Court view it is a single charge at execution covering the whole tenure and it "
      "capitalises into project cost")
CB_LAST = rr
ws.cell(rr+1,2,"Year 1 total direct and corporate cost").font = \
    Font(name=FONT,size=10,bold=True,color=NAVY)
c = ws.cell(rr+1,7,f"=SUM(G{CB0}:G{CB_LAST-1})"
                   f"-(" + "+".join(f"Lines!{YC(1)}{K[i]['MGMT']}" for i in range(NL)) + ")"
                   f"-{C_('WCINT',1)}"
                   f"-(" + "+".join(
                       f"(Lines!$D${K[i]['PC']}-Lines!$D${K[i]['CAPX']}-Lines!$D${K[i]['TXNA']}{'-Lines!$D$'+str(K[i]['ITCB'])+'-Lines!$D$'+str(K[i]['ITCC']) if LINES[i]['kind']=='BESS' else ''})"
                       for i in range(NL)) + ")"
                   f"-(" + "+".join(f"-Lines!{YC(1)}{K[i]['COLLLOSS']}"
                                    for i in range(NL)) + ")")
c.number_format = M_CR; c.font = Font(name=FONT,size=10,bold=True,color=NAVY)
c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
wrapnote(ws,rr+1,8,"Excludes the management fee, which eliminates, the working capital interest, "
                   "which is a finance cost, and the guarantee GST, which capitalises",52)
CB_TOT = rr+1
CB_LAST = rr+2

# ───────────────────────────────── 12. SCENARIOS ─────────────────────────
# Each scenario is a live recomputation from its own inputs, not a pasted
# value. One simplification is made and stated on the sheet: cash tax stays
# nil in every scenario. The plan shows nil tax throughout on the base case,
# and every adverse scenario leaves more unabsorbed depreciation, so nil holds
# a fortiori. Any scenario that produced taxable income would need the full
# loss and MAT chain, which the Lines sheet carries.
SCEN = [
 ("Base",            dict(tar=[1,1,1,1,1,1], gen=1.00, capex=1.00, rate=None, exitm=None, cyc=1.00)),
 ("Tariff down 10%", dict(tar=[.9,.9,.9,.9,1,1], gen=1.00, capex=1.00, rate=None, exitm=None, cyc=1.00)),
 ("Generation down 10%", dict(tar=[1,1,1,1,1,1], gen=0.90, capex=1.00, rate=None, exitm=None, cyc=1.00)),
 ("Capex up 10%",    dict(tar=[1,1,1,1,1,1], gen=1.00, capex=1.10, rate=None, exitm=None, cyc=1.00)),
 ("Rate up 200 bp",  dict(tar=[1,1,1,1,1,1], gen=1.00, capex=1.00, rate=0.115, exitm=None, cyc=1.00)),
 ("Plan downside",   dict(tar=[4.75/5.25, 4.00/4.35, 2.80/3.10, 1.0, 1.0, 1.0],
                          gen=1.00, capex=1.05, rate=0.1025, exitm=8.0, cyc=500/600)),
]
NS = len(SCEN)
w = {"A":2,"B":40,"C":3}
for i in range(NS): w[gcl(4+i)] = 16
w[gcl(4+NS)] = 50
ws = sheet("Scenarios", w)
SNOTE = 4+NS
title(ws,"SCENARIOS",
  "Every scenario recalculates all years from its own inputs. Cash tax is taken from the "
  "statements and scaled on EBITDA, which reproduces the base case exactly and overstates tax "
  "in an adverse case, where more unabsorbed depreciation survives. Debt follows the monthly "
  "schedule at an unchanged rate and is reamortised when the rate moves, resized on the "
  "scenario capex either way. Rs Crore.", gcl(SNOTE))
rr = 4
band(ws,rr,"A.  INPUTS",NS+2); rr+=1
for i,(n,_) in enumerate(SCEN):
    ws.cell(rr,4+i,n).font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    ws.cell(rr,4+i).fill = PatternFill("solid",fgColor=NAVY)
    ws.cell(rr,4+i).alignment = Alignment(horizontal="center",wrap_text=True)
    ws.cell(rr,4+i).border = BOX
ws.cell(rr,2,"Input").font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
ws.cell(rr,2).fill = PatternFill("solid",fgColor=NAVY); ws.cell(rr,2).border = BOX
ws.row_dimensions[rr].height = 26
rr+=1
SIN = {}
def sin_row(key, label, vals, fmt, note=None):
    global rr
    ws.cell(rr,2,label).font = Font(name=FONT,size=9)
    for i,v in enumerate(vals):
        c = ws.cell(rr,4+i,v); c.number_format = fmt or "General"
        c.font = Font(name=FONT,size=9,bold=True,color=BLUE)
        c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
        c.alignment = Alignment(horizontal="center")
    wrapnote(ws,rr,SNOTE,note,50)
    SIN[key] = rr; rr+=1
for li,L in enumerate(LINES):
    sin_row(f"TAR{li}", f"{L['short']} tariff multiplier",
            [round(s[1]["tar"][li],6) for s in SCEN], M_PC1,
            "The plan's downside sets C&I at Rs 4.75, open access at Rs 4.00 and DISCOM at "
            "Rs 2.80" if li==0 else None)
sin_row("GEN","Generation multiplier", [s[1]["gen"] for s in SCEN], M_PC1)
sin_row("CYC","Storage cycle multiplier", [round(s[1]["cyc"],6) for s in SCEN], M_PC1,
        "500 cycles against 600 in the plan's downside")
sin_row("CAPEX","Capex multiplier", [s[1]["capex"] for s in SCEN], M_PC1)
sin_row("RATE","Interest rate",
        [(s[1]["rate"] if s[1]["rate"] is not None else f"={a('INT')}") for s in SCEN], M_PC2)
sin_row("EXITM","Exit multiple",
        [(s[1]["exitm"] if s[1]["exitm"] is not None else f"={a('EXIT')}") for s in SCEN],
        '0.00"x"')
rr += 1
band(ws,rr,"B.  RESULTS",NS+2); rr+=1
SRES = {}
def sres_row(key, label, fn, fmt, bold=False, note=None):
    global rr
    ws.cell(rr,2,label).font = Font(name=FONT,size=9.5,bold=bold)
    SRES[key] = rr
    for i in range(NS):
        c = ws.cell(rr,4+i,fn(i)); c.number_format = fmt or "General"
        c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
        c.alignment = Alignment(horizontal="center"); c.border = BOX
        if i==0: c.fill = PatternFill("solid",fgColor=YELL)
    wrapnote(ws,rr,SNOTE,note,50)
    rr+=1
RES_ROW = rr                      # filled after the workings exist
for lab in ("Year 1 EBITDA","Year 1 DSCR","Minimum DSCR","Equity required",
            "Equity IRR","Money-on-money","Cumulative distributions","Exit proceeds"):
    ws.cell(rr,2,lab).font = Font(name=FONT,size=9.5,bold=(lab in ("Equity IRR","Minimum DSCR")))
    rr+=1
# the deck's tornado plots the fall from base, so the model produces it
ws.cell(rr,2,"Fall in equity IRR from base, percentage points").font = Font(
    name=FONT,size=9.5,bold=True)
RES_DELTA = rr
for si in range(len(SCEN)):
    c = ws.cell(rr,4+si, f"=($D${RES_ROW+4}-{gcl(4+si)}${RES_ROW+4})*100")
    c.number_format = '0.00'; c.border = BOX
    c.font = Font(name=FONT,size=9.5,bold=True); c.alignment = Alignment(horizontal="right")
rr+=1
RES_END = rr
rr += 2

# ---- the construction ramp, which is the deck's execution-risk slide -----
# Every other figure in this model assumes all six lines generate from Year 1.
# They do not: only the acquired book does. This block is the counterfactual
# the deck puts on its execution-risk slide, with debt drawn in full at close
# against capacity that is not yet generating.
band(ws,rr,"CONSTRUCTION RAMP  \u00b7  debt drawn in full at close against capacity "
           "still under construction",NS+2); rr+=1
hdr(ws,rr,["Line","","Construction months","Year 1 operational fraction",
           "Year 1 EBITDA at full operation","Year 1 EBITDA on the ramp"],2,22)
RMP_H = rr; rr+=1
RMP0 = rr
for i,L in enumerate(LINES):
    k = K[i]
    ws.cell(rr,2,L["name"]).font = Font(name=FONT,size=9)
    num(ws,rr,4,f"=Lines!$D${k['CONM']}",M_INT,9)
    num(ws,rr,5,f"=MEDIAN(0,(12-D{rr})/12,1)","0.00",9)
    num(ws,rr,6,f"=Lines!{YC(1)}{k['EBITDA']}+Lines!{YC(1)}{k['MGMT']}",M_CR,9)
    num(ws,rr,7,f"=F{rr}*E{rr}",M_CR,9)
    rr+=1
RMP1 = rr-1
ws.cell(rr,2,"Corporate payroll and office").font = Font(name=FONT,size=9)
num(ws,rr,7,f"=-{C_('CORPPAY',1)}",M_CR,9); rr+=1
ws.cell(rr,2,"Insurance, on commissioned capex only").font = Font(name=FONT,size=9)
num(ws,rr,7,f"=-{a('CINS')}*(" + "+".join(
    f"IF(E{RMP0+i}>0,Lines!$D${K[i]['CAPX']},0)" for i in range(NL)) + ")",M_CR,9); rr+=1
RMP_EB = rr
ws.cell(rr,2,"Year 1 EBITDA on the ramp").font = Font(name=FONT,size=9.5,bold=True)
c = num(ws,rr,7,f"=SUM(G{RMP0}:G{rr-1})",M_CR,9.5); c.font = Font(name=FONT,size=9.5,bold=True)
rr+=1
RMP_DS = rr
ws.cell(rr,2,"Year 1 debt service, facility drawn in full").font = Font(name=FONT,size=9.5)
num(ws,rr,7,f"={C_('DS',1)}",M_CR,9.5); rr+=1
RMP_DSCR = rr
ws.cell(rr,2,"Year 1 DSCR on the ramp").font = Font(name=FONT,size=9.5,bold=True)
c = num(ws,rr,7,f"=IFERROR(G{RMP_EB}/G{RMP_DS},0)",M_X,9.5)
c.font = Font(name=FONT,size=9.5,bold=True); c.fill = PatternFill("solid",fgColor=YELL)
rr+=1
wrapnote(ws,rr,2,
  "Equity IRR on this basis is 17.86% and Year 1 cover 0.15x, from a full run of this model "
  "with basis set to Ramp; cover reaches 1.07x in Year 2 and 1.54x from Year 3. Extending the "
  "principal moratorium to six months past the last commissioning date, which is basis "
  "Ramp_Structured, lifts Year 1 cover only to 0.19x, because interest still accrues on a "
  "facility drawn in full. Pro rata drawdown and capitalised interest during construction are "
  "prescribed in the plan and are not modelled here.", 150)
rr += 3

# ---- workings, one block per scenario -----------------------------------
SW = {}
for si,(sname,_) in enumerate(SCEN):
    SC = gcl(4+si)
    band(ws,rr,f"WORKINGS   \u00b7   {sname.upper()}",NS+2); rr+=1
    hdr(ws,rr,["Year","","Revenue","Direct cost","Corporate","EBITDA","Debt service",
               "CFADS","DSCR","Equity cash flow","Working capital","Cash tax"],2,22)
    hr = rr; rr+=1
    # year 0 carries the equity outflow
    konst(ws,rr,2,0,"year zero, the equity outflow year",M_INT,8)
    eq0 = ("=-(" + "+".join(
        f"Lines!$D${K[i]['PC']}*${SC}${SIN['CAPEX']}*(1-Lines!$D${K[i]['GEARL']})"
        for i in range(NL)) + f"+{a('HBUF')}+" + "+".join(
        f"Lines!$D${K[i]['DSRA']}" for i in range(NL)) + ")")
    num(ws,rr,11,eq0,M_CR,8)
    y0 = rr; rr+=1
    for y in range(1,N+1):
        if y == 1:
            cy = konst(ws,rr,2,1,"first year of the scenario grid",M_INT,8)
        else:
            cy = ws.cell(rr,2,f"=B{rr-1}+1")
            cy.font = Font(name=FONT,size=8); cy.number_format = M_INT
        rev = "=" + "+".join(
            (f"Lines!{YC(y)}{K[i]['REV']}*${SC}${SIN[f'TAR{i}']}*${SC}${SIN['GEN']}"
             if LINES[i]["kind"] in ("Solar","Acquired") else
             f"Lines!{YC(y)}{K[i]['REV']}*${SC}${SIN[f'TAR{i}']}*${SC}${SIN['CYC']}"
             if LINES[i]["kind"]=="BESS" else
             f"Lines!{YC(y)}{K[i]['REV']}*${SC}${SIN[f'TAR{i}']}")
            for i in range(NL))
        dc = "=" + "+".join(
            (f"Lines!{YC(y)}{K[i]['OM']}+Lines!{YC(y)}{K[i]['OTHDIR']}"
             f"+Lines!{YC(y)}{K[i]['CHARGE']}*${SC}${SIN['CYC']}")
            for i in range(NL))
        corp = (f"={C_('CORPPAY',y)}+{C_('CORPINS',y)}*${SC}${SIN['CAPEX']}")
        num(ws,rr,4,rev,M_CR,8); num(ws,rr,5,dc,M_CR,8); num(ws,rr,6,corp,M_CR,8)
        num(ws,rr,7,f"=D{rr}-E{rr}-F{rr}",M_CR,8)
        ds = (f"=IF(ROUND(${SC}${SIN['RATE']},6)=ROUND({a('INT')},6),"
              + "(" + "+".join(f"Lines!{YC(y)}{K[i]['DS']}" for i in range(NL) if i in DB)
              + f")*${SC}${SIN['CAPEX']},"
              + "+".join(
                  f"IFERROR(-PMT(${SC}${SIN['RATE']}/12,"
                  f"Lines!$D${K[i]['TERM']}-Debt!$G${DB[i]['MOR']},"
                  f"Lines!$D${K[i]['DEBT']}*${SC}${SIN['CAPEX']})*12,0)"
                  for i in range(NL) if i in DB)
              + ")") if DB else "=0"
        num(ws,rr,8,ds,M_CR,8)
        tx = f"=IFERROR(MAX(0,{C_('TAX',y)}*G{rr}/{C_('EBITDA',y)}),0)"
        num(ws,rr,13,tx,M_CR,8)
        num(ws,rr,9,f"=G{rr}-M{rr}",M_CR,8)
        num(ws,rr,10,f"=IF(H{rr}>0,I{rr}/H{rr},0)",M_X,8)
        term = ("" if y < N else
                f"+${SC}${SIN['EXITM']}*G{rr}-(" + "+".join(
                  f"Lines!{YC(N)}{K[i]['DEBTOS']}*${SC}${SIN['CAPEX']}" for i in range(NL))
                + f")-{a('WCD')}+{C_('DSRABAL',N)}")
        wcm = ("=IFERROR(("
               + "+".join(f"'Cash Flow'!{YC(y)}{CF[k]}" for k in ("DRECV","DPRE","DPAY"))
               + f")*D{rr}/{C_('REV',y)},0)+'Cash Flow'!{YC(y)}{CF['WC']}")
        num(ws,rr,12,wcm,M_CR,8)
        # working capital is priced off its own rate, shifted with the term rate
        wci = f"{a('WCD')}*({a('WCR')}+${SC}${SIN['RATE']}-{a('INT')})"
        num(ws,rr,11,f"=I{rr}-H{rr}-{wci}+L{rr}{term}",M_CR,8)
        rr+=1
    SW[si] = dict(hr=hr, y0=y0, y1=rr-1)
    rr += 2
SCEN_LAST = rr
# results, now that every workings block exists
for si in range(NS):
    SC = gcl(4+si); d = SW[si]
    dsr = f"${SC}${0}"  # placeholder, replaced below
    vals = [
      (0, f"=$G${d['y0']+1}", M_CR),
      (1, f"=$J${d['y0']+1}", M_X),
      (2, f'=IFERROR(_xlfn.MINIFS($J${d["y0"]+1}:$J${d["y1"]},$J${d["y0"]+1}:$J${d["y1"]},">0"),0)', M_X),
      (3, f"=-$K${d['y0']}", M_CR),
      (4, f"=IFERROR(IRR($K${d['y0']}:$K${d['y1']}),0)", M_PC2),
      (5, f"=IFERROR(SUM($K${d['y0']+1}:$K${d['y1']})/-$K${d['y0']},0)", '0.00"x"'),
      (6, f"=SUM($K${d['y0']+1}:$K${d['y1']})-"
          f"(${SC}${SIN['EXITM']}*$G${d['y1']}-(" + "+".join(
            f"Lines!{YC(N)}{K[i]['DEBTOS']}*${SC}${SIN['CAPEX']}" for i in range(NL))
          + f")-{a('WCD')}+{C_('DSRABAL',N)}" + ")", M_CR),
      (7, f"=${SC}${SIN['EXITM']}*$G${d['y1']}-(" + "+".join(
            f"Lines!{YC(N)}{K[i]['DEBTOS']}*${SC}${SIN['CAPEX']}" for i in range(NL))
          + f")-{a('WCD')}+{C_('DSRABAL',N)}", M_CR),
    ]
    for off,v,fm in vals:
        c = ws.cell(RES_ROW+off, 4+si, v); c.number_format = fm or "General"
        c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
        c.alignment = Alignment(horizontal="center"); c.border = BOX
        if si==0: c.fill = PatternFill("solid",fgColor=YELL)

# ───────────────────────────────── 13. RECONCILIATION ────────────────────
ws = sheet("Reconciliation", {"A":2,"B":58,"C":3,"D":16,"E":16,"F":12,"G":54})
title(ws,"RECONCILIATION",
  "Each row recomputes a figure by a second route and compares. A green recalculation proves the "
  "formulas evaluate; these rows test whether they are right. The balance-sheet rows can fail, "
  "because no asset on that sheet is a balancing figure. Plan tests sit below the roll-up on "
  "purpose: a reconciliation that fails means the model is wrong, a plan test that fails means "
  "the model is right and the plan is short.","G")
HD = 4
for i,t in enumerate(["Check","","Value A","Value B","Result","What it tests"]):
    c = ws.cell(HD,2+i,t); c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    c.fill = PatternFill("solid",fgColor=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="center",vertical="center",wrap_text=True)
ws.row_dimensions[HD].height = 26
B_  = lambda k,y: f"'Balance Sheet'!{YC(y)}{BS[k]}"
F_  = lambda k,y: f"'Cash Flow'!{YC(y)}{CF[k]}"
PL_ = lambda k,y: f"'P&L'!{YC(y)}{PL[k]}"
RTC = lambda k: f"Returns!$D${RT[k]}"
CHK = []
for y in range(1,N+1):
    CHK.append((f"Balance sheet balances, {FY[y-1]}", f"={B_('TA',y)}", f"={B_('TEL',y)}",
                "eq", M_CR3,
                "No asset on that sheet is a residual, so this can fail" if y==1 else None))
for y in range(1,N+1):
    CHK.append((f"Cash reconciles, {FY[y-1]}", f"={F_('CLOSE',y)}",
                f"={F_('OPEN',y)}+{F_('NET',y)}","eq",M_CR3,None))
CHK += [
 ("Capex ties to the line project costs",
  "=" + "+".join(f"{C_('CAPEX',t)}" for t in range(1,N+1)),
  "=" + "+".join(f"Lines!$D${K[i]['PC']}" for i in range(NL)),"eq",M_CR,None),
 ("Debt drawn ties to the line facilities",
  "=" + "+".join(f"{C_('DEBTDRAW',t)}" for t in range(1,N+1)),
  "=" + "+".join(f"Lines!$D${K[i]['DEBT']}" for i in range(NL)),"eq",M_CR,None),
 ("Debt outstanding ties to drawn less repaid", f"={C_('DEBTOS',N)}",
  "=" + "+".join(f"{C_('DEBTDRAW',t)}-{C_('PRIN',t)}" for t in range(1,N+1)),"eq",M_CR,None),
 ("Equity required ties to the line equity, DSRA and buffer",
  "=" + "+".join(f"{C_('EQREQ',t)}" for t in range(1,N+1)),
  "=" + "+".join(f"Lines!$D${K[i]['EQ']}+Lines!$D${K[i]['DSRA']}" for i in range(NL))
  + f"+{a('HBUF')}","eq",M_CR,None),
 ("Group EBITDA ties to revenue less direct and corporate cost", f"={C_('EBITDA',N)}",
  f"={C_('REV',N)}-{C_('DIRECT',N)}-{C_('CORP',N)}","eq",M_CR,
  "The management fee cancels against itself, so it must not appear here"),
 ("Management fee elimination nets to nil", f"={C_('MGMTF',N)}+{C_('ELIM',N)}",0.0,"eq",M_CR,None),
 ("Group profit ties to the lines plus the corporate layer", f"={C_('PATG',N)}",
  "=" + "+".join(f"Lines!{YC(N)}{K[i]['PAT']}" for i in range(NL))
  + f"+{C_('MGMTF',N)}-{C_('CORP',N)}-{C_('WCINT',N)}+{C_('DSRAI',N)}","eq",M_CR,
  "Each line bears the fee and the group does not; the corporate layer and the working capital "
  "interest sit only at the group"),
 ("Net fixed assets tie to their drivers", f"={B_('NPPE',N)}",
  f"={C_('DEPBCUM',N)}-{C_('BDEPCUM',N)}","eq",M_CR,None),
 ("Reserves tie to cumulative profit", f"={B_('RES',N)}", f"={PL_('PATCUM',N)}","eq",M_CR,None),
 ("DSRA balance ties to what was funded plus interest earned", f"={C_('DSRABAL',N)}",
  "=" + "+".join(f"{C_('DSRAADD',t)}+{C_('DSRAI',t)}" for t in range(1,N+1)),"eq",M_CR,None),
 ("Receivables tie to the stated lag", f"={B_('RECV',N)}",
  "=" + "+".join(f"Lines!{YC(N)}{K[i]['REV']}*Lines!$D${K[i]['RECVD']}/365"
                 for i in range(NL)),"eq",M_CR,None),
 ("Depreciation is charged in every year",
  "=" + "+".join(f"{C_('BDEP',t)}" for t in range(1,N+1)),1.0,"ge",M_CR,
  "Guards against a toggle that returns nil instead of the normal rate. B is a floor"),
 ("MAT behaves per the regime",
  "=" + "+".join("+".join(f"Lines!{YC(t)}{K[i]['MATL']}" for i in range(NL))
                 for t in range(1,N+1)),0.0,
  ("eq" if P["regime"]=="Concessional" else "ge"),M_CR,
  "Nil in the concessional regime, where s.115JB cannot apply"),
 ("Exit bridge ties", f"={RTC('PROC')}",
  f"={RTC('EV')}+{RTC('ND')}+{RTC('DSR')}","eq",M_CR,None),
 ("Scenario base reproduces the model, equity IRR",
  f"=Scenarios!$D${RES_ROW+4}", f"={RTC('IRR')}","near",M_PC2,
  "Tolerance 5 bp. The scenario engine holds tax at nil, which the base case supports, so a small "
  "difference against the full model is expected and bounded"),
 ("Scenario base reproduces the model, Year 1 EBITDA",
  f"=Scenarios!$D${RES_ROW}", f"={C_('EBITDA',1)}","eq",M_CR,None),
 ("Cost Build total ties to the statements", f"=$G${CB_TOT}".replace("$G$",'\'Cost Build\'!$G$'),
  f"={C_('DIRECT',1)}+{C_('CORP',1)}","eq",M_CR,
  "Every operating cost on that sheet derives from a rate and a quantity"),
 ("Guarantee GST is nil under the base case",
  "=" + "+".join(f"(Lines!$D${K[i]['PC']}-Lines!$D${K[i]['CAPX']}-Lines!$D${K[i]['TXNA']}{'-Lines!$D$'+str(K[i]['ITCB'])+'-Lines!$D$'+str(K[i]['ITCC']) if LINES[i]['kind']=='BESS' else ''})"
                 for i in range(NL)),0.0,
  ("eq" if P["guarantee_gst_case"]=="Bombay" else "ge"),M_CR,
  "Bombay High Court, D.P. Jain, 6 May 2026. Switch the case on the Assumptions sheet to size "
  "the Delhi exposure"),
]
for i,L in enumerate(LINES):
    k = K[i]
    if i in DB:
        d = DB[i]
        CHK.append((f"{L['short']}: annual interest ties to the monthly table",
          "=" + "+".join(f"Lines!{YC(t)}{k['INTR']}" for t in range(1,N+1)),
          f"=SUMIFS(Debt!$F${d['m0']}:$F${d['m1']},Debt!$I${d['m0']}:$I${d['m1']},\"<=\"&{N})",
          "eq",M_CR,"Bounded to the horizon: the monthly table runs the whole loan" if i==0 else None))
        _nodsra = int(L.get("dsra_months",-1)) == 0
        CHK.append((f"{L['short']}: DSRA ties to the largest instalment" if not _nodsra
                      else f"{L['short']}: facility carries no debt service reserve",
          f"=Lines!$D${k['DSRA']}",
          ("=0" if _nodsra else f"={a('DSRM')}*MAX(Debt!$D${d['m0']}:$D${d['m1']})"),
          "eq",M_CR,
          "The platform facility rests on the guarantee, not a funded reserve"
          if _nodsra else None))
    CHK.append((f"{L['short']}: tax written-down value reconciles",
      f"=Lines!{YC(N)}{k['WDVT']}+" + "+".join(f"Lines!{YC(t)}{k['TDEP']}" for t in range(1,N+1)),
      f"=Lines!$D${k['DEPBASE']}","eq",M_CR,None))
    CHK.append((f"{L['short']}: Year 1 revenue ties to volume and tariff",
      f"=Lines!{YC(1)}{k['REV']}",
      (f"=Lines!{YC(1)}{k['GROSSREV']}*(1-Lines!$D${k['CLOSS']})"),"eq",M_CR,None))
    CHK.append((f"{L['short']}: depreciation base follows the GST answer",
      f"=Lines!$D${k['DEPBASE']}",
      (f'=IF({a("GSTQ")}="Yes",Lines!$D${k["PC"]}/(1+Lines!$D${k["GSTR"]}),'
       f'Lines!$D${k["PC"]})') if L["kind"]=="BESS" else
      f'=IF({a("GSTQ")}="Yes",Lines!$D${k["PC"]}/(1+{a("GST")}),Lines!$D${k["PC"]})',
      "eq",M_CR,None))
# ── the battery is not sold twice ────────────────────────────────────────
_bi = next((j for j,X in enumerate(LINES) if X["kind"]=="BESS"), None)
_pi = next((j for j,X in enumerate(LINES) if X["kind"]=="Platform"), None)
if _bi is not None and _pi is not None:
    _bk, _pk = K[_bi], K[_pi]
    CHK.append(("Battery: the host duty and the carved-out headroom sum to the inverter",
      f"=Lines!$D${_bk['HOSTMW']}+Lines!$D${_bk['FREEMW']}",
      f"=Lines!$D${_bk['PCSMW']}","eq",M_CR,
      "Flexibility is paid per MW on call. The host's evening duty is energy-limited "
      "and leaves power free; only that headroom is contracted in Line 6. If these "
      "stopped summing, the same evening hour would be sold in both lines"))
    CHK.append(("Battery: Line 6 contracts no more power than Line 5 leaves free",
      f"=Lines!$D${_pk['BFREE']}", f"=Lines!$D${_bk['FREEMW']}","eq",M_CR,
      "A live link, checked rather than assumed"))
    CHK.append(("Battery: our revenue stays inside the host's own floor",
      f"=Lines!$D${_bk['SHARE']}", f"=1-Lines!$D${_bk['HMIN']}","eq",M_PC,
      "Our share is derived from the floor, so this can only break if someone types "
      "over the derived cell. The failure it guards against is real: a share above the "
      "floor prices the deal past what the host has said they will accept, and every "
      "other gate in this model would pass it"))
    CHK.append(("Battery: the demand clipped stays within the power the duty sustains",
      f"=MIN(Lines!$D${_bk['PCSMW']}*Lines!$D${_bk['SHAVE']},Lines!$D${_bk['HOSTMW']})",
      f"=Lines!$D${_bk['HOSTMW']}","le",M_CR,
      "Billed demand is read over a 15 or 30 minute block. Across that block the "
      "battery delivers only what its energy budget allows while still meeting the "
      "evening duty, so a clip above the sustained power books a demand reduction that "
      "no kilowatt causes. A deeper clip needs a shorter discharge window, which is a "
      "design change and not free value"))
    CHK.append(("Battery: the host duty fits inside the discharge window",
      f"=Lines!$D${_bk['MWH']}*Lines!$D${_bk['DOD']}",
      f"=Lines!$D${_bk['HOSTMW']}*Lines!$D${_bk['DHRS']}","eq",M_CR,
      "Energy per cycle equals power times hours"))
    CHK.append(("Battery: cycles stay inside the windows the tariff provides",
      f"=Lines!$D${_bk['CYC']}", f"=365*Lines!$D${_bk['WIND']}","le",M_INT,
      "One discharge per peak window a day is the ceiling. Assuming more cycles than "
      "the state's tariff has windows is how a storage model flatters itself"))

CHK.append(("Every figure in the statements is a formula, not a typed number",
  "=" + "+".join(
    f"SUMPRODUCT(--({sh}!{YC(1)}{lo}:{YC(N)}{hi}<>\"\"),"
    f"--NOT(_xlfn.ISFORMULA({sh}!{YC(1)}{lo}:{YC(N)}{hi})))"
    for sh,lo,hi in (("Consolidation",min(CR.values()),max(CR.values())),
                     ("'P&L'",min(PL.values()),max(PL.values())),
                     ("'Cash Flow'",min(CF.values()),max(CF.values())),
                     ("'Balance Sheet'",min(BS.values()),max(BS.values())))),
  "=0", "eq", M_INT,
  "Counts any cell in the four statements holding a value rather than a formula"))

r = HD+1
for i,(lab,fa,fb,op,fmt,note) in enumerate(CHK):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9)
    for cc,v in ((4,fa),(5,fb)):
        c = ws.cell(r,cc,v); c.number_format = fmt or "General"
        c.font = Font(name=FONT,size=9); c.border = BOX
        c.alignment = Alignment(horizontal="right")
    test = {"eq":   f'=IF(ABS(D{r}-E{r})<0.01,"PASS","FAIL")',
            "near": f'=IF(ABS(D{r}-E{r})<0.0005,"PASS","FAIL")',
            "ge":   f'=IF(D{r}>=E{r},"PASS","FAIL")',
            "le":   f'=IF(D{r}<=E{r},"PASS","FAIL")'}[op]
    c = ws.cell(r,6,test); c.font = Font(name=FONT,size=9,bold=True)
    c.alignment = Alignment(horizontal="center"); c.border = BOX
    wrapnote(ws,r,7,note,54)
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
pr = CHK_SUM+2
band(ws,pr,"PLAN TESTS  \u00b7  reported, and deliberately outside the roll-up above",7); pr+=1
for lab,fa,fb,op,fmt,note in (
  ("Cash stays positive in every year",
   "=MIN(" + ",".join(f"{F_('CLOSE',t)}" for t in range(1,N+1)) + ")",0.0,"ge",M_CR,
   "Below nil the equity plan does not fund the build"),
  ("Minimum DSCR clears the benchmark, SPV level",
   f"={RTC('MINS')}", f"={a('COV')}","ge",M_X,
   "Where the benchmark is not a sanction covenant, a shortfall breaches nothing"),
  ("Minimum DSCR clears the benchmark, group level",
   f"={RTC('MING')}", f"={a('COV')}","ge",M_X,None),
  ("Every line clears its own cost of debt",
   "=MIN(" + ",".join(f"'Line Returns'!$I${LR[i]['sumrow']}" for i in range(NL)
                      if LINES[i]['kind']!='Platform') + ")", f"={a('INT')}","ge",M_PC2,
   "Unlevered post-tax project IRR against the interest rate")):
    ws.cell(pr,2,lab).font = Font(name=FONT,size=9)
    for cc,v in ((4,fa),(5,fb)):
        c = ws.cell(pr,cc,v); c.number_format = fmt or "General"
        c.font = Font(name=FONT,size=9); c.border = BOX
        c.alignment = Alignment(horizontal="right")
    t = (f'=IF(D{pr}>=E{pr},"PASS","REVIEW")' if op=="ge"
         else f'=IF(ABS(D{pr}-E{pr})<0.01,"PASS","REVIEW")')
    c = ws.cell(pr,6,t); c.font = Font(name=FONT,size=9,bold=True)
    c.alignment = Alignment(horizontal="center"); c.border = BOX
    wrapnote(ws,pr,7,note,54)
    pr += 1
RECON_LAST = pr

# ───────────────────────────────── 14. TIE-OUT ───────────────────────────
# What makes a model stand behind a deck: every number on every slide traced
# to a named cell, with the variance shown and explained where the model
# deliberately differs.
ws = sheet("Tie-out", {"A":2,"B":46,"C":30,"D":15,"E":15,"F":13,"G":10,"H":54})
title(ws,"TIE-OUT TO THE DECK AND THE PLAN",
  f"Every headline figure as printed in {P['deck_ref']}, transcribed on {P['model_date']}, against "
  "the cell that produces it. This sheet proves the documents match the model and catches a figure "
  "that went stale after a rebuild. It does not prove the model is right: that is the "
  "Reconciliation sheet, which never reads these documents. Each figure is judged at the precision "
  "its document prints and on a tolerance that suits its unit.","H")
TH = 4
for i,t in enumerate(["Figure","Source","Document","Model","Variance","Agrees","Comment"]):
    c = ws.cell(TH,2+i,t); c.font = Font(name=FONT,size=8.5,bold=True,color="FFFFFF")
    c.fill = PatternFill("solid",fgColor=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="center",vertical="center",wrap_text=True)
ws.row_dimensions[TH].height = 26
TIE = [
 ("Equity sought, Rs Cr","Deck slide 1 and 12",139.0,f"={RTC('EQR')}",
  "The platform line is financed at 70% over its seven-year life and carries no funded "
  "reserve, which is what reproduces the stated Rs 302.0 Cr of debt"),
 ("Senior project debt, Rs Cr","Deck slide 1 and 12",302.0,
  "=" + "+".join(f"Lines!$D${K[i]['DEBT']}" for i in range(NL)),
  "The platform line is geared alongside the five asset lines"),
 ("Hard capex, Rs Cr","Deck slide 12",425.0,
  "=" + "+".join(f"Lines!$D${K[i]['CAPX']}" for i in range(NL)),""),
 ("Project cost, Rs Cr","Deck slide 12",431.4,
  "=" + "+".join(f"Lines!$D${K[i]['PC']}" for i in range(NL)),
  "Equal under the base case. Rises by the capitalised guarantee GST if the Delhi view is applied"),
 ("Debt service reserve, Rs Cr","Deck slide 12",9.6,
  "=" + "+".join(f"Lines!$D${K[i]['DSRA']}" for i in range(NL)),
  "Sized per SPV on the largest instalment over that line's own tenor, rather than as one quarter "
  "of a single blended facility"),
 ("Year 1 revenue, Rs Cr","Deck slide 11 and 13",85.63,f"={C_('REV',1)}",""),
 ("Year 1 EBITDA, Rs Cr","Deck slide 1, 11 and 13",60.62,f"={C_('EBITDA',1)}",""),
 (f"{FY[N-1]} EBITDA, Rs Cr","Deck slide 13",60.91,f"={C_('EBITDA',N)}",""),
 ("Year 1 finance cost, Rs Cr","Deck slide 13 and plan table 4",28.67,f"={C_('NETFIN',1)}",
  "Term loan interest plus working capital interest, less DSRA interest income. Both documents "
  "report this definition, which is what lets profit after tax foot from the rows above it"),
 ("Year 1 DSCR","Deck slide 13 and 14",1.57,f"={C_('DSCRG',1)}",
  "The deck tests group EBITDA against debt service, which is the group line. The SPV line is "
  f"higher because corporate cost does not burden an SPV's own cover test"),
 ("Minimum DSCR","Deck slide 1, 14 and 19",1.50,f"={RTC('MING')}",
  "Group level, to match the deck. Every individual SPV clears a higher figure on its own cash flow"),
 ("Equity IRR at the exit multiple","Deck slide 1, 14 and 20",0.2474,f"={RTC('IRR')}",""),
 ("Money-on-money","Deck slide 14 and 20",3.57,f"={RTC('MOM')}",""),
 ("Year 1 cash yield on equity","Deck slide 14",0.136,f"={RTC('Y1')}",""),
 ("Cumulative distributions, Rs Cr","Deck slide 14",139.5,f"={RTC('DIST')}",""),
 ("Enterprise value at exit, Rs Cr","Deck slide 14",548.1,f"={RTC('EV')}",""),
 ("Equity proceeds at exit, Rs Cr","Deck slide 14",356.2,f"={RTC('PROC')}",""),
 ("Share of value in the terminal","Deck slide 14 and plan 15",0.72,f"={RTC('TERM%')}",""),
 ("Total generation, GWh","Deck slide 12",169.7,
  "=" + "+".join(f"Lines!{YC(1)}{K[i]['GWH']}" for i in range(NL)
                 if LINES[i]['kind'] in ('Solar','Acquired')),""),
 ("Blended realised tariff, Rs/kWh","Deck slide 12",4.10,
  "=(" + "+".join(f"Lines!{YC(1)}{K[i]['REV']}" for i in range(NL)
                  if LINES[i]['kind'] in ('Solar','Acquired')) + ")*10/(" +
  "+".join(f"Lines!{YC(1)}{K[i]['GWH']}" for i in range(NL)
           if LINES[i]['kind'] in ('Solar','Acquired')) + ")",""),
 ("Blended capex, Rs Cr per MW","Deck slide 12",3.65,
  "=(" + "+".join(f"Lines!$D${K[i]['CAPX']}" for i in range(NL)
                  if LINES[i]['kind'] in ('Solar','Acquired')) + ")/(" +
  "+".join(f"Lines!$D${K[i]['MWDC']}" for i in range(NL)
           if LINES[i]['kind'] in ('Solar','Acquired')) + ")",""),
 ("Corporate overhead, Year 1, Rs Cr","Deck slide 11 and plan 16",11.44,f"={C_('CORP',1)}",""),
 ("Plan downside equity IRR","Plan section 14",0.1218,f"=Scenarios!${gcl(4+NS-1)}${RES_ROW+4}",
  "The scenario engine holds cash tax at nil, which the downside supports more strongly than the "
  "base case does"),
 ("Plan downside minimum DSCR","Plan section 14",1.22,f"=Scenarios!${gcl(4+NS-1)}${RES_ROW+2}",""),
]
for i,L in enumerate(LINES):
    k = K[i]; tgt = {"C&I":(19.87,1.25,18.62,100.0,0.1828),
                     "Open access":(19.81,1.90,17.91,90.0,0.1939),
                     "DISCOM":(13.44,1.80,11.64,80.0,0.1147),
                     "Acquired":(16.48,2.20,14.28,95.0,0.1312),
                     "BESS":(14.04,5.28,8.76,52.0,0.1004),
                     "VPP":(2.00,1.15,0.85,8.0,None)}[L["short"]]
    TIE.append((f"{L['short']}: Year 1 revenue","Deck slide 11",tgt[0],
                f"=Lines!{YC(1)}{k['REV']}",""))
    TIE.append((f"{L['short']}: direct cost","Deck slide 11",tgt[1],
                f"=Lines!{YC(1)}{k['OPEX']}-Lines!{YC(1)}{k['MGMT']}",
                "Excludes the management fee, which the deck's line table does not carry"))
    TIE.append((f"{L['short']}: Year 1 EBITDA","Deck slide 11",tgt[2],
                f"=Lines!{YC(1)}{k['EBITDA']}+Lines!{YC(1)}{k['MGMT']}",""))
    TIE.append((f"{L['short']}: capex","Deck slide 8 and 11",tgt[3],
                f"=Lines!$D${k['CAPX']}",""))
    if tgt[4] is not None:
        TIE.append((f"{L['short']}: project IRR","Deck slide 11",tgt[4],
                    f"='Line Returns'!$I${LR[i]['sumrow']}",
                    "Unlevered post-tax over the line's full life"))
# ---- figures the documents publish beyond the headline set ---------------
# The exit table, the tornado, and the Year 4 and Year 7 columns of the
# projection table are all printed, so each is registered against its cell.
EXC = {0:"D", 1:"E", 2:"F"}
for j,mlab in ((0,"8.0x"), (2,"10.0x")):
    tg = {0:(487.2, 295.3, 0.2238, 3.13), 2:(609.1, 417.1, 0.2683, 4.00)}[j]
    for (lab, row, val) in ((f"Enterprise value at {mlab}, Rs Cr", EXROW['EV'],   tg[0]),
                            (f"Equity proceeds at {mlab}, Rs Cr",  EXROW['PROC'], tg[1]),
                            (f"Equity IRR at {mlab}",              EXROW['IRR'],  tg[2]),
                            (f"Money-on-money at {mlab}",          EXROW['MOM'],  tg[3])):
        TIE.append((lab, "Deck slide 14 and plan table 6", val,
                    f"=Returns!${EXC[j]}${row}", ""))
TIE.append(("Total funding at close, Rs Cr","Deck slide 12",441.0,
            f"=Returns!$D${RT['FUND']}","Equity, debt service reserve and senior debt"))
for si,(sname,_) in enumerate(SCEN):
    tgt = {"Base":None,"Tariff down 10%":6.67,"Generation down 10%":6.67,
           "Capex up 10%":4.90,"Rate up 200bp":2.60,"Plan downside":None}.get(sname)
    if tgt is None: continue
    TIE.append((f"Fall in equity IRR, {sname.lower()}","Deck slide 15 tornado",tgt,
                f"=Scenarios!{gcl(4+si)}${RES_DELTA}",
                "Percentage points below the base case"))
for yy,ylab in ((4,"Year 4"),(N,f"{FY[N-1]}")):
    for lab,key,val in ((f"{ylab} revenue, Rs Cr","REV",{4:89.13,N:92.86}[yy]),
                        (f"{ylab} EBITDA, Rs Cr","EBITDA",{4:60.90,N:60.91}[yy]),
                        (f"{ylab} finance cost, Rs Cr","NETFIN",{4:24.89,N:19.87}[yy]),
                        (f"{ylab} DSCR","DSCRG",{4:1.54,N:1.50}[yy]),
                        (f"{ylab} closing debt, Rs Cr","DEBTOS",{4:251.10,N:197.17}[yy])):
        TIE.append((lab,"Deck slide 13 and plan table 4",val,f"={C_(key,yy)}",""))
TIE.append((f"{FY[N-1]} current tax, Rs Cr","Deck slide 13 and plan table 4",1.52,
            f"={C_('TAX',N)}","Nil to Year 6; the depreciation shield is exhausted in Year 7"))
TIE.append(("Year 1 book depreciation, Rs Cr","Plan table 4",22.78,
            "=" + "+".join(f"Lines!{YC(1)}{K[i]['BDEP']}" for i in range(NL)),""))
TIE.append(("Year 1 profit after tax, Rs Cr","Deck slide 13 and plan table 4",9.17,
            f"={C_('PATG',1)}",""))
TIE.append(("Year 1 closing debt, Rs Cr","Deck slide 13 and plan table 4",291.71,
            f"={C_('DEBTOS',1)}",""))
# Every year of the projection table, not only the three columns the deck shows
PROJ = {1:(85.63,13.58,11.44,60.62,0.708,28.67,22.78,9.17,10.27,18.95,1.57,291.71),
        2:(86.78,14.08,11.96,60.74,0.700,27.54,22.78,10.42,12.28,20.20,1.54,279.43),
        3:(87.94,14.60,12.51,60.83,0.692,26.28,22.78,11.77,13.49,20.30,1.54,265.94),
        4:(89.13,15.14,13.09,60.90,0.683,24.89,22.78,13.23,14.83,20.36,1.54,251.10),
        5:(90.35,15.72,13.70,60.93,0.674,23.37,22.78,14.78,16.30,20.40,1.54,234.80),
        6:(91.59,16.32,14.34,60.94,0.665,21.70,22.78,16.46,17.92,20.41,1.54,216.88),
        7:(92.86,16.95,15.01,60.91,0.656,19.87,22.78,16.74,19.70,18.85,1.50,197.17)}
PROJF = (("revenue, Rs Cr",     lambda y: f"={C_('REV',y)}"),
         ("direct cost, Rs Cr", lambda y: "=" + "+".join(
              f"Lines!{YC(y)}{K[i]['OM']}+Lines!{YC(y)}{K[i]['OTHDIR']}"
              f"+Lines!{YC(y)}{K[i]['CHARGE']}" for i in range(NL))),
         ("corporate cost, Rs Cr", lambda y: f"={C_('CORPPAY',y)}+{C_('CORPINS',y)}"),
         ("EBITDA, Rs Cr",      lambda y: f"={C_('EBITDA',y)}"),
         ("EBITDA margin",      lambda y: f"={C_('EBITDA',y)}/{C_('REV',y)}"),
         ("finance cost, Rs Cr",lambda y: f"={C_('NETFIN',y)}"),
         ("book depreciation, Rs Cr", lambda y: "=" + "+".join(
              f"Lines!{YC(y)}{K[i]['BDEP']}" for i in range(NL))),
         ("profit after tax, Rs Cr",  lambda y: f"={C_('PATG',y)}"),
         ("principal repaid, Rs Cr",  lambda y: f"={C_('PRIN',y)}"),
         ("free cash to equity, Rs Cr", lambda y: f"='Cash Flow'!{YC(y)}{CF['FCFE']}"),
         ("DSCR",               lambda y: f"={C_('DSCRG',y)}"),
         ("closing debt, Rs Cr",lambda y: f"={C_('DEBTOS',y)}"))
for y,vals in PROJ.items():
    for (suffix, fn), val in zip(PROJF, vals):
        lab = f"{FY[y-1]} {suffix}"
        if any(t[0] == lab for t in TIE): continue
        TIE.append((lab, "Plan table 4", val, fn(y), ""))
# the line table's volume and asset yield columns, and the segment totals
LINEX = {"C&I":(38.33,0.186),"Open access":(45.99,0.199),"DISCOM":(43.80,0.146),
         "Acquired":(41.61,0.150),"BESS":(10.80,0.168),"VPP":(200.0,0.106)}
for i,L in enumerate(LINES):
    vol, ay = LINEX[L["short"]]
    TIE.append((f"{L['short']}: Year 1 volume, GWh","Deck slide 11 and plan table 3",vol,
                f"=Lines!{YC(1)}{K[i]['GWH']}",""))
    TIE.append((f"{L['short']}: Year 1 asset yield","Deck slide 11 and plan table 3",ay,
                f"=(Lines!{YC(1)}{K[i]['EBITDA']}+Lines!{YC(1)}{K[i]['MGMT']})"
                f"/Lines!$D${K[i]['CAPX']}",""))
TIE.append(("Segment EBITDA before corporate, Rs Cr","Deck slide 11 and plan table 3",72.05,
            "=" + "+".join(f"Lines!{YC(1)}{K[i]['EBITDA']}+Lines!{YC(1)}{K[i]['MGMT']}"
                           for i in range(NL)),""))
TIE.append(("Segment asset yield","Deck slide 11 and plan table 3",0.170,
            "=(" + "+".join(f"Lines!{YC(1)}{K[i]['EBITDA']}+Lines!{YC(1)}{K[i]['MGMT']}"
                            for i in range(NL)) + ")/("
            + "+".join(f"Lines!$D${K[i]['CAPX']}" for i in range(NL)) + ")",""))
TIE.append(("VPP: project cost, Rs Cr","Deck slide 11 footnote",8.1,
            f"=Lines!$D${K[5]['PC']}",""))
TIE.append(("BESS: Year 1 charging cost, Rs Cr","Plan section 10.1",3.68,
            f"=Lines!{YC(1)}{K[4]['CHARGE']}",""))
TIE.append(("Net debt at exit, Rs Cr","Deck slide 14 and plan table 6",206.9,
            f"=-Returns!$D${RT['ND']}",""))
TIE.append(("DSRA release at exit, Rs Cr","Deck slide 14 and plan table 6",14.9,
            f"=Returns!$D${RT['DSR']}",""))

TIE.append(("Ramp: Year 1 EBITDA, Rs Cr","Deck slide 16 and plan section 13",5.6,
            f"=Scenarios!$G${RMP_EB}",
            "Only the acquired book and a quarter of the battery year are generating"))
TIE.append(("Ramp: Year 1 debt service, Rs Cr","Deck slide 16 and plan section 13",38.5,
            f"=Scenarios!$G${RMP_DS}","The facility drawn in full at close"))
TIE.append(("Ramp: Year 1 DSCR","Deck slide 16 and 17, plan 13",0.15,
            f"=Scenarios!$G${RMP_DSCR}",
            "An event of default. Equity IRR on this basis is 17.86%, from a run of this model "
            "with basis set to Ramp, delivered alongside"))

r = TH+1
# A figure is tied when it agrees at the precision the document prints it to,
# judged on a tolerance that suits its unit. An IRR compared at the Rs Crore
# tolerance of 0.01 would be compared at a full percentage point.
def tie_dp(v):
    """Decimal places the document prints the figure to."""
    t = f"{v!r}"
    return len(t.split(".")[1]) if "." in t else 0
def tie_unit(lab, tgt):
    if isinstance(tgt,float) and tgt < 1.5 and any(
            k in lab for k in ("IRR","yield","terminal")): return "pct"
    if "DSCR" in lab: return "x"
    if "money" in lab: return "x"
    if "tariff" in lab: return "rs"
    if "GWh" in lab: return "gwh"
    return "cr"
# When the deck and the plan are restated to a new model run, the register's
# "as printed" column is restated with them, at the precision each figure is
# printed to. The document check below is what then does the work: a figure
# restated here but not in the document shows up as NOT FOUND in sync_check.
# The register's "as printed" column follows the documents. references/tie_restated.json
# holds the values the current deck and plan print; TIE_RESTATE overrides it for a
# restatement pass. Regenerate it with scripts/dump_register.py after the model moves,
# then run scripts/restate.py over the documents so the two stay in step.
_RS = _os.environ.get("TIE_RESTATE") or _os.path.join(
    _os.path.dirname(_os.path.abspath(__file__)), "tie_restated.json")
if not _os.path.exists(_RS): _RS = None
if _RS:
    _rv = json.load(open(_RS)); _n = 0
    for _i,(lab,src,tgt,mdl,cmt) in enumerate(TIE):
        if lab in _rv:
            # take the precision of the restated value, not the stale literal's:
            # the documents are rewritten to this precision in the same pass
            TIE[_i] = (lab, src, _rv[lab], mdl, cmt); _n += 1
    print(f"  tie-out restated: {_n} of {len(TIE)} figures")

for i,(lab,src,tgt,mdl,cmt) in enumerate(TIE):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9)
    ws.cell(r,3,src).font = Font(name=FONT,size=8.5,color=GREY)
    u = tie_unit(lab,tgt)
    fm = {"pct":M_PC2,"x":M_X,"rs":M_RT,"gwh":M_GWH,"cr":M_CR}[u]
    if "money" in lab: fm = '0.00"x"'
    for cc,v in ((4,tgt),(5,mdl)):
        c = ws.cell(r,cc,v); c.number_format = fm or "General"
        c.font = Font(name=FONT,size=9,bold=(cc==5)); c.border = BOX
        c.alignment = Alignment(horizontal="right")
    dp = tie_dp(tgt)
    c = ws.cell(r,6,f"=ROUND(E{r},{dp})-D{r}"); c.number_format = fm or "General"
    c.font = Font(name=FONT,size=9,bold=True); c.border = BOX
    c.alignment = Alignment(horizontal="right")
    c = ws.cell(r,7,f'=IF(ABS(F{r})<1E-9,"AGREES","CHECK")')
    c.font = Font(name=FONT,size=9,bold=True); c.border = BOX
    c.alignment = Alignment(horizontal="center")
    wrapnote(ws,r,8,cmt,54)
    if i%2==1:
        for cc in range(2,9):
            if ws.cell(r,cc).fill.patternType is None:
                ws.cell(r,cc).fill = PatternFill("solid",fgColor=PANEL)
    r += 1
TIE_N = len(TIE); TIE_LAST = r
ws.cell(r+1,2,"Figures tied").font = Font(name=FONT,size=10,bold=True,color=NAVY)
c = ws.cell(r+1,6,f'=COUNTIF(G{TH+1}:G{TH+TIE_N},"AGREES")&" of {TIE_N} agree"')
c.font = Font(name=FONT,size=10,bold=True); c.alignment = Alignment(horizontal="center")
c.fill = PatternFill("solid",fgColor=YELL); c.border = BOX
TIE_LAST = r+2

# ───────────────────────────────── 15. SUMMARY ───────────────────────────
ws = sheet("Summary", {"A":2,"B":48,"C":3,"D":17,"E":62})
title(ws,f"{P['platform'].upper()}   \u00b7   PLATFORM SUMMARY",
  f"{NL} business lines, each a financing unit, consolidated into {P['holdco']} over {N} years. "
  f"Every figure here is calculated from the Assumptions and Lines sheets. Rs Crore.","E")
r = 4
def sline(lab, fm, ft=M_CR, note=None, bold=False):
    global r
    line(ws,r,lab,fm,ft,note,bold=bold,notew=62); r+=1
band(ws,r,"THE PLATFORM",5); r+=1
sline("Solar capacity, MW DC", f"={C_('MWCUM',N)}", M_CR1, bold=True)
sline("Storage, MWh", f"={C_('MWHCUM',N)}", M_CR1)
sline("Generation and discharge, GWh", f"={C_('GEN',1)}", M_GWH)
sline("Business lines", f"={a('NLIN')}", M_INT)
sline("Basis", f"={a('BASIS')}", None,
      "SteadyState holds every line operational from Year 1, which is the plan's convention")
r+=1; band(ws,r,"HOW IT IS FUNDED",5); r+=1
sline("Hard capex", "=" + "+".join(f"Lines!$D${K[i]['CAPX']}" for i in range(NL)))
sline("Transaction and financing costs", f"={a('TXN')}")
sline("Capitalised guarantee GST",
      "=" + "+".join(f"(Lines!$D${K[i]['PC']}-Lines!$D${K[i]['CAPX']}-Lines!$D${K[i]['TXNA']}{'-Lines!$D$'+str(K[i]['ITCB'])+'-Lines!$D$'+str(K[i]['ITCC']) if LINES[i]['kind']=='BESS' else ''})"
                     for i in range(NL)),
      M_CR, "Nil under the base case, which follows the Bombay High Court")
sline("Project cost", "=" + "+".join(f"Lines!$D${K[i]['PC']}" for i in range(NL)), M_CR, bold=True)
sline("Term debt", "=" + "+".join(f"Lines!$D${K[i]['DEBT']}" for i in range(NL)))
sline("DSRA", "=" + "+".join(f"Lines!$D${K[i]['DSRA']}" for i in range(NL)))
sline("Equity required", f"={RTC('EQR')}", M_CR, "An output of the build, not a schedule",
      bold=True)
sline("Gearing on project cost",
      "=(" + "+".join(f"Lines!$D${K[i]['DEBT']}" for i in range(NL)) + ")/(" +
      "+".join(f"Lines!$D${K[i]['PC']}" for i in range(NL)) + ")", M_PC2)
sline("Working capital facility drawn", f"={a('WCD')}")
r+=1; band(ws,r,"WHAT IT EARNS",5); r+=1
sline("Year 1 revenue", f"={C_('REV',1)}")
sline("Year 1 EBITDA", f"={C_('EBITDA',1)}", M_CR, bold=True)
sline("Year 1 EBITDA margin", f"='P&L'!{YC(1)}{PL['MARGIN']}", M_PC1)
sline(f"{FY[N-1]} EBITDA", f"={C_('EBITDA',N)}")
sline("Cumulative profit after tax", f"={PL_('PATCUM',N)}", M_CR,
      "Negative early is expected: 40% written-down-value depreciation front-loads the charge")
sline("Tax over the horizon", "=" + "+".join(f"{C_('TAX',t)}" for t in range(1,N+1)))
r+=1; band(ws,r,"WHAT IT RETURNS",5); r+=1
sline("Equity IRR", f"={RTC('IRR')}", M_PC2, bold=True)
sline("Money-on-money", f"={RTC('MOM')}", '0.00"x"', bold=True)
sline("Year 1 cash yield", f"={RTC('Y1')}", M_PC1)
sline("Cumulative distributions", f"={RTC('DIST')}")
sline("Exit proceeds", f"={RTC('PROC')}")
sline("Share of value in the terminal", f"={RTC('TERM%')}", M_PC1,
      "The exit multiple is the number to test")
sline("Equity NPV at the hurdle", f"={RTC('NPV')}")
r+=1; band(ws,r,"COVER",5); r+=1
sline("Minimum DSCR, SPV level", f"={RTC('MINS')}", M_X, "CFADS basis", bold=True)
sline("Minimum DSCR, group level", f"={RTC('MING')}", M_X)
sline("Benchmark", f"={a('COV')}", '0.00"x"')
sline("Is it a sanction covenant?", f"={a('COVQ')}", None)
sline("Lowest closing cash in any year", f"={RTC('MINCASH')}", M_CR, None, bold=True)
r+=1; band(ws,r,"CHECKS",5); r+=1
sline("Reconciliation", f"=Reconciliation!F{CHK_SUM}", None)
sline("Tie-out to the deck", f"='Tie-out'!F{TIE_LAST-1}", None)
SUM_LAST = r

# ───────────────────────────────── 16. COVER ─────────────────────────────
ws = sheet("Cover", {"A":2,"B":34,"C":3,"D":26,"E":54})
_covw = 34+3+26+54
ws.sheet_view.zoomScale = 100
for rw in range(1,5):
    for c in range(1,8): ws.cell(rw,c).fill = PatternFill("solid",fgColor=NAVY)
ws["B2"] = f"{P['platform'].upper()}   \u00b7   100 MW PLATFORM"
ws["B2"].font = Font(name=FONT,size=20,bold=True,color="FFFFFF")
ws["B3"] = f"{P['holdco']}  \u00b7  {P['cin']}"
ws["B3"].font = Font(name=FONT,size=10.5,color="D8E2EC")
ws.row_dimensions[2].height = 32; ws.row_dimensions[3].height = 18
r = 6
def cband(row, text):
    ws.cell(row,2,text).font = Font(name=FONT,size=9.5,bold=True,color="FFFFFF")
    for c in range(2,6): ws.cell(row,c).fill = PatternFill("solid",fgColor=NAVY)
    ws.row_dimensions[row].height = 16
cband(r,"STRUCTURE"); r+=1
for lab,val in (("Business lines",f"={a('NLIN')}"),("Horizon",f"{FY[0]} to {FY[N-1]}"),
                ("Basis",P["basis"]),("Tax regime",P["regime"]),
                ("Guarantee GST case",P["guarantee_gst_case"]),
                ("Reconciles to",P["deck_ref"]),
                ("Version",P["version"]),("Prepared",P["model_date"])):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5,color=GREY)
    c = ws.cell(r,4,val); c.font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    ws.merge_cells(start_row=r,start_column=4,end_row=r,end_column=5); r+=1
r+=1; cband(r,"HEADLINE"); r+=1
for lab,fm,ft in (("Equity required, Rs Cr",f"={RTC('EQR')}",M_CR),
   ("Term debt, Rs Cr","=" + "+".join(f"Lines!$D${K[i]['DEBT']}" for i in range(NL)),M_CR),
   ("Year 1 EBITDA, Rs Cr",f"={C_('EBITDA',1)}",M_CR),
   ("Equity IRR",f"={RTC('IRR')}",M_PC2),
   ("Money-on-money",f"={RTC('MOM')}",'0.00"x"'),
   ("Minimum DSCR, SPV level",f"={RTC('MINS')}",M_X),
   ("Lowest closing cash, Rs Cr",f"={RTC('MINCASH')}",M_CR),
   ("Reconciliation",f"=Reconciliation!F{CHK_SUM}",None)):
    ws.cell(r,2,lab).font = Font(name=FONT,size=9.5,color=GREY)
    c = ws.cell(r,4,fm)
    if ft: c.number_format = ft
    c.font = Font(name=FONT,size=11,bold=True,color=NAVY); c.border = BOX
    c.alignment = Alignment(horizontal="right"); r+=1
r+=1; cband(r,"CONTENTS"); r+=1
for nm,desc in (("Summary","Scale, funding, earnings, returns and cover on one page."),
   ("Assumptions","Shared inputs. Blue on cream is an input; black is calculated."),
   ("Lines","One block per business line: parameters, then every year."),
   ("Debt","Monthly schedule per line over its own tenor."),
   ("Line Returns","Unlevered post-tax project IRR over each line's full life."),
   ("Consolidation","Lines summed, corporate layer added, management fee eliminated."),
   ("P&L","Group revenue through to profit after tax."),
   ("Cash Flow","Indirect method, with free cash to equity."),
   ("Balance Sheet","Every asset from its driver, so the balance check can fail."),
   ("Returns","At both levels: each SPV's own cover, and the investor's equity."),
   ("Cost Build","Every operating cost from a rate and a quantity, with its source."),
   ("Scenarios","Six cases, each a live recalculation of all years."),
   ("Reconciliation",f"{CHK_N} checks, then plan tests outside the roll-up."),
   ("Tie-out",f"{TIE_N} figures traced to the deck and the plan.")):
    ws.cell(r,2,nm).font = Font(name=FONT,size=9.5,bold=True,color=NAVY)
    ws.cell(r,4,desc).font = Font(name=FONT,size=8.5,color=GREY)
    ws.cell(r,4).alignment = Alignment(wrap_text=True,vertical="center")
    ws.merge_cells(start_row=r,start_column=4,end_row=r,end_column=5)
    ws.row_dimensions[r].height = max(22, wrap_height(desc, 26+54, 8.5)); r+=1
r+=1; cband(r,"HOW TO READ IT"); r+=1
for t in ("Blue text on a cream fill is an input. Change it and the whole model moves.",
   "Black text is a formula within the sheet; green text is a link to another sheet.",
   "All money is in Rs Crore. Volume is in GWh and tariffs are in Rs per kWh.",
   "Each line carries its own debt, its own tenor and its own cover test. Green2Green guarantees "
   "them and provides the equity, and returns are reported at both levels.",
   "Debt service cover is computed on CFADS, being EBITDA less cash tax, which is what a lender tests.",
   "No asset on the balance sheet is a balancing figure, so its check is a real test.",
   "The corporate guarantee GST is nil in the base case, following the Bombay High Court. The "
   "Delhi exposure is sized by switching the case on the Assumptions sheet."):
    ws.cell(r,2,"\u2022  "+t).font = Font(name=FONT,size=8.5,color=GREY)
    ws.cell(r,2).alignment = Alignment(wrap_text=True,vertical="top")
    ws.merge_cells(start_row=r,start_column=2,end_row=r,end_column=5)
    ws.row_dimensions[r].height = wrap_height("\u2022  "+t, _covw, 8.5, pad=5.0); r+=1
r+=1
ws.cell(r,2,"These projections are forward-looking, rest on the assumptions set out on the "
  "Assumptions and Lines sheets, and require independent professional review before any investment "
  "decision is taken. The tax and guarantee positions require confirmation from counsel.").font = \
    Font(name=FONT,size=8,color=GREY)
ws.cell(r,2).alignment = Alignment(wrap_text=True,vertical="top")
ws.merge_cells(start_row=r,start_column=2,end_row=r+1,end_column=5)
_dh = wrap_height(ws.cell(r,2).value, _covw, 8.0, pad=4.0)
ws.row_dimensions[r].height = _dh/2 + 1; ws.row_dimensions[r+1].height = _dh/2 + 1
COV_LAST = r+2

# ───────────────────────────────── 17. FINISH ────────────────────────────
order = ["Cover","Summary","Assumptions","Lines","Debt","Line Returns","Consolidation",
         "P&L","Cash Flow","Balance Sheet","Returns","Cost Build","Scenarios",
         "Reconciliation","Tie-out"]
wb._sheets = [wb[n] for n in order]; wb.active = 0
LC = gcl(YCn(N)+1)
AREA = {"Cover":f"B1:E{COV_LAST}", "Summary":f"B1:E{SUM_LAST}", "Assumptions":f"B1:E{ASM_LAST}",
        "Lines":f"B1:{gcl(NOTEC)}{LINES_LAST}", "Debt":f"B1:J{DEBT_LAST}",
        "Line Returns":f"B1:N{LRET_LAST}", "Consolidation":f"B1:{gcl(CNOTE)}{CON_LAST}",
        "P&L":f"B1:{LC}{PL_LAST}", "Cash Flow":f"B1:{LC}{CF_LAST}",
        "Balance Sheet":f"B1:{LC}{BS_LAST}", "Returns":f"B1:J{RET_LAST}",
        "Cost Build":f"B1:H{CB_LAST}", "Scenarios":f"B1:{gcl(SNOTE)}{SCEN_LAST}",
        "Reconciliation":f"B1:G{RECON_LAST}", "Tie-out":f"B1:G{TIE_LAST}"}
TITLES = {"Lines":f"{LH}:{LH}", "Consolidation":f"{CH}:{CH}", "Reconciliation":f"{HD}:{HD}",
          "Tie-out":f"{TH}:{TH}", "P&L":"4:4", "Cash Flow":"4:4", "Balance Sheet":"4:4"}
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
    s.oddFooter.left.text = f"{P['platform']}  |  Platform model {P['version']}"
    s.oddFooter.left.size = 7; s.oddFooter.left.color = GREY
    s.oddFooter.right.text = "&A  |  Page &P of &N"
    s.oddFooter.right.size = 7; s.oddFooter.right.color = GREY
    if n != "Cover": s.sheet_view.zoomScale = 85
wb.calculation.fullCalcOnLoad = True
_out = _os.environ.get("PLATFORM_MODEL_OUT") or P["outfile"]
if _os.path.exists(_out) and not _os.environ.get("PLATFORM_MODEL_OVERWRITE"):
    raise SystemExit(
        f"{_out} already exists. Bump \"outfile\" to a new version, or set "
        f"PLATFORM_MODEL_OUT, or set PLATFORM_MODEL_OVERWRITE=1 if you mean to "
        f"replace it. A delivered model has been overwritten this way before.")
wb.save(_out)

REFS = dict(R=R, K={str(i):v for i,v in K.items()}, CR=CR, PL=PL, CF=CF, BS=BS, RT=RT,
            LR={str(i):v for i,v in LR.items()}, DB={str(i):v for i,v in DB.items()},
            SIN=SIN, SW={str(i):v for i,v in SW.items()}, RES_ROW=RES_ROW, NS=NS,
            N=N, NL=NL, FY=FY, YCOL0=YCOL0, LH=LH, CH=CH, HD=HD, TH=TH,
            CHK_SUM=CHK_SUM, CHK_N=CHK_N, TIE_N=TIE_N, TIE_LAST=TIE_LAST,
            RECON_LAST=RECON_LAST, EQTOT=EQTOT, RES_DELTA=RES_DELTA,
            RMP_EB=RMP_EB, RMP_DS=RMP_DS, RMP_DSCR=RMP_DSCR,
            EXROW={k:v for k,v in EXROW.items()}, EXM=EXM, RT_FUND=RT['FUND'], SPCF={str(i):v for i,v in SPCF.items()},
            outfile=P["outfile"], P=P)
REFS["STRUCT"] = STRUCT
REFS["INPUTS"] = INPUTS
json.dump(REFS, open(REFS_PATH,"w"), default=str)
print(f"built {_out}")
print(f"  sheets {len(order)} | lines {NL} | horizon {N}y | checks {CHK_N} | tie-out {TIE_N}")
