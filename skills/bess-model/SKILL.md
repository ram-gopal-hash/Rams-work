---
name: bess-model
description: "Price a BESS deal for G2G Kaamyabi as a capacity lease, a share of the customer's verified saving, or a storage PPA, solving the price against whichever constraint binds — usually the lender's cover ratio, not the return threshold. Builds a 9-sheet Excel workbook. Use whenever Ram mentions BESS, battery storage, energy storage, storage PPA, battery lease, peak shaving, demand charge or maximum demand reduction, DG offset, ToD arbitrage, or uploads a supplier battery quote and asks how to price it or whether the deal works. Trigger on casual phrasing too: 'does this battery deal make sense?', 'what should we charge for storage?'. Covers the four-part value stack (demand charges, ToD arbitrage, diesel displacement, solar-surplus shifting), the GST structuring that decides whether input credit survives, and the corridor between G2G's floor and the customer's ceiling. For solar-only use solar-model; for the 100 MW platform line use solar-holdco-model."
---

# BESS Financial Model — G2G Kaamyabi Format

_v1.2 — adds: physical feasibility checks (one-charging-window rule, nameplate sizing, PCS power, grid-charging economics test), live on Value Stack section F._

_v1.1 — adds: Scenario Comparison as pricing source of truth; TV/warranty as negotiable-until-contracted; rebuild protocol; integrity-checks vs deal-verdict separation._

## What This Skill Does

Prices a behind-the-meter BESS deal from a supplier quote. Three contract structures, named for what they are:

- **Capacity lease:** ₹/kW/month on the power held ready at the customer's billed peak, plus a small ₹/kWh throughput fee. The host keeps the demand-charge upside above the reserved power. Taxable as a service, so the input credit survives, and almost all revenue is insulated from a volume shortfall.
- **Shared savings:** a percentage of what the customer measurably saves, 60–90% depending on the deal. The customer puts up no capital and pays nothing if nothing is saved. Also taxable as a service, but it brings baselining into the contract: agree the baseline, the measurement method, a reset rule for a material change of use, and a dispute route before signing.
- **Storage PPA:** ₹/kWh on energy discharged. The simplest to explain and the worst on two counts. It reaches only the energy stream, so a demand-charge saving is out of its reach at any rate; and billing per unit of electricity reads as a supply of electrical energy, which is exempt and puts the whole input credit at risk under Section 17(2).

All three are **tolling structures**. G2G owns and operates the battery; the customer supplies the charging energy. This single fact drives the whole architecture — see "The Tolling Insight" below.

**Price all three to the same return and they produce the same base-case cash flows.** Model the cash flow once and let a comparison sheet carry the pricing expressions and the downside, because the downside is the only place the structures separate. Shave 20% off discharge and a capacity lease keeps about 98% of revenue, a shared-savings deal about 85%, and a per-kWh PPA 80%, because a volume shortfall leaves the demand charge untouched. That table is the most useful page in the workbook for a negotiation.

Two deliverables, always:
1. The `.xlsx` workbook (live formulas; static Python-solved grids where a solver is unavoidable).
2. A chat summary carrying **one priced case**: the price in each of the three expressions, the return it produces, the cover ratio, and whether it clears the platform threshold.

---

## Step 0: Architecture First — Do Not Build Yet

Ram wants the design discussed before any code runs. This is a consistent, explicit preference across sessions. Present the plan — capex build-up, tenure scenarios, terminal-value treatment, value-stack structure — and get agreement. Then build.

Skipping this step produces a model that gets rebuilt anyway. It is not a shortcut.

---

## The Tolling Insight (the thing that makes BESS different from solar)

**Charging source does not affect G2G's IRR.** The customer buys the input energy. Whether the battery charges from grid off-peak, solar surplus, or a diesel-fired unicorn, G2G's cash flows are identical.

What charging source *does* affect:
- The **customer's** all-in cost, and therefore their willingness-to-pay ceiling.
- The **cycles per day** achievable — which is the single largest driver of the required PPA tariff.
- The **dispatch rights** that need writing into the contract.

Consequence: the model needs two halves that meet at one number.

```
G2G FLOOR                          CUSTOMER CEILING
(what we must charge               (what they can pay
 for 18% post-tax IRR)              and still save money)
        │                                   │
        └──────── THE CORRIDOR ─────────────┘
              If negative, there is no deal.
```

**Lead with the corridor in every summary.** A beautifully solved floor price is worthless if the customer's ceiling sits below it. On the Site A 250 kW / 522 kWh deal at 1 cycle/day, the floor was ₹20.48/kWh and the ceiling ₹10.62 — the deal did not exist until cycles rose. Say so plainly and early.

---

## Step 1: Read the Supplier Quote — What to Extract and What to Distrust

| Extract | Watch for |
|---|---|
| Supply cost (ex-works, ex-GST) | Almost never the full capex. See below. |
| kW (PCS) / kWh (nameplate) | |
| Cycle life to 70% SOH (e.g. 8,000) | Sets the degradation curve and the cycle budget. |
| Round-trip efficiency | **Frequently absent.** If absent, flag it — see Negotiation Points. |
| Uptime / availability guarantee | 95% is common; 96–98% is the C&I benchmark. |
| O&M / extended warranty schedule | Frequently ambiguous on per-year vs lump-sum. **Ask.** |
| Extended warranty beyond Y5 | A liability, not a footnote. See Terminal Value. |
| FX / commodity peg | USD-INR and lithium pegs are standard and dangerous. |
| Payment terms, delivery, validity | Validity is often 7 days. |

**Supplier prices are ex-works.** Client scope typically excludes freight, transit insurance, civil foundation, HT breaker, transformer-to-termination cabling, crane, and local install labour. Add **12% of supply cost** as the default capex adder and label it an estimate until real quotes land. Peer models put this at ₹10–15 L on a ₹87 L system; 12% is the calibrated midpoint. Every +5% on capex moves the lease rental ~₹0.13 L/month.

---

## Step 2: Assumptions — G2G Defaults

Required from the user (ask, do not assume):

| Parameter | Notes |
|---|---|
| Supplier quote | The document itself |
| Target equity IRR | G2G standard: **18% post-tax** |
| Debt:equity and rate | G2G standard: **70:30 @ 10.5%** |
| Contract tenure | **One.** Price the contracted term. Tenor and gearing belong on Sensitivity |
| Cover ratio required | Ask. 1.30x at 70% gearing is the working figure |
| Cycles/day | **Ask, then sensitise anyway.** Never accept a single number quietly. |
| DG-offset share of discharge | Decides the customer's ceiling. Get outage hours / fuel logs. |
| Solar surplus available | kWh/day, monsoon-adjusted annual average |
| Export regime | Curtailed / net-metered / banking / RESCO PPA |

Defaults (state them, let the user override):

| Parameter | Default | Why |
|---|---|---|
| Capex adder | 12% of supply | Client-scope items excluded from ex-works quotes |
| Installed cost sanity band | See below | A quote outside it needs explaining, in either direction |
| DoD | 90% | LFP usable window |
| Availability | 95% | Typical supplier guarantee; negotiate up |
| RTE | 86% | AC-to-AC incl. chiller aux load |
| Depreciation | **15% WDV** | Standalone BESS = plant & machinery |
| Tax | 25.17% | Sec 115BAA (22% + surcharge + cess), no MAT |
| O&M escalation | Per supplier schedule | Do not invent one |
| Insurance | 0.35% of capex p.a. | All-risk, lessor's scope |
| Debtor days | 30 | Monthly billing |
| Max debt tenure | **Contract term less a 2–3 year tail** | See "Debt tenor is set by the contract" below |
| Minimum cover ratio | **1.30x** at 70:30 | The constraint that usually binds. Make it an input and solve the price against it |
| Customer min saving | 20% | Ceiling = net value × (1 − this). Make it an input. It also caps any shared-savings share at 80% |

### Price against the constraint that binds, and ship one case

At 70% gearing on a battery the **cover ratio binds before the return threshold does**. Solving the price to the return and then reporting a DSCR shortfall, with two or three remedies beside it, is showing your working. Ram's instruction, December 2026: *"investors don't want us to provide unnecessary scenarios... they expect us to model something that will clear. If we say 1.3 is what DSCR is required for 70% gearing, then we should price for that. Avoid trying to do arithmetic gymnastics."*

So: put the required cover ratio in a single input cell, solve the price against it, and report the resulting project and equity returns as a pass or fail against the threshold. One priced case on the summary. Tenor, gearing and every other lever go on Sensitivity, where a lender expects them and where they do not interrupt the answer.

### Deriving the throughput fee instead of choosing it

Under a capacity lease the two legs want a principled split, because an arbitrary one becomes the whole negotiation. The throughput fee compensates one thing: the warranty life each discharged unit consumes.

```
₹/kWh throughput = capex × cell share ÷ warranty cycles ÷ usable kWh per cycle
```

Cells are the replaceable half of an LFP system at 45–55% of installed cost, and that range moves the answer very little. On a ₹95.84 L / 522 kWh system at 8,000 cycles it gives ₹1.34/kWh, about a tenth of revenue, leaving the capacity leg to carry the rest. You can show a customer the derivation, which you cannot do with a round number.

Expect the capacity rate to land well above the demand charge it replaces — ₹1,462/kW/month against ₹560/kVA at Site B. Do not fix that by loading the throughput leg, which trades ₹17 L of input credit for presentation. Present the capacity charge against the whole saving instead. If the customer insists on a per-kW comparison, the honest answer is that their ₹560/kVA buys demand supply while ours buys a dispatchable asset that also delivers the ToD saving.

### Installed cost — what the 2026 market says

Check the quote against the band for **that system's own size**, not the size of the order:

| System | Installed, ex-GST |
|---|---|
| 100–500 kWh | ₹25,000–40,000/kWh |
| 500 kWh – 2 MWh | ₹18,000–25,000/kWh |
| 2–10 MWh | ₹20,000–28,000/kWh |
| 10 MWh+, single system | ₹15,000–20,000/kWh |
| Grid-scale turnkey | ₹12,500–16,500/kWh |

LFP cells have fallen from about ₹12,000/kWh in 2022 to ₹6,000–7,500 now, so a quote anchored on older pricing is stale. A framework order across several sites saves 8–12% on racks, which is 4–6% of turnkey, because site works, switchgear and commissioning stay fixed per location: ten 2 MWh units do not buy at the 10 MWh+ rate.

**Cost scales with two things, so read the quote as two.** The energy component moves with MWh and the inverter with MW, and power conversion plus MV equipment is 12–18% of a 4-hour system. A 2-hour system therefore costs roughly 15% more per kWh than a 4-hour one. Price the duration choice rather than assuming it: more inverter buys more demand-charge saving and more grid-service headroom, and on a high demand charge it usually pays for itself.

### GST — structure the contract before pricing it

BESS equipment is 18% under HSN 8507 since GST 2.0 on 22 September 2025. There is no concessional solar rate for batteries. On a ₹40 Cr system that is ₹7.2 Cr, and whether it is recovered is worth more than most of what the pricing solve argues about.

**Do not bill per kWh discharged.** Supply of electrical energy is exempt, so a per-kWh bill risks reversal of the whole input credit under Section 17(2). An equipment lease, or an availability and peak-shaving service, is taxable and preserves it. Three further conditions, all of which need a CA's sign-off and none of which should be assumed:

- The entity owning the asset needs taxable output in the **same state GSTIN**. Credit does not pool across group companies or across states, so a standalone SPV can end up holding capital-goods credit for years with no cash refund available.
- Split the vendor invoice: containers and PCS are plant and machinery and are creditable; civil foundations, control rooms and permanent structures are a works contract and are barred under Section 17(5).
- Claiming the credit means capitalising net of GST. You cannot take both the credit and depreciation on the same tax.

### Depreciation — the 15% vs 40% question

Default to **15% WDV** (plant & machinery). The 40% "renewable energy device" rate is only defensible if the BESS is capitalised within an integrated solar-plus-storage asset, and it needs CA sign-off. It is worth roughly ₹0.13 L/month of pricing headroom — real money, but do not price it in on hope. Model it as a scenario, never as the base case.

---

## Step 3: Tenure Scenarios and Terminal Value

Terminal value is the **biggest single judgement call** in a BESS model and the number most likely to be challenged. Make every parameter an editable input, never a hardcode.

| | 5-year | 7-year | 10-year |
|---|---|---|---|
| Gross TV (% capex) | 25% | 15% | 7.5% |
| Post-Y5 extended warranty | **Netted off TV** — the buyer inherits it | Expensed p.a. from Y6 | Expensed p.a. Y6–10 |
| Debt tenure | 5 | 7 | 7 (Y8–10 deleveraged) |
| End SOH @ 1 cyc/day | ~93% | ~90% | ~86% |

Two rules learned the hard way:

1. **Amortise the post-Y5 warranty block evenly, don't lump it in Year 6.** Same NPV, much smoother DSCR, and lenders read DSCR year by year.
2. **Check the cycle budget.** At 2 cycles/day over 10 years you consume ~7,300 of an 8,000-cycle warranty life — 91%. Either cap cycles contractually or price augmentation capex. Flag it; do not let it pass silently.

**Terminal value and warranty treatment stay negotiable until they are contractually fixed.** Both are assumptions carrying real money — a 25% vs 15% TV moves the 5-year lease by roughly ₹0.25 L/month — and neither is settled by asserting a number in a spreadsheet. They are settled by a clause: a fixed-price customer buyout, a renewal option, a transferable extended warranty, a redeployment plan. Until such a clause exists, present them as open items, not as inputs that happen to have values. The moment the model treats them as fixed, the negotiation stops happening.

Solved prices **fall** as tenure lengthens (longer amortisation beats the lower terminal value). That is a sales lever for locking customers in longer — say so.

### Debt tenor is set by the contract, not by the battery

There is no trade-off in tenor. Lengthen it and the equity return and the cover ratio both improve, because the annual debt service falls. At Site B, holding the price fixed: 7 years gives 22.91% equity and 1.26x, 8 years gives 24.30% and 1.37x, 10 years gives 27.18% and 1.57x. If a longer tenor is available, take it.

What caps it is the **tail**. A lender wants the contracted cash flow to outlive the debt, so ten-year debt against a ten-year contract leaves nothing to cure from if anything slips. Two to three years of tail is conventional, which is where the "7 years on a battery" rule of thumb actually comes from. It is a lender's position, not a property of the asset.

Which points at the real lever. **The contract is usually too short for the battery.** At one cycle a day against an 8,000-cycle warranty there are roughly twenty years of cycles in the asset, and calendar life at about fifteen years is what ends it. A ten-year contract therefore under-uses the asset and forces the short tenor. At Site B, a fifteen-year contract with twelve-year debt prices at 59% of the customer's saving instead of 72% for the same return, and clears the cover ratio unaided. Arguing contract length is a far stronger position than arguing the share percentage, and it costs the customer nothing they are using. Before modelling it, source the two inputs the quote will not cover: O&M beyond the quoted schedule, and salvage at the longer horizon.

### Scenario Comparison is the source of truth for tenure-specific pricing

The live sheets follow the tenure toggle, but the *prices* are solver outputs — one solved pair per tenure, sitting static on Scenario Comparison. Toggling tenure without pasting the matching price into Assumptions leaves the model computing an IRR that is no longer 18%.

Treat this as governance, not a footnote: **any price quoted to anyone comes from Scenario Comparison, never from a live sheet whose price cell may be stale.** Recon check #1 and #2 exist to catch the mismatch — if they read CHECK after a tenure toggle, that is the model working correctly, not a bug.

---

## Step 4: The Customer Value Stack (regime-agnostic by construction)

Do not model export regimes. Model the **opportunity cost of a solar-surplus kWh** — the only number a regime actually changes. One dropdown, four values:

| Regime | Opportunity cost | Logic |
|---|---|---|
| Curtailed / export-blocked | ₹0 | Surplus is stranded; the battery rescues it free |
| Net metering | ~₹3.3 | Export credit forgone |
| Banking | ~₹3.5 | Banked value forgone |
| RESCO PPA (Kaamyabi-owned solar) | = the solar tariff | The customer pays for those units anyway |

**Charging waterfall:** solar surplus fills first (cheaper lane), off-peak grid tops up to reach the target cycles. Charging energy = discharge ÷ RTE — which is precisely why the RTE guarantee is a commercial issue, not a technical footnote.

**Take solar surplus as a direct input (kWh/day, monsoon-adjusted).** Do not derive it from nameplate differences: a 530 kWp DC array against 400 kW demand does not yield 130 kW of surplus, because AC output peaks at ~75–85% of DC rating and the surplus is a bell-shaped sliver over a few midday hours. Nameplate arithmetic overstates it badly.

**Discharge value has four parts, not two. Demand charges are usually the largest and are the easiest to leave out, because they have nothing to do with how many kWh move.**

| Stream | How it is earned | Typical size |
|---|---|---|
| Demand charge reduction | Clipping billed kVA. Bills on the month's highest demand, so a brief spike sets the whole charge | ₹350–650/kVA/month. **30–70% of an industrial bill** |
| Diesel displacement | Every unit shifted off the genset | The largest per-unit saving, and what separates a 2.5–3.5 year payback from a 4.0–5.5 one |
| ToD arbitrage | Peak rate displaced, less the cost of putting the energy in | Narrow unless charged from solar surplus |
| Solar-surplus shifting | Export credit forgone against the peak rate avoided | The widest spread of the four |

Size the demand-charge saving off the **inverter rating**, not the MWh: it is a power service. A published Maharashtra case clips about 38% of inverter rating off billed demand, and 40–50% is a defensible planning range. Ask for twelve months of billed MD before trusting any of it.

Two constraints bind that range, and both were found by building Site B. Neither is in any vendor case study.

**Cap the clip at the power the battery sustains, not at the inverter.** Maximum demand is billed on a 15 or 30 minute block. Across that block the battery can only deliver what its daily energy budget allows while still meeting the discharge duty — `usable kWh ÷ discharge hours` — which on a 2-hour-rated system is well under the PCS rating. At Site B the inverter is 250 kW and 50% of it is 125 kW, but 446 usable kWh over a four-hour evening window sustains only 112 kW, so the clip is 112 kVA and the stream is ₹7.50 L, not ₹8.40 L. A deeper clip is available if the host accepts a shorter discharge window: price that as a design choice, never as free value.

**Test whether the billed peak actually falls in the discharge window.** An evening battery does nothing for a site whose maximum demand is set at midday, and plenty of institutional and commercial loads peak in solar hours. Make the coincidence an explicit input — the share of months in which billed demand falls inside the discharge window — and sensitise it; halving it halves the largest stream. On a solar-plus-storage site the array is usually what makes the assumption hold: Site B averages 165 kW in solar hours against 129 kW in the evening, so without the 530 kWp array its peak would be set at midday, and with the array net grid demand in solar hours collapses and the billed peak migrates to the evening where the battery sits. State that dependency rather than assuming coincidence of 1.0, and settle it with twelve months of interval data.

Demand charges and ToD are not double counting. One discharge reduces two separate line items on an Indian HT bill — the energy charge on the kWh moved and the demand charge on the kVA recorded — and both are real. What *is* double counting is claiming a clip larger than the discharge that earns the ToD saving.

**Diesel is priced off the bulk rate, not the retail pump price.** Industrial and commercial users are barred from buying at retail outlets, and bulk diesel is crude-linked: it ran about ₹87.67/litre in early 2026 and ₹134.50 by mid-year, against a retail pump price near ₹95. At 0.25–0.30 litres/kWh that is **₹34/kWh of generator energy, not ₹25**. Net it of the energy that refills the battery — a published case study booked the gross fuel cost and reported a 23-month payback that is 29 months on the net.

Get the genset's rating and its annual hours from an hour meter. The tiers are far apart and they decide the deal: urban commercial sites run 60–150 hours a year, industrial estates 750–1,200, weak-grid sites 1,500–2,500.

```
Ceiling = (blended avoided cost − blended charging cost) × (1 − customer min saving)
Corridor = Ceiling − Floor
```

If G2G also owns the solar, add an **internal memo** section: every charging electron is solar-PPA revenue *and* the discharged electron is storage revenue. Two streams on the same electron gives room to concede on storage price and recover on solar volume. Mark it internal — do not show it to the customer.

### Physical Feasibility — check before pricing anything

Annual-energy arithmetic will happily produce a cycle count that no real site can deliver. A model that offsets 386,565 kWh/year looks fine on a spreadsheet and is impossible if the battery can only move 446 kWh in a day. **Run these checks before the pricing solve, not after.**

**0. The cycle budget.** Every duty draws on the same battery. Peak shaving, diesel displacement and any state of charge held back for backup all consume the same cycles and the same stored energy — add one and you take from another. Published analyses routinely stack all three at full value; do not. If the deal promises backup, reserve the charge for it and cut the arbitrage depth proportionately, or say plainly that the battery is empty when the outage comes.

Check the total against the warranty, not just against the physics. A performance warranty holding 70% state of health is written at **one cycle a day and 4,500–6,000 cycles**. Two a day exhausts it inside the asset's life and brings forward an augmentation — adding cells to restore the original usable energy — that no quote includes and most models omit.

**1. The one-charging-window rule.** With solar-only charging, there is one sun per day, therefore one charging window, therefore:

```
cycles/day ≤ 1.0
```

The only exception is genuine discharge demand *inside* the charging window (e.g. a daytime DG-offset load), which permits an intra-window cycle. If every discharge window sits after the solar window — evening peak, overnight — the cap is hard. Sites with economic off-peak grid charging escape this: a second, separate charging window exists. Sites where off-peak *is* solar hours do not.

**2. Test whether grid top-up is economic before assuming >1 cycle.**

```
grid charging cost to deliver 1 kWh = off-peak rate ÷ RTE
```

Viable only if that sits well below the blended avoided rate. At Site A: ₹5.48 ÷ 0.86 = ₹6.37 against ₹18.65 — viable, so 1.5–2 cycles is reachable. At Site B: ₹13.93 ÷ 0.86 = ₹16.20 against ₹17.85 — a ₹1.65 spread, dead. **This single test decides whether the cycles lever exists at a site.** Do not carry the Site A sensitivity conclusion ("corridor opens at 1.5–2 cycles") to a site that cannot physically reach 1.5 cycles.

**3. Nameplate sizing check.**

```
required nameplate  ≥  daily discharge kWh ÷ (DoD × availability)
```

At G2G defaults (90% × 95% = 0.855), a battery delivers 85.5% of nameplate per fill. A site needing 1,059 kWh/day therefore needs ~1,240 kWh nameplate, not 522. Run this the moment a load profile arrives, and state the required size — sizing is usually the real question, and pricing a wrongly-sized unit wastes the analysis.

**4. PCS power checks** — energy can fit while power does not:

```
charge power    = charging kWh/day ÷ charging window hours   ≤ PCS kW
discharge power = discharge kWh/day ÷ discharge window hours ≤ PCS kW
```

Averages understate the peak: solar surplus is a bell curve, so midday can clip the PCS while the tails contribute little. Flag it as needing the hourly profile — annual totals cannot answer it.

**5. The demand clip against sustained power.**

```
demand clipped  ≤  usable kWh ÷ discharge window hours
```

A clip above the sustained discharge power is energy the battery does not have. Put this check in the sheet rather than trusting the planning range.

**Where these live:** on the Value Stack sheet with the deal verdict, **not** in the Summary reconciliation block. A physically infeasible configuration is not a broken model — it is a correct model reporting a real constraint. Same separation as the corridor.

### ToD inputs (Maharashtra / MSEDCL)

Verify against the current MERC order and, better, the customer's actual bill. Under MERC's order in Case No. 75 of 2025 dated 25 March 2026, for FY 2026-27 HT I(A):

| Window | Hours | Rate |
|---|---|---|
| Night / normal | 00:00–09:00 | ₹8.44/kVAh |
| Solar | 09:00–17:00 | −15% Apr–Sep, −25% Oct–Mar |
| Peak | 17:00–24:00 | +25%, so ₹10.55 |

Demand charge ₹650/kVA/month, plus ₹0.81/kVAh of wheeling at HT. Base energy charge is category-specific; never guess it.

**That order removed the midnight-to-06:00 night rebate.** The consequence is commercial, not cosmetic: charging overnight now costs the full ₹8.44 to deliver ₹10.55, a spread of about ₹1.28/kWh after round-trip loss, against roughly ₹7.73 charging from the host's own surplus. Grid-charged arbitrage does not pay in Maharashtra, and since the only rebated window is the solar window, there is no second charging window either. Two-peak states — Tamil Nadu, Karnataka and Gujarat — have the windows but not a night rebate worth charging on.

For net metering, the opportunity cost of a surplus unit is the MERC generic rooftop settlement rate, **₹2.82/kWh for FY 2026-27**, not a remembered ₹3.3.

---

## Step 5: Build the Workbook

Run `references/bess_builder.py` — it carries the working engine (bisection IRR solver, tenure logic, value stack) and the 9-sheet writer. Adapt the `BASE` dict to the deal; the structure holds.

**Then always recalculate.** openpyxl writes formulas but never evaluates them: until something calculates the file, every formula cell is empty and any `#REF!` / `#NUM!` / `#NAME?` bug stays invisible. Never quote a number from an unrecalculated workbook.

```bash
python3 references/bess_builder.py
python3 references/recalc.py <output.xlsx> 120
```

`recalc.py` is bundled and self-contained — it works in the Claude.ai/Cowork sandbox, and in Claude Code on Windows, macOS and Linux, finding LibreOffice wherever it lives. Exit codes: `0` clean, `1` formula errors found (locations printed), `2` could not recalculate — **values not verified, do not trust them**.

Two traps it handles, both of which will otherwise waste an hour:
- A killed or timed-out LibreOffice leaves a `.~lock.<file>#` beside the workbook. Every later headless run then blocks on it silently until timeout — including runs of entirely different scripts. It looks exactly like LibreOffice is broken. `recalc.py` clears stale locks first.
- The sandbox blocks AF_UNIX sockets and needs an LD_PRELOAD shim; a normal laptop does not. `recalc.py` detects which environment it is in.

After recalculating, **read back the Summary reconciliation checks** — all six must read OK before the model goes anywhere.

**Sheet order:** Summary → Value Stack → Assumptions → Debt Schedule → Lease Model → PPA Model → Scenario Comparison → Sensitivity → Negotiation Points.

**Colour convention (consistent with solar-model):**
- Blue = input
- Black = live formula
- Green = cross-sheet link
- **Purple = static Python-solved** (sensitivity grids, scenario prices)
- Yellow fill = key lever or solved price

**Live where possible, static only where a solver is unavoidable.** Everything downstream of an input must recalculate. Tenure is a master toggle: set 5, 7 or 10 on Assumptions and every sheet follows, with years beyond tenure masked to zero by an explicit flag row.

**Sensitivity tables that earn their place:**
- T1: PPA tariff — cycles/day × terminal value %
- T2: Lease rental — capex adder × terminal value %
- T3: Depreciation (15/40%) and interest rate scenarios
- Corridor vs cycles (floor static, ceiling live) — the one that decides the deal

---

## Step 6: Reconciliation Checks — Non-Negotiable

Put these on the Summary sheet as live formulas reading OK / CHECK. They have caught real bugs:

1. Lease IRR = target (within 5bps)
2. PPA IRR = target
3. Debt fully amortised by end of debt tenure
4. **No cash flows beyond tenure** (lease and PPA separately)
5. Charging waterfall balances (solar + grid = required)
6. Σ principal = debt drawn

### Bug patterns to watch — every one of these has bitten

- **Working-capital delta beyond tenure double-counts the debtor release.** In Year 6 of a 5-year deal, `debtors(6) − debtors(5)` is negative, and a cash-flow row that subtracts it hands back the Year-5 debtors a second time. Symptom: IRR reads ~19.2% instead of 18.0%. Fix: multiply the WC delta by the tenure flag. Check #4 catches this.
- **Note text starting with `=` or `@` is parsed by Excel as a formula** and returns #N/A. Reword the note.
- **CUMIPMT / CUMPRINC throw #NUM! when debt = 0** or the period exceeds the loan term. Gate with `IF(year <= debt_tenure, ..., 0)`.
- **Cross-sheet references break on sheet names containing spaces** unless quoted: `'Debt Schedule'!C6`.
- **Hardcoded values that don't move when assumptions change** — the failure mode of every model built by pasting a chat answer into Excel.
- **Project IRR computed on a levered tax base overstates it.** Deducting interest for tax and then adding interest back to the cash flow leaves the debt tax shield inside an unlevered return. Run two tax blocks: an unlevered one with no interest deducted, which feeds the project IRR, and a levered one which feeds the equity IRR and the cash tax. Each needs its own loss carry-forward pool. At Site B the single-block version read 21.84% against a correct 20.96%, and it is the number that has to be comparable with the platform's Line Returns sheet.
- **CUMIPMT and CUMPRINC must be gated with `IF`, not multiplied by a flag.** Multiplying by a tenure flag still evaluates the function, which errors past the loan term; `IF(year <= tenor, CUMIPMT(...), 0)` does not.
- **Equity cash flow must subtract principal only.** Profit after tax has already had interest deducted, so `PAT + depreciation − (interest + principal)` charges the interest to equity twice. The correct line is `PAT + depreciation − principal`. Keep a separate debt-service row, interest plus principal, for the cover ratio and use it nowhere else. The symptom is an equity return *below* the project return, which should be impossible when the asset out-earns the post-tax cost of debt: at Site B it read 12.53% against a correct 22.91%. If you find yourself explaining why leverage is destroying value, check this row before writing the explanation.
- **Unreferenced constants, including ones wearing a reference.** `=MWH*0+8000` is a hardcode that survives a scan for bare numbers. Every constant belongs on the sources sheet with its document and locator. Worth a validator that fails the build on any numeric literal outside that sheet which is not explicitly marked as solver output.

### A validator you wrote reproduces the concepts you have wrong

An independent recomputation catches transcription errors, broken ranges and stale references. It cannot catch a concept you have wrong, because you will write it the same way twice. The equity double-count above passed a 94-figure independent check. What caught it was a question about why the debt tenor was seven years. Treat a result that contradicts theory as a bug to find rather than a finding to explain, and when someone asks why a number looks odd, re-derive it before answering.

### Report the verdict against the bar it is measured on

A deal can clear one threshold and miss another, and saying only the harsher one is advocacy. Site B priced per kWh at the host's ceiling returns 17.25% unlevered — above the platform's 15% project threshold, below the 18% equity target the proposal was solved to. Both belong in the summary, named. The case for a share-of-saving structure there rests on the tax treatment and on reaching the demand charge at all, not on the per-kWh structure being impossible.

---

## Integrity Checks vs the Deal Verdict — Keep Them Apart

The six checks above answer one question: **does the model compute correctly?** The corridor on Value Stack answers a different one: **does the deal exist?**

Never merge them into a single OK/CHECK list. If "customer ceiling above floor" sits among the integrity checks, a negative corridor reads as a bug — and the instinctive response to a bug is to adjust assumptions until it turns green. That is precisely how a model gets talked into a deal that does not work.

A model that correctly reports the deal is underwater is a **working model, not a failing one.** Recon checks live on Summary; the deal verdict lives on Value Stack. Report both, and never let the second one be confused for a defect in the first.

---

## Rebuild Protocol

For a model that has drifted, broken, or been edited by someone else — do not patch cell by cell. Recast in this order, because each step depends on the one before:

1. **Recast formulas from Assumptions forward** — through Debt Schedule, then depreciation and tax, then the operating sheets. Every value downstream of an input must be a formula, not a pasted number.
2. **Re-link lease and PPA prices to the tenure toggle** — and confirm the price cells hold the solved pair for the *selected* tenure.
3. **Recompute the scenario grids** for 5, 7 and 10 years by re-running the solver. Static grids go stale the moment any assumption moves; a stale grid is worse than no grid because it looks authoritative.
4. **Recalculate the workbook and validate** — all six recon checks OK, both IRRs at target, DSCR sane. If a check reads CHECK, stop and find out why. Do not proceed.
5. **Preserve the Negotiation Points tab**, with every ask still tied to the model input it protects. This tab is the first thing lost in a rebuild and the last thing anyone remembers to restore.

A rebuild that skips step 4 is not a rebuild — it is a new set of unverified numbers wearing the old model's name.

---

## Step 7: Negotiation Points Sheet

Every ask must name the model input it protects. Supplier quotes are systematically incomplete in the same places:

| Clause | Typical supplier position | Benchmark | Model input protected |
|---|---|---|---|
| RTE guarantee | Absent | 85–88% AC-to-AC at PCC, incl. aux load | RTE → customer charging cost |
| Uptime / restoration | 95%, 96h restoration | 96–98%, 48h for C&I | Availability → revenue |
| FX / lithium peg | Repriced at PO date, 7-day validity | Fixed INR or ±2.5% cap | Supply cost |
| O&M schedule | Ambiguous per-year vs lump-sum | 2.0–3.5% of capex p.a. | O&M rows (~₹0.14 L/month) |
| Post-Y5 warranty | Opt-in within 3 months | 6–12 month window | Terminal value / Y6+ opex |
| Payment terms | 30% on PO, small PBG | Retention or PBG to PR test | Construction risk |
| Client scope | Freight, civil, HT, cabling excluded | Turnkey or shared | Capex adder |

---

## Step 8: The Chat Summary

Lead with the priced case. Then the three expressions of it. Then the one or two inputs that would move it. Where the corridor is negative, say that first instead, because then there is no case to lead with.

```
Priced to a 1.30x cover ratio at 70% gearing: ₹21.75 L a year, 15.67% project IRR,
24.45% to equity. Clears the 15% platform threshold.

The host keeps ₹8.42 L, 27.9% of their saving, against a 20% minimum.

The same revenue, billed three ways:
  capacity lease   ₹1,462/kW/month on 112 kW reserved, plus ₹1.34/kWh
  shared savings   72.1% of the verified saving
  storage PPA      ₹13.44/kWh against a ceiling of ₹14.28

Two inputs carry the result and neither is in the quote: the demand charge on the
bill, and whether the billed peak falls in the discharge window. Twelve months of
electricity bills settle both.
```

No alternative tenors, no remedies for a constraint you chose not to price against, no running commentary on what you considered. Those belong on Sensitivity if they belong anywhere.

Close with the standard disclaimer: for discussion; tax treatment, Ind AS 116 lease classification, and lender terms need professional review.

---

## File Naming

`ProjectName_BESS_PricingModel_vX.Y.xlsx` — no spaces, increment versions, never overwrite.