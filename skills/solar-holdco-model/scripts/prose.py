#!/usr/bin/env python3
"""Everything no register entry covers: the sensitivity table, the risk tables, the
sources-and-uses rows, and the paragraphs the Line 5 rebuild made wrong rather than
merely stale.

Every pair is written out explicitly rather than matched by value, because stressed
outcomes share digits with each other and with the base case.
"""
# base: equity IRR 27.639%, minimum DSCR 1.7063x, equity Rs 147.27 Cr, MoM 3.984x

CONSUMED = {"Fall in equity IRR, capex up 10%",
            "Fall in equity IRR, tariff down 10%",
            "Fall in equity IRR, generation down 10%",
            "Fall in equity IRR, rate up 200bp"}

SENS = {
 "Exit multiple": (
  "7.0x to 11.0x",
  "23.03% to 31.33%",
  "1.71x"
 ),
 "Capex": (
  "base to +10%",
  "27.64% to 23.10%",
  "1.71x to 1.55x"
 ),
 "Generation vs P50": (
  "base to 10% below",
  "27.64% to 21.81%",
  "1.71x to 1.51x"
 ),
 "C&I tariff": (
  "Rs 4.50 to Rs 5.50",
  "25.27% to 28.37%",
  "1.62x to 1.70x"
 ),
 "Open access tariff": (
  "Rs 3.75 to Rs 4.60",
  "25.41% to 28.50%",
  "1.63x to 1.68x"
 ),
 "DISCOM tariff": (
  "Rs 2.50 to Rs 3.30",
  "25.69% to 28.27%",
  "1.63x to 1.73x"
 ),
 "BESS host diesel runtime": (
  "150 to 1,500 hours a year",
  "25.17% to 29.46%",
  "1.62x to 1.77x"
 ),
 "Interest rate": (
  "8.75% to 10.75%",
  "28.51% to 26.16%",
  "1.75x to 1.59x"
 ),
 "Gearing": (
  "60% to 75%",
  "25.01% to 29.32%",
  "1.89x to 1.60x"
 ),
 "Tax depreciation regime": (
  "40% WDV or 5.28% SLM",
  "27.64% or 24.03%",
  "1.71x or 1.51x"
 )
}
PAIRS = []
WHOLE = []
# plan table 1 was cycles against a Rs/kWh tariff, which the line no longer has.
# It is now the thing that actually decides the return: what the host burns today.
BESS_TABLE = {
 "header": ["Host diesel profile","Cycles: shaving + diesel","EBITDA (Rs Cr)",
            "Asset yield","Project IRR"],
 "rows": [("No genset at the host",      "360 + 0",   "6.56", "15.3%", "13.67%"),
          ("Urban commercial, 150 h/yr", "348 + 12",  "7.02", "16.3%", "14.85%"),
          ("Industrial estate, 900 h/yr","285 + 75",  "9.26", "21.5%", "20.30%"),
          ("Weak grid, 1,500 h/yr",      "235 + 125","11.05", "25.7%", "24.34%")],
}
BESS_CYCLES = {}
# plan table 5 still carries the old row label; rename it as well as its values
SENS_RENAME = {"BESS cycles": "BESS host diesel runtime"}
SOURCES_USES = {"VPP platform build": "3.7", "BESS": "43.0", "BESS, 20 MWh": "43.0",
                "Hard capex": "411.7"}

# ── paragraphs the Line 5 rebuild made wrong ─────────────────────────────
PARAGRAPHS = [
 ("Until there is, this line earns a commission on bilateral matching between "
  "parties, with DISCOM aggregation contracts as the first extension.",
  "Until there is, the line earns in three ways, none of them a share of energy "
  "value: a fee for each MW of flexibility contracted to a distribution licensee, "
  "a fee for each kWh of aggregated open access arranged between a generator and "
  "a buyer, and an annual fee for each site where a customer runs the platform "
  "under its own name. Retail peer-to-peer trading would be a fourth. It is "
  "carried at nil and will be modelled when operational rules are notified."),

 ("The sixth is a demand aggregation platform that intermediates 200 GWh a year "
  "between distributed supply and flexible industrial load, and contracts with "
  "distribution licensees to discharge their flexibility obligations.",
  "The sixth is a demand aggregation platform. It contracts flexibility to "
  "distribution licensees discharging a statutory obligation, arranges aggregated "
  "open access between third-party generators and buyers, and runs the same "
  "software under customers' own names at their campuses."),

 ("That gives Rs 0.85 Cr of EBITDA at a 42% margin.",
  "The line loses Rs 0.07 Cr in Year 1, covers its fixed base in Year 2 and "
  "reaches Rs 3.37 Cr of EBITDA by Year 7. Because that base does not move with "
  "volume, the number to watch is the breakeven volume rather than the margin: "
  "23.8 MW of contracted flexibility, 38.3 GWh of open access or 11.5 campus "
  "sites, if any one stream had to carry the line alone. None of the three "
  "reaches its own breakeven inside the anchor portfolio, which is the argument "
  "for running all three rather than picking one."),

 ("VPP at 200 GWh intermediated at Re 0.05/kWh, plus two DISCOM aggregation "
  "contracts at Rs 35 lakh and Rs 0.30 Cr of campus aggregation, against Rs 1.15 "
  "Cr of platform operating cost.",
  "VPP at 6.6 MW of contracted flexibility at Rs 8 lakh per MW, 11.7 GWh of "
  "aggregated open access at Rs 0.30/kWh and four campus sites at Rs 10 lakh "
  "each, against Rs 1.15 Cr of platform operating cost. Retail peer-to-peer is "
  "carried at nil."),

 ("The 200 GWh the aggregation platform intermediates is third-party volume, "
  "outside the four generation lines, so none of its fee income is intra-group "
  "and nothing eliminates on consolidation.",
  "The open access volume the aggregation platform arranges is third-party "
  "volume, outside the four generation lines, so none of its fee income is "
  "intra-group and nothing eliminates on consolidation. The flexibility MW come "
  "from the group's own battery window and from the interruptible load of its own "
  "customers, and the share passed back to those participants is carried as a "
  "cost of the platform line."),

 # ── Line 5, rewritten around what the customer actually buys ──
 ("Battery economics are anchored on cycles, not on price. On Rs 2.60 Cr/MWh of "
  "capex, a battery cycled once a day at Rs 16.00/kWh returns 4.42% and does not "
  "come close to the cost of debt, while one cycled 1.65 times a day at Rs "
  "13.00/kWh returns 10.04%. Both are unlevered and post-tax over a twelve-year "
  "life, with operating cost escalating at 5%.",
  "Battery economics are anchored on what the host saves, not on a price per unit. "
  "A solar-charged battery has one daytime charging window, so one discharge a day "
  "is a hard ceiling, and no Indian tariff now makes a second cycle pay: Maharashtra "
  "removed its night rebate in March 2026, leaving a Rs 1.28/kWh spread on overnight "
  "charging against Rs 7.73 on the host's own solar surplus. The line is therefore "
  "built on one cycle and on three savings that stack inside it."),

 ("Kaamyabi installs and owns battery storage at industrial sites and charges per "
  "kWh discharged. The customer avoids diesel at Rs 22 to 25/kWh and time-of-day "
  "peak grid rates of Rs 15 to 18/kWh, well above the Rs 8 to 12 average industrial "
  "tariff, and pays Rs 13.00/kWh with no capital outlay. This is the behind-the-meter "
  "margin identified in Section 1.3.",
  "Kaamyabi installs and owns battery storage at industrial sites that already have "
  "solar, and is paid a share of a measured saving rather than a price per unit. The "
  "host puts up no capital and keeps 15% of what it saves. Billing a share of a "
  "verified saving also keeps the line on the right side of GST: a peak-shaving and "
  "availability service is taxable and preserves input credit, where a per-kWh sale "
  "of electricity is exempt and would reverse it."),

 ("Capex is Rs 2.60 Cr/MWh, or Rs 52 Cr for 20 MWh. Installed cost in this segment "
  "moves sharply with system size, from roughly Rs 15,000 to 25,000 per kWh above "
  "2 MWh to Rs 25,000 to 40,000 per kWh below 500 kWh, so the assumption holds only "
  "if the fleet is deployed as roughly ten installations of 2 MWh rather than forty "
  "of 500 kWh. Site selection is sized accordingly. At 600 cycles a year and 90% "
  "depth of discharge, the fleet delivers 10.8 GWh a year. That produces Rs 14.04 Cr "
  "of revenue, against charging cost of Rs 3.68 Cr at Rs 3.00/kWh input and 88% "
  "round-trip efficiency, and Rs 1.60 Cr of O&M and augmentation reserve, for Rs 8.76 "
  "Cr of EBITDA on Rs 52 Cr. Project IRR over a 12-year life is 10.04%.",
  "Capex is Rs 43.0 Cr for 20 MWh, built as ten installations of 2 MWh at a two-hour "
  "rate, so 10 MW of inverter. It is costed in two parts because the duration choice "
  "has to be priced rather than assumed: Rs 1.589 Cr per MWh of energy and Rs 1.122 Cr "
  "per MW of inverter, which is Rs 21,500 per kWh in this configuration. Each site is "
  "a 2 MWh system, so the published 2 to 10 MWh band governs at Rs 20,000 to 28,000 "
  "per kWh; a framework order across the fleet saves 8 to 12% on racks, which is 4 to "
  "6% of turnkey, because site works and commissioning stay fixed per location. The "
  "three savings are Rs 3.90 Cr of demand charge, from clipping half the inverter off "
  "billed demand at Rs 650 per kVA a month; Rs 3.77 Cr of time-of-day, moving the "
  "host's own solar surplus from a Rs 2.82 export credit into a Rs 10.55 evening peak; "
  "and Rs 4.16 Cr of displaced diesel, net of the energy that refills the battery. "
  "Rs 11.83 Cr in total, of which Kaamyabi is paid 85%, giving Rs 10.06 Cr of revenue "
  "against Rs 0.80 Cr of operating cost and Rs 9.26 Cr of EBITDA. Project IRR over a "
  "fifteen-year life is 20.31%."),

 ("Raising the price does not fix a badly cycled battery. At one cycle a day, "
  "reaching a 13% return needs roughly Rs 25/kWh, which is above the diesel it is "
  "meant to displace. Selecting for sites that can support close to two cycles a day, "
  "meaning a daytime solar surplus to charge from and both an evening peak and a "
  "diesel-backed load to discharge into, is the whole commercial exercise. Six hundred "
  "cycles a year over 12 years is 7,200 full-equivalent cycles, inside a standard LFP "
  "warranty envelope at 90% depth of discharge, and the Rs 1.60 Cr annual reserve "
  "funds capacity augmentation.",
  "Site selection is the whole commercial exercise, and diesel is what it selects for. "
  "On tariff savings alone the line returns under 10%; with a host that already burns "
  "diesel it returns 20.31%. The criterion is specific and measurable from an hour "
  "meter and a fuel bill: a genset of around 250 kVA running about 900 hours a year, "
  "the industrial-estate benchmark of three hours a day. Urban commercial sites run 60 "
  "to 150 hours and do not qualify. The three duties share one battery and one charging "
  "window, so they share one cycle budget: 285 discharges a year for peak shaving and "
  "75 for diesel, 360 against a ceiling of 365. At that rate the 6,000-cycle warranty "
  "outlasts the fifteen-year life and no augmentation is required, where two cycles a "
  "day would bring an Rs 8.2 Cr replacement forward into year ten."),
]

WHOLE = [
 ("Rs 60.6 Cr", "Rs 60.1 Cr"),
 # slide 11's footnote still described a loss-making aggregation line and a 200 GWh
 # intermediation volume, neither of which survives
 ("Rs Crore unless stated.",
  "Rs Crore unless stated. Project IRRs are unlevered and post-tax over each asset's "
  "full life, so they are not comparable with the equity IRR reported elsewhere, which "
  "is levered over seven years and meets cash tax only in Year 7. Storage is paid a "
  "share of a measured customer saving rather than a price per unit, and returns 20.31% "
  "on a host that already burns diesel against 13.67% on one that does not. Aggregation "
  "returns 20.36% on a Rs 3.7 Cr build that carries no debt; its open access volume is "
  "third-party volume outside the four generation lines, so none of that fee income is "
  "intra-group."),
 ("Capex by line sums to Rs",
  "Capex by line sums to Rs 411.7 Cr (100.0 + 90.0 + 80.0 + 95.0 + 43.0 + 3.7). "
  "Segment EBITDA of Rs 76.58 Cr less corporate overhead of Rs 11.43 Cr equals "
  "consolidated EBITDA of Rs 65.15 Cr. Every one of these ties is reproduced as a "
  "live check on the Reconciliation sheet of the accompanying financial model."),
]

# ── headline sentences and risk-table cells, all sourced to the model ────
PAIRS += [
 # per-line project IRRs
 ("project IRR over 25 years is 18.28%",      "project IRR over 25 years is 17.52%"),
 ("Project IRR is 19.39%",                    "Project IRR is 18.55%"),
 ("project IRR of 11.47% over 25 years",      "project IRR of 11.05% over 25 years"),
 ("Project IRR over a 20-year remaining life is 13.12%",
  "Project IRR over a 20-year remaining life is 12.61%"),
 # consolidated headlines
 ("Rs 85.6 Cr of revenue, Rs 60.6 Cr of EBITDA and Rs 19.0 Cr",
  "Rs 80.7 Cr of revenue, Rs 60.1 Cr of EBITDA and Rs 22.0 Cr"),
 ("generating Rs 60.6 Cr of EBITDA and returning 24.7% to equity",
  "generating Rs 60.1 Cr of EBITDA and returning 27.6% to equity"),
 ("Equity returns 24.7% and",                 "Equity returns 27.6% and"),
 ("the platform yields about 13.6% a year in cash",
  "the platform yields about 14.9% a year in cash"),
 ("the margin declines from 70.8% to 65.6%",  "the margin rises from 74.4% to 70.6%"),
 ("Current tax is nil to Year 6 and Rs 1.52 Cr in Year 7",
  "Current tax is nil to Year 6 and Rs 4.73 Cr in Year 7"),
 ("Current tax is nil to Year 6 and Rs 1.5 Cr in Year 7",
  "Current tax is nil to Year 6 and Rs 4.7 Cr in Year 7"),
 ("Rs 1.5 Cr in Year 7, as 40% written-down-value depreciation is exhausted",
  "Rs 4.7 Cr in Year 7, as 40% written-down-value depreciation is exhausted"),
 ("Rs 356.2 Cr of exit proceeds at 9.0x",     "Rs 411.3 Cr of exit proceeds at 9.0x"),
 ("Revenue grows at 1.4% a year, which is what a fully built platform does. The "
  "escalators are 2% on the C&I and open access lines",
  "Revenue grows at 2.8% a year: the generation lines only escalate, and storage and "
  "aggregation ramp on top of them. The escalators are 2% on the C&I and open access lines"),
 ("Revenue grows at 1.4% a year on 2% escalators for the C&I and open access "
  "lines and 1.5% on the acquired book",
  "Revenue grows at 2.8% a year: 2% escalators on the C&I and open access lines, "
  "1.5% on the acquired book, and storage and aggregation ramping on top"),
 ("| Hard capex | 425.0", "| Hard capex | 411.7"),
 ("Hard capex | 425.0", "Hard capex | 411.7"),
 # risk-table percentage-point falls
 ("10% overrun costs 4.9 percentage points of equity IRR and Rs 12.9 Cr of additional equity",
  "10% overrun costs 4.5 percentage points of equity IRR and Rs 13.7 Cr of additional equity"),
 ("4.9 percentage points of IRR, Rs 12.9 Cr more equity",
  "4.5 percentage points of IRR, Rs 13.7 Cr more equity"),
 ("10% shortfall costs 6.7 percentage points and takes DSCR to 1.32x",
  "10% shortfall costs 5.8 percentage points and takes DSCR to 1.51x"),
 ("6.7 percentage points, DSCR to 1.32x", "5.8 percentage points, DSCR to 1.51x"),
 ("A 10% fall applied to all four generation lines costs 6.7 percentage points",
  "A 10% fall applied to all four generation lines costs 5.8 percentage points"),
 ("A 10% revenue shortfall costs 6.7 percentage points",
  "A 10% revenue shortfall costs 5.8 percentage points"),
 ("the largest single sensitivity at 6.7 percentage points",
  "the largest single sensitivity at 5.8 percentage points"),
 ("a 10% tariff cut costs the same 6.7 percentage points as a 10% generation shortfall",
  "a 10% tariff cut costs the same 5.8 percentage points as a 10% generation shortfall"),
 ("+200 bp costs 2.6 percentage points and takes DSCR to 1.35x",
  "+200 bp costs 2.3 percentage points and takes DSCR to 1.49x"),
 ("2.6 percentage points at +200 bp, DSCR to 1.35x",
  "2.3 percentage points at +200 bp, DSCR to 1.49x"),
 ("400 cycles instead of 600 costs 3.0 percentage points of equity IRR",
  "A host with no diesel to displace costs 3.0 percentage points of equity IRR"),
 ("4.2 percentage points at 400 cycles not 600",
  "3.0 percentage points with no diesel to displace"),
 ("At Rs 3.75 equity IRR falls to 22.23%", "At Rs 3.75 equity IRR falls to 25.41%"),
 ("Costs 3.7 percentage points of equity IRR and 21 basis points of cover",
  "Costs 3.6 percentage points of equity IRR and 19 basis points of cover"),
 ("equity IRR falls from 24.74% to 21.05% and minimum cover from 1.59x to 1.29x",
  "equity IRR falls from 27.64% to 24.03% and minimum cover from 1.71x to 1.51x"),
 ("The shield is worth 3.7 percentage points of IRR", "The shield is worth 3.6 percentage points of IRR"),
 ("9.0x to 7.0x costs 5.1 percentage points", "9.0x to 7.0x costs 4.6 percentage points"),
 ("5.1 percentage points from 9.0x to 7.0x", "4.6 percentage points from 9.0x to 7.0x"),
 ("the equity returns 24.74% and 3.57x money-on-money",
  "the equity returns 27.64% and 3.98x money-on-money"),
 ("24.74%", "27.64%"), ("3.57x", "3.98x"), ("1.84x", "2.06x"),
 ("money-on-money is 2.03x", "money-on-money is 2.49x"),
 ("Year 1 EBITDA is Rs 54.1 Cr", "Year 1 EBITDA is Rs 53.5 Cr"),
 ("money-on-money 2.03x", "money-on-money 2.49x"),
 ("Equity IRR is 12.18%", "Equity IRR is 16.32%"),
 ("Equity IRR 13.93%", "Equity IRR 16.32%"),
 ("minimum DSCR is 1.22x", "minimum DSCR is 1.36x"),
 ("minimum DSCR\n1.27x", "minimum DSCR\n1.36x"),
 ("storage at 500 cycles", "a storage host with no diesel"),
 ("Capex totals Rs 425.0 Cr", "Capex totals Rs 411.7 Cr"),
 ("giving total annual debt service of Rs 38.54 Cr",
  "giving total annual debt service of Rs 35.15 Cr"),
 ("The plan carries Rs 11.44 Cr of Year 1 corporate overhead",
  "The plan carries Rs 11.41 Cr of Year 1 corporate overhead"),
 ("-   Capex of Rs 4.00, Rs 3.60, Rs 3.20 and Rs 3.80 Cr/MW for the C&I, open access, "
  "DISCOM and acquisition lines, and Rs 2.60 Cr/MWh for storage.",
  "-   Capex of Rs 4.00, Rs 3.60, Rs 3.20 and Rs 3.80 Cr/MW for the C&I, open access, "
  "DISCOM and acquisition lines, and Rs 2.15 Cr/MWh for storage, split into Rs 1.589 Cr "
  "per MWh of energy and Rs 1.122 Cr per MW of inverter."),
 ("-   Storage at Rs 13.00/kWh discharged, 600 cycles, 90% depth of discharge, "
  "88% round-trip efficiency, Rs 3.00/kWh charging input.",
  "-   Storage paid 85% of a verified customer saving, not a price per unit: demand "
  "charge at Rs 650/kVA a month on half the inverter, time-of-day at a Rs 10.55 peak "
  "against a Rs 2.82 solar charge, and diesel at Rs 134.50 a litre on a 250 kVA genset "
  "running 900 hours. 360 cycles a year across all duties, 90% depth of discharge, "
  "88% round-trip efficiency."),
]
