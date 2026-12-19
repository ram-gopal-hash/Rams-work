#!/usr/bin/env python3
"""Kaamyabi business plan v4.4 -> v4.5.

Figures come from Kaamyabi_100MW_PlatformModel_v1.0.xlsx. Sensitivity points
come from thirteen separate builds of the same engine, each recalculated and
read from its own workbook.
"""
import docx, sys, collections

SRC = "/mnt/user-data/uploads/3e5afa4c-Kaamyabi_100MW_BusinessPlan_v4.4.docx"
OUT = "/mnt/user-data/outputs/Kaamyabi_100MW_BusinessPlan_v4.5.docx"
hits = collections.Counter(); misses = []

def sub_para(p, old, new):
    n = 0
    for r in p.runs:
        if old in r.text:
            r.text = r.text.replace(old, new); n += 1
    joined = "".join(r.text for r in p.runs)
    if old in joined and p.runs:
        p.runs[0].text = joined.replace(old, new)
        for r in p.runs[1:]: r.text = ""
        n += 1
    return n

def swap(d, old, new, where=None):
    n = 0
    tgt = d.paragraphs if where is None else [d.paragraphs[i] for i in where]
    for p in tgt: n += sub_para(p, old, new)
    if where is None:
        for t in d.tables:
            for row in t.rows:
                for c in row.cells:
                    for p in c.paragraphs: n += sub_para(p, old, new)
    if n: hits[old] = n
    else: misses.append(repr(old))
    return n

def retext(d, idx, text):
    p = d.paragraphs[idx]
    if not p.runs:
        misses.append(f"P{idx:03d} has no runs"); return
    p.runs[0].text = text
    for r in p.runs[1:]: r.text = ""
    hits[f"P{idx:03d}"] += 1

def tcell(d, ti, ri, ci, text):
    c = d.tables[ti].cell(ri, ci); p = c.paragraphs[0]
    if p.runs:
        p.runs[0].text = text
        for r in p.runs[1:]: r.text = ""
    else:
        p.add_run().text = text
    hits[f"T{ti}"] += 1

d = docx.Document(SRC)

# ─── executive summary and headline returns ──────────────────────────────
retext(d, 44,
 "Kaamyabi proposes to raise Rs 139.1 Cr of equity to build and operate a 100 MW distributed "
 "renewable platform, funded alongside Rs 302.0 Cr of senior project debt at 70:30 gearing. "
 "At steady state the platform generates Rs 85.6 Cr of revenue, Rs 60.6 Cr of EBITDA and "
 "Rs 19.0 Cr of free cash to equity in Year 1, with a minimum debt service coverage ratio of "
 "1.50x at the group and 1.84x at the borrowing entities. On a 9.0x EV/EBITDA exit at the end "
 "of Year 7, the equity returns 24.74% and 3.57x money-on-money.")

# ─── structure: each line borrows on its own balance sheet ───────────────
retext(d, 62,
 "The correlation between these four is low. A state that tightens open access rules will not "
 "stop paying its DISCOM PPAs. An MSME under working capital stress does not affect an "
 "acquired asset in a different state. Each line is held in its own SPV and borrows against "
 "the assets on that balance sheet, on its own tenor and its own cover test, so a lender "
 "underwrites the cash flow it is lending against rather than a blended average. Green2Green "
 "guarantees the facilities, raises the equity and inducts it into the SPVs. Cover at the "
 "borrowing entities does not fall below 1.84x; after the corporate layer the group figure is "
 "1.50x, and the difference between the two is what the platform costs.")

# ─── line-level project IRRs over each asset's full life ─────────────────
for old, new in (("17.29%","18.28%"), ("18.31%","19.39%"), ("10.74%","11.47%"),
                 ("12.38%","13.12%"), ("13.17%","10.04%")):
    swap(d, old, new)

# ─── the two return measures, and the tax year ───────────────────────────
retext(d, 108,
 "The two return measures in this document are not the same thing and should not be compared "
 "directly. The project IRRs in the final column are unlevered and post-tax over each asset's "
 "full life, so they absorb cash tax from roughly Year 5 onward. The equity IRR reported in "
 "Sections 3 and 15 is levered, after corporate tax, over seven years, in which cash tax "
 "arises only in Year 7.")
retext(d, 111,
 "Cumulative free cash to equity over the seven years is Rs 139.5 Cr, against Rs 139.1 Cr "
 "invested.")
retext(d, 112,
 "Revenue grows at 1.4% a year, which is what a fully built platform does. The escalators are "
 "2% on the C&I and open access lines, 1.5% on the acquired book, and none at all on the "
 "DISCOM PPA. The capacity utilisation factors in Section 6 are stated net of module "
 "degradation across the contracted term, so generation carries no further degradation; the "
 "acquired line is modelled at 19% precisely because it is mid-life and already carries it. "
 "EBITDA is flat in absolute terms and the margin declines from 70.8% to 65.6% because "
 "operating costs and corporate overhead both escalate at 5% against near-flat revenue.")

# ─── tax ─────────────────────────────────────────────────────────────────
retext(d, 114,
 "Current tax is nil to Year 6 and Rs 1.52 Cr in Year 7. Solar power generating systems "
 "attract 40% written-down-value depreciation, which on a Rs 431.4 Cr block produces Rs 172.6 "
 "Cr of tax depreciation in Year 1 alone. Cumulative unabsorbed depreciation peaks at Rs 202 "
 "Cr in Year 3 and is down to Rs 78 Cr by the end of Year 7, which is why the shield expires "
 "inside the plan period. Under the concessional regime at 25.168%, now Section 200 of the "
 "Income-tax Act 2025 in place of Section 115BAA of the 1961 Act, minimum alternate tax does "
 "not apply.")
retext(d, 115,
 "The availability of 40% depreciation, whether a standalone battery qualifies for that rate "
 "rather than 15% as general plant, the treatment of the acquired portfolio's opening "
 "written-down value, and the indefinite carry-forward of unabsorbed depreciation each need "
 "confirmation from tax counsel. If tax depreciation were instead restricted to a "
 "straight-line 5.28%, equity IRR falls from 24.74% to 21.05% and minimum cover from 1.50x to "
 "1.29x. The shield is worth 3.7 percentage points of IRR and 21 basis points of cover. That "
 "is material to the covenant as well as the return, so an opinion is required before close.")
retext(d, 116,
 "No tax on exit is modelled. The terminal value in Section 15 is gross proceeds, and the gain "
 "of Rs 217.2 Cr over invested equity is shown untaxed. Depending on whether the exit is a "
 "share sale or an asset sale, the holding period and the investor's residence, a rate between "
 "12.5% and 25.168% could apply, which would reduce the equity IRR from 24.74% to between "
 "23.73% and 22.64%.")

# ─── debt ────────────────────────────────────────────────────────────────
retext(d, 118,
 "Senior debt of Rs 302.0 Cr is modelled at 9.5% on annuity repayment, over a 15-year "
 "door-to-door tenor for the five asset lines and seven years for the platform build, giving "
 "total annual debt service of Rs 38.54 Cr. Minimum DSCR is 1.84x at the borrowing entities "
 "and 1.50x after corporate cost, against the 1.20x that Indian lenders typically covenant for "
 "operating solar. A one-quarter debt service reserve of Rs 9.6 Cr is funded from equity at "
 "financial close on the five asset facilities; the platform facility carries no reserve and "
 "rests on the guarantee.")

# ─── sensitivity narrative ───────────────────────────────────────────────
retext(d, 128,
 "Revenue is the dominant driver and capex is second. A 10% revenue shortfall costs 6.7 "
 "percentage points of equity IRR, whether it arrives as a lower tariff or as generation below "
 "P50; the two are arithmetically identical. A 10% capex overrun across the platform costs 4.9 "
 "percentage points. The three tariff rows above appear smaller only because each moves a "
 "single line out of four. Minimum cover moves less than the IRR on the upside cases because "
 "the binding year is Year 7, where a higher tariff also brings forward cash tax.")
retext(d, 131,
 "Stacking the adverse cases gives the downside: C&I at Rs 4.75, open access at Rs 4.00, "
 "DISCOM at Rs 2.80, storage at 500 cycles, debt at 10.25%, capex 5% over budget, and an 8.0x "
 "exit. Equity IRR is 12.18%, money-on-money is 2.03x, minimum DSCR is 1.22x and Year 1 EBITDA "
 "is Rs 54.1 Cr. Every line stays current on its own debt through all of that, which is the "
 "more important result.")
retext(d, 134,
 "Seventy-two percent of investor value sits in the terminal, not in the cash flows. Cumulative "
 "distributions over seven years are Rs 139.5 Cr against Rs 356.2 Cr of exit proceeds at 9.0x. "
 "That is normal for an infrastructure platform, and it is also the answer to why the headline "
 "IRR is above 24%: the platform yields about 13.6% a year in cash on invested equity, and the "
 "rest comes from selling an operating book at a multiple.")

# ─── assumptions and open items ──────────────────────────────────────────
retext(d, 153,
 "-\tCapacity utilisation factors stated net of module degradation, O&M escalation 5%, "
 "overhead escalation 5%. The 200 GWh the aggregation platform intermediates is third-party "
 "volume, outside the four generation lines, so none of its fee income is intra-group and "
 "nothing eliminates on consolidation.")
retext(d, 163,
 "-\tThe tax position on 40% written-down-value depreciation under Section 200 of the "
 "Income-tax Act 2025, whether a standalone battery qualifies for that rate rather than 15% as "
 "general plant, the treatment of the acquired portfolio's opening written-down value, and the "
 "rate applying to any gain on exit.")

# ─── table 4, the seven-year projection ──────────────────────────────────
T4 = {1:("85.63","86.78","87.94","89.13","90.35","91.59","92.86"),
      2:("13.58","14.08","14.60","15.14","15.72","16.32","16.95"),
      3:("11.44","11.96","12.51","13.09","13.70","14.34","15.01"),
      4:("60.62","60.74","60.83","60.90","60.93","60.94","60.91"),
      5:("70.8%","70.0%","69.2%","68.3%","67.4%","66.5%","65.6%"),
      6:("28.67","27.54","26.28","24.89","23.37","21.70","19.87"),
      7:("22.78","22.78","22.78","22.78","22.78","22.78","22.78"),
      8:("nil","nil","nil","nil","nil","nil","1.52"),
      9:("9.17","10.42","11.77","13.23","14.78","16.46","16.74"),
      10:("10.27","12.28","13.49","14.83","16.30","17.92","19.70"),
      11:("18.95","20.20","20.30","20.36","20.40","20.41","18.85"),
      12:("1.57","1.54","1.54","1.54","1.54","1.54","1.50"),
      13:("291.71","279.43","265.94","251.10","234.80","216.88","197.17")}
for ri, vals in T4.items():
    for ci, v in enumerate(vals, 1): tcell(d, 4, ri, ci, v)
# the row is net of DSRA interest income, so profit after tax foots from the
# rows above it in every year
tcell(d, 4, 6, 0, "Finance cost, net of DSRA interest")

# ─── table 5, the sensitivity grid: one build per point ──────────────────
T5 = {1:("7.0x to 11.0x","19.67% to 28.71%","1.50x"),
      2:("base to +10%","24.74% to 19.85%","1.50x to 1.37x"),
      3:("base to 10% below","24.74% to 18.08%","1.50x to 1.32x"),
      4:("Rs 4.50 to Rs 5.50","22.07% to 25.56%","1.42x to 1.50x"),
      5:("Rs 3.75 to Rs 4.60","22.23% to 25.70%","1.47x to 1.48x"),
      6:("Rs 2.50 to Rs 3.30","22.55% to 25.45%","1.44x to 1.53x"),
      7:("400 to 700 per year","21.73% to 26.17%","1.42x to 1.54x"),
      8:("8.75% to 10.75%","25.75% to 23.03%","1.54x to 1.44x"),
      9:("60% to 75%","22.13% to 26.50%","1.68x to 1.42x"),
      10:("40% WDV or 5.28% SLM","24.74% or 21.05%","1.50x or 1.29x")}
for ri, vals in T5.items():
    for ci, v in enumerate(vals, 1): tcell(d, 5, ri, ci, v)

# ─── table 6, the exit bridge ────────────────────────────────────────────
T6 = {1:("60.91","60.91","60.91"), 2:("487.2","548.1","609.1"),
      3:("(206.9)","(206.9)","(206.9)"), 4:("14.9","14.9","14.9"),
      5:("295.3","356.2","417.1"), 6:("22.38%","24.74%","26.83%"),
      7:("3.13x","3.57x","4.00x")}
for ri, vals in T6.items():
    for ci, v in enumerate(vals, 1): tcell(d, 6, ri, ci, v)

# ─── table 7, the risk register ──────────────────────────────────────────
for old, new in (
  ("10% overrun costs 5.1 percentage points of equity IRR and Rs 13.9 Cr of additional equity",
   "10% overrun costs 4.9 percentage points of equity IRR and Rs 12.9 Cr of additional equity"),
  ("10% shortfall costs 6.8 percentage points and takes DSCR to 1.37x",
   "10% shortfall costs 6.7 percentage points and takes DSCR to 1.32x"),
  ("+200 bp costs 3.0 percentage points and takes DSCR to 1.38x",
   "+200 bp costs 2.6 percentage points and takes DSCR to 1.35x"),
  ("A 10% fall applied to all four generation lines costs 6.8 percentage points",
   "A 10% fall applied to all four generation lines costs 6.7 percentage points"),
  ("At Rs 3.75 equity IRR falls to 21.69%", "At Rs 3.75 equity IRR falls to 22.23%"),
  ("400 cycles instead of 600 costs 3.6 percentage points of equity IRR",
   "400 cycles instead of 600 costs 3.0 percentage points of equity IRR"),
  ("Costs 1.4 percentage points of equity IRR, before any tax on exit",
   "Costs 3.7 percentage points of equity IRR and 21 basis points of cover, before any tax on exit"),
  ("9.0x to 7.0x costs 5.1 percentage points", "9.0x to 7.0x costs 5.1 percentage points")):
    if old != new: swap(d, old, new)

# ─── remaining headline figures anywhere in the document ─────────────────
for old, new in (("24.32%","24.74%"), ("3.46x","3.57x"), ("1.56x","1.50x"),
                 ("1.26x","1.22x")):
    swap(d, old, new)

# ─── paragraphs the gate found still carrying v4.4 figures ──────────────
retext(d, 48,
 "Battery economics are anchored on cycles, not on price. On Rs 2.60 Cr/MWh of capex, a battery "
 "cycled once a day at Rs 16.00/kWh returns 4.42% and does not come close to the cost of debt, "
 "while one cycled 1.65 times a day at Rs 13.00/kWh returns 10.04%. Both are unlevered and "
 "post-tax over a twelve-year life, with operating cost escalating at 5%.")
retext(d, 119,
 "The facility is floating rate, so the 9.5% is an assumption about the full 15 years rather "
 "than a price fixed at close. The platform carries headroom against that. A sustained 125 "
 "basis point increase to 10.75% reduces equity IRR to 23.03% and minimum DSCR to 1.44x. A 200 "
 "basis point increase reduces them to 22.14% and 1.35x. On the model's own rate runs, cover "
 "falls to 1.28x at 13.00% and 1.19x at 14.50%, so rates would need to rise roughly 490 basis "
 "points and stay there for the full term before minimum cover reaches a 1.20x covenant.")
retext(d, 120,
 "The binding constraint is therefore the covenant level rather than the rate. At a 1.35x "
 "covenant the breach point falls to roughly a 250 basis point rise, which is a realistic move "
 "over fifteen years, so the covenant is a term to negotiate deliberately rather than accept. "
 "Kaamyabi intends to hedge a majority of the exposure through a swap or cap. Actual pricing "
 "requires a bank quotation and is not modelled.")
retext(d, 144,
 "Capex is held at management estimate. Published 2026 benchmarks for Indian ground-mount capex "
 "range from Rs 3.5 to Rs 4.5 Cr/MW, and the assumptions used here sit at or below the lower "
 "bound of that range. Repricing the open access and DISCOM lines to the Rs 4.00 Cr/MW "
 "mid-point raises project cost to Rs 461.4 Cr, the equity requirement to Rs 148.7 Cr and "
 "senior debt to Rs 323.0 Cr, and reduces equity IRR to 21.30% with minimum cover at 1.44x. "
 "Contingency and interest during construction would sit on top of that and are not modelled.")
retext(d, 170,
 "Capex by line sums to Rs 425.0 Cr (100.0 + 90.0 + 80.0 + 95.0 + 52.0 + 8.0). Sources of Rs "
 "441.0 Cr equal debt of Rs 302.0 Cr plus equity of Rs 139.0 Cr, and equal uses of Rs 431.4 Cr "
 "project cost plus Rs 9.6 Cr DSRA. Segment EBITDA of Rs 72.05 Cr less corporate overhead of Rs "
 "11.44 Cr equals consolidated EBITDA of Rs 60.62 Cr. Year 1 debt service of Rs 38.54 Cr splits "
 "into Rs 28.27 Cr of term loan interest and Rs 10.27 Cr of principal, with a further Rs 1.02 "
 "Cr of working capital interest carried outside the annuity. DSCR of 1.57x equals Rs 60.62 Cr "
 "over Rs 38.54 Cr. Every one of these ties is reproduced as a live check on the Reconciliation "
 "sheet of the accompanying financial model.")

# ─── the equity ask at the precision the model produces ─────────────────
swap(d, "139.1", "139.0")

# ─── the construction ramp, on the model's own Ramp basis ───────────────
retext(d, 49,
 "The steady-state convention is a simplification. The plan models 100 MW as operational from "
 "Day 1. That is the right basis for comparing lines against each other, and it is not the "
 "financing case. If 75 MW is greenfield and commissions over 18 to 24 months while full debt "
 "sits drawn, Year 1 EBITDA is Rs 5.6 Cr against Rs 38.5 Cr of debt service, a DSCR of 0.15x. "
 "Section 13 sets out how the drawdown must be structured.")
retext(d, 122,
 "The drawdown structure matters more than the pricing. The model assumes 100 MW operational "
 "from Day 1 with full debt drawn at close. Run instead on the ramp, where only the acquired "
 "25 MW generates from month one and the greenfield capacity commissions over 18 to 24 months, "
 "Year 1 EBITDA is Rs 5.6 Cr against Rs 38.5 Cr of debt service: a DSCR of 0.15x and an event "
 "of default in the first year. Cover reaches 1.07x in Year 2 and 1.54x from Year 3. Equity IRR "
 "under that ramp is 17.86%. Three structuring requirements follow, and none is optional:")
retext(d, 123,
 "Debt must be drawn pro rata with commissioning rather than in full at close, so that debt "
 "service begins only against cash-generating assets. Interest during construction must be "
 "capitalised into project cost and funded within the facility. Principal repayment needs a "
 "moratorium running to six months past the last commissioning date, with the debt service "
 "reserve sized on post-moratorium service rather than on the Rs 38.5 Cr steady-state number. "
 "Of the three, the model currently implements the moratorium alone, which lifts Year 1 cover "
 "only to 0.19x: interest still accrues on a fully drawn facility, so the drawdown profile is "
 "the requirement that carries the result.")
swap(d, "Year 1 DSCR of 0.51x, event of default", "Year 1 DSCR of 0.15x, event of default")

d.save(OUT)
print(f"saved {OUT}")
print(f"  {sum(hits.values())} edits across {len(hits)} distinct changes")
if misses:
    print(f"  NOT FOUND ({len(misses)}):")
    for m in misses: print("   ", m)
    sys.exit(1)
