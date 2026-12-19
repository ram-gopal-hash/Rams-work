#!/usr/bin/env python3
"""Kaamyabi investor deck v1.5 -> v1.6.

Every figure written here comes from Kaamyabi_100MW_PlatformModel_v1.0.xlsx,
which reproduces the deck's capital structure exactly (debt Rs 301.98 Cr against
Rs 302.0 Cr stated, equity Rs 139.01 Cr against Rs 139.1 Cr).
"""
from pptx import Presentation
import sys, collections

SRC = "/mnt/user-data/uploads/48f30526-Kaamyabi_100MW_InvestorDeck_v1.5.pptx"
OUT = "/mnt/user-data/outputs/Kaamyabi_100MW_InvestorDeck_v1.6.pptx"
hits = collections.Counter(); misses = []

def _frames(slide):
    for sh in slide.shapes:
        if sh.has_text_frame: yield sh.text_frame
        if sh.has_table:
            for r in sh.table.rows:
                for c in r.cells: yield c.text_frame

def sub(tf, old, new):
    """Replace inside one run where possible, else across a paragraph."""
    n = 0
    for p in tf.paragraphs:
        for r in p.runs:
            if old in r.text:
                r.text = r.text.replace(old, new); n += 1
        joined = "".join(r.text for r in p.runs)
        if old in joined and p.runs:
            p.runs[0].text = joined.replace(old, new)
            for r in p.runs[1:]: r.text = ""
            n += 1
    return n

def swap(slides, old, new, scope=None):
    n = 0
    for i, s in enumerate(slides, 1):
        if scope and i not in scope: continue
        for tf in _frames(s): n += sub(tf, old, new)
    if n: hits[old] = n
    else: misses.append(f"{old!r}" + (f" on slide {scope}" if scope else ""))
    return n

def retext(slide, name, text):
    """Write paragraphs into the run-bearing paragraphs only.

    A blank spacer paragraph carries no run, so adding one to it would take
    the shape's default size rather than the body size and overflow the box.
    Spacers are left untouched.
    """
    for sh in slide.shapes:
        if sh.name == name and sh.has_text_frame:
            tf = sh.text_frame
            paras = text.split("\n\n")
            targets = [p for p in tf.paragraphs if p.runs]
            if len(paras) > len(targets):
                misses.append(f"{name!r}: {len(paras)} paragraphs into {len(targets)} slots")
                return False
            for j, p in enumerate(targets):
                if j < len(paras):
                    p.runs[0].text = paras[j]
                    for r in p.runs[1:]: r.text = ""
                else:
                    for r in p.runs: r.text = ""
            hits[f"slide text {name}"] += 1
            return True
    misses.append(f"shape {name!r}"); return False

def chart_title(slide, old, new):
    for sh in slide.shapes:
        if sh.has_chart and sh.chart.has_title:
            tf = sh.chart.chart_title.text_frame
            for p in tf.paragraphs:
                for r in p.runs:
                    if old in r.text:
                        r.text = r.text.replace(old, new); hits["chart title"] += 1; return True
    misses.append(f"chart title {old!r}"); return False

def cell(slide, row, col, text):
    for sh in slide.shapes:
        if sh.has_table:
            c = sh.table.cell(row, col); tf = c.text_frame
            p = tf.paragraphs[0]
            if p.runs:
                p.runs[0].text = text
                for r in p.runs[1:]: r.text = ""
            else:
                p.add_run().text = text
            hits["table cell"] += 1
            return True
    misses.append(f"table on slide (row {row} col {col})"); return False

prs = Presentation(SRC); S = list(prs.slides)
sl = lambda n: S[n-1]

# ─── 1. headline returns, every slide that carries them ──────────────────
for old, new in (("24.32%","24.74%"), ("24.3%","24.7%"), ("3.46x","3.57x"),
                 ("1.56x","1.50x"), ("1.26x","1.22x"), ("14.8%","13.6%")):
    swap(S, old, new)

# ─── 2. line economics, slide 11: project IRRs over each asset's life ─────
for old, new in (("17.29%","18.28%"), ("18.31%","19.39%"), ("10.74%","11.47%"),
                 ("12.38%","13.12%"), ("13.17%","10.04%")):
    swap(S, old, new, scope={11})
retext(sl(11), "Text 6",
  "Rs Crore unless stated. Project IRRs are unlevered and post-tax over each asset's full "
  "life. Aggregation is not meaningful on that basis: Rs 8.1 Cr of platform build against "
  "Rs 0.85 Cr of EBITDA does not return its capital unlevered, and the line is held for the "
  "contracts it secures for the generation book. The 200 GWh it intermediates is third-party "
  "volume, outside the four generation lines, so none of its fee income is intra-group. The "
  "equity IRR reported elsewhere is levered over seven years, in which cash tax arises only in "
  "Year 7. The two are not comparable.")

# ─── 3. structure: six financing units under one holdco ──────────────────
swap(S, "Six lines, one balance sheet", "Six lines, six financing units", scope={2})
retext(sl(2), "Text 21",
  "Rs 139.5 Cr of distributions over seven years against Rs 356.2 Cr of exit proceeds at 9.0x. "
  "The exit multiple is the number to test.")
retext(sl(2), "Text 9",
  "Four 25 MW generation lines differentiated by counterparty, 20 MWh of storage, and a "
  "demand aggregation platform. Each line borrows against its own assets and its own cash "
  "flow, with Green2Green as guarantor.")
swap(S, "Six lines on one balance sheet: four generation counterparties, storage, and aggregation",
     "Six lines, each its own financing unit: four generation counterparties, storage, and aggregation",
     scope={8})
retext(sl(8), "Text 48",
  "Capex totals Rs 425.0 Cr. Each line sits in its own SPV and borrows against the assets on "
  "its own balance sheet, on its own tenor and its own cover test. Green2Green guarantees the "
  "facilities, raises the equity and inducts it into the SPVs.")
retext(sl(10), "Text 9",
  "A state that tightens open access rules does not stop paying its DISCOM PPAs. An MSME "
  "under working capital stress does not affect an acquired asset in another state. The "
  "correlation between the four is low, which is what lets each SPV borrow on its own "
  "merits while the guarantee carries the group: cover at the borrowing entities never "
  "falls below 1.84x, and 1.50x after the corporate layer.")

# ─── 4. projections, slide 13 ────────────────────────────────────────────
for r, vals in {1:(None,"89.13","92.86"), 2:(None,"60.90","60.91"),
                3:(None,"68.3%","65.6%"), 4:("28.67","24.89","19.87"),
                5:(None,None,"1.52"), 6:("9.17","13.23","16.74"),
                7:(None,"1.54x",None), 8:("291.7","251.1","197.2")}.items():
    for c, v in enumerate(vals, 1):
        if v is not None: cell(sl(13), r, c, v)
# the label matches the plan's definition; the footnote carries it in full
cell(sl(13), 4, 0, "Finance cost, net")
retext(sl(13), "Text 7",
  "Revenue grows at 1.4% a year on 2% escalators for the C&I and open access lines and 1.5% "
  "on the acquired book, with no escalation on the DISCOM PPA. The capacity utilisation "
  "factors are stated net of module degradation across the contracted term, so no further "
  "degradation is applied. Current tax is nil to Year 6 and Rs 1.5 Cr in Year 7, as 40% "
  "written-down-value depreciation is exhausted. The position requires confirmation from "
  "tax counsel.")

# ─── 5. returns and the exit bridge, slide 14 ────────────────────────────
swap(S, "Equity returns 24.7% and 3.57x, with 71% of value in the terminal rather than the cash flows",
     "Equity returns 24.7% and 3.57x, with 72% of value in the terminal rather than the cash flows",
     scope={14})
for r, vals in {1:("487.2","548.1","609.1"), 2:("(206.9)","(206.9)","(206.9)"),
                3:("14.9","14.9","14.9"), 4:("295.3","356.2","417.1"),
                5:("22.38%","24.74%","26.83%"), 6:("3.13x","3.57x","4.00x")}.items():
    for c, v in enumerate(vals, 1): cell(sl(14), r, c, v)
retext(sl(14), "Text 22",
  "Cumulative distributions over seven years are Rs 139.5 Cr against Rs 356.2 Cr of exit "
  "proceeds at 9.0x. The platform yields about 13.6% a year in cash; the rest comes from "
  "selling an operating book at a multiple.\n\n"
  "The 9.0x is the number to test against comparable Indian renewable platform transactions. "
  "Three routes exist at Year 7: trade sale, InvIT monetisation, or refinance and hold.")

# ─── 6. sensitivity, slides 2, 15 and 17 ─────────────────────────────────
swap(S, "6.8 percentage points", "6.7 percentage points", scope={2, 15})
retext(sl(15), "Text 9",
  "The three tariff bars move one generation line at a time; the others move the whole "
  "platform. Applied across all four generation lines, a 10% tariff cut costs the same 6.7 "
  "percentage points as a 10% generation shortfall. Revenue is revenue.")
retext(sl(15), "Text 13",
  "C&I Rs 4.75, open access Rs 4.00, DISCOM Rs 2.80, 500 battery cycles, debt at 10.25%, "
  "capex 5% over, 8.0x exit.\n\n"
  "Equity IRR 12.18%, money-on-money 2.03x, minimum DSCR 1.22x. Every line stays current on "
  "its own debt throughout.")
for old, new in (
  ("5.1 percentage points of IRR, Rs 13.9 Cr more equity",
   "4.9 percentage points of IRR, Rs 12.9 Cr more equity"),
  ("6.8 percentage points, DSCR to 1.37x", "6.7 percentage points, DSCR to 1.32x"),
  ("3.6 percentage points at 400 cycles not 600", "4.2 percentage points at 400 cycles not 600"),
  ("3.0 percentage points at +200 bp, DSCR to 1.38x",
   "2.6 percentage points at +200 bp, DSCR to 1.35x")):
    swap(S, old, new, scope={17})

# ─── 7. diligence and the tax position, slide 18 ─────────────────────────
retext(sl(18), "Text 33",
  "Depreciation at 40% written-down value under Section 200 of the Income-tax Act 2025, "
  "whether a standalone battery qualifies for that rate rather than 15% as general plant, "
  "and the rate on any gain at exit.")
retext(sl(18), "Text 42",
  "The accompanying financial model carries a Reconciliation sheet with sixty-two live "
  "checks, a Cost Build sheet where every operating cost derives from a rate and a quantity, "
  "and a Tie-out sheet mapping every figure in this deck to the cell that produces it. All "
  "three are open for review.")
swap(S, "seven-sheet financial model", "fifteen-sheet financial model", scope={20})

# ─── 8. the DISCOM yield assumption becomes a bid threshold ──────────────
swap(S, "Current discovered tariffs in the decentralised programmes Kaamyabi intends to bid.",
     "Current discovered tariffs in the decentralised programmes Kaamyabi intends to bid, and "
     "the 20% capacity utilisation factor, which is a bid threshold rather than a forecast: "
     "sites below it are declined.", scope={18})

# ─── 8b. the equity ask, and slide 16 on the model's own ramp basis ─────
# The model gives Rs 139.01 Cr; the deck printed a rounded-up Rs 139.1 Cr.
swap(S, "139.1", "139.0")
# Slide 16 is the counterfactual: debt drawn in full at close against capacity
# that is not yet generating. Every figure here is the model on its Ramp basis.
swap(S, "Rs 19.7 Cr", "Rs 5.6 Cr", scope={16})
swap(S, "Rs 38.6 Cr", "Rs 38.5 Cr", scope={16})
swap(S, "Year 1 DSCR of 0.51x", "Year 1 DSCR of 0.15x")
swap(S, "0.51x", "0.15x", scope={16})
retext(sl(16), "Text 16",
  "An event of default in the first repayment year, and equity IRR falls to 17.9%.")
retext(sl(16), "Text 32",
  "Running to six months past the last commissioning date. On its own this lifts Year 1 cover "
  "only to 0.19x: the drawdown profile is what fixes it.")

# ─── 9. embedded charts ──────────────────────────────────────────────────
from pptx.chart.data import CategoryChartData

def rechart(slide, cats, series):
    for sh in slide.shapes:
        if not sh.has_chart: continue
        cd = CategoryChartData(); cd.categories = cats
        for nm, vals in series: cd.add_series(nm, vals)
        sh.chart.replace_data(cd)
        hits["chart"] += 1
        return True
    misses.append("chart"); return False

# Year 7 EBITDA and free cash both move; the series are read off the statements
rechart(sl(13), ["Y1","Y2","Y3","Y4","Y5","Y6","Y7"],
        [("EBITDA", (60.62, 60.74, 60.83, 60.90, 60.93, 60.94, 60.91)),
         ("Free cash to equity", (18.95, 20.20, 20.30, 20.36, 20.40, 20.41, 18.85))])

# The tornado is re-sorted: losing the 40% depreciation shield is now the
# fourth-largest single exposure, where v1.5 ranked it the smallest.
rechart(sl(15),
        ["Generation 10% below P50", "Exit at 7.0x not 9.0x", "Capex 10% over budget",
         "SLM tax depreciation", "BESS at 400 cycles", "C&I tariff Rs 4.50",
         "Open access Rs 3.75", "DISCOM tariff Rs 2.50", "Debt at 10.75%"],
        [("Change in equity IRR, percentage points",
          (6.67, 5.07, 4.90, 3.69, 3.01, 2.67, 2.51, 2.19, 1.71))])

chart_title(sl(15), "24.32%", "24.74%")

prs.save(OUT)
print(f"saved {OUT}")
print(f"  {sum(hits.values())} edits applied across {len(hits)} distinct changes")
if misses:
    print(f"  NOT FOUND ({len(misses)}):")
    for m in misses: print("   ", m)
    sys.exit(1)
