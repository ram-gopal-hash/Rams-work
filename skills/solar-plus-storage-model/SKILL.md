---
name: solar-plus-storage-model
description: >
  Price a greenfield solar-plus-storage deal for G2G Kaamyabi where BOTH assets are designed
  together in one legal entity: a solar array and a battery, each with its own customer tariff
  (solar Rs/kWh on solar consumed live, storage Rs/kWh on discharge), each solved to 18% post-tax
  equity IRR, then consolidated with pooled entity tax. Builds a 13-sheet Excel workbook (entity
  spine, per-leg P&L, value stack, sizing, scenarios, sensitivity, feasibility). Use when Ram
  mentions solar plus storage, solar and battery, an integrated or bundled solar-storage deal, or
  a greenfield site needing both, and casual phrasing too: 'design a solar and battery system'.
  Covers the solar-to-battery transfer price, standalone-floor-vs-entity consolidation, the
  solar-carries-battery cross-subsidy, array sizing, feasibility checks and a multi-cycle domain
  guard. For solar only use solar-model; storage on existing solar use bess-model; a portfolio
  use solar-holdco-model.
---

# Integrated Solar-plus-Storage Model — G2G Kaamyabi Format

_v1.0 — greenfield deals where G2G designs the array and the battery together as one entity._

Third tool in the pricing suite. Three tools, three market situations:

| Deal shape | Tool |
|---|---|
| Customer wants only solar | `solar-model` |
| Customer already has solar, wants storage bolted on | `bess-model` |
| Greenfield, we design both | **this skill** |

## What This Skill Does

Prices a greenfield deal with one legal entity and two assets. Each asset gets its own customer tariff, and each tariff solves to its own 18% post-tax equity IRR:

- **Solar tariff** — Rs/kWh on solar consumed live in the daytime (direct offset).
- **Storage tariff** — Rs/kWh on energy discharged from the battery in the evening.

The entity then consolidates and applies actual tax with pooled IT losses and MAT. Two deliverables, always:

1. The `.xlsx` workbook — live formulas throughout; static Python-solved grids only where a solver is genuinely unavoidable (the tariff solve, the sizing/scenario/sensitivity sweeps).
2. A chat summary — solved solar tariff | solved storage tariff | combined corridor | the cross-subsidy split | whether the deal exists.

## Step 0: Architecture First — Do Not Build Yet

Ram wants the design agreed before any code runs. Propose the structure — capex build-up per leg, two loans, tenure and terminal value, transfer-price mechanism, value-stack basis, sizing approach — and get agreement. Then build. Skipping this produces a model that gets rebuilt anyway.

## The Transfer-Price Insight (what makes the integrated model different)

The battery charges from the solar array's daytime surplus. That surplus is not free — it has an opportunity cost, because every kWh diverted into the battery is a kWh not exported to the grid at the feed-in rate. So an **internal transfer price** moves energy from the solar leg to the battery leg:

```
transfer price = MAX(production cost, opportunity cost)
```

- **Production cost** — the levelised cost of generating that solar kWh.
- **Opportunity cost** — the export/feed-in value foregone, which is regime-driven.

It is **revenue to the solar leg and cost to the battery leg**, and at consolidation the two are the same number with opposite signs, so it **nets to exactly zero at the entity**. It is not a customer tariff and the customer never sees it.

Why carry it at all: so each leg's standalone 18% floor is honest. Charge the battery for its fuel and its floor is real; leave the fuel free and the storage tariff comes out artificially cheap. The mirror matters too — the cost is deducted from the battery **and** credited to the solar leg, so solar's own tariff comes out a little lower (it has a second revenue stream) and storage's comes out higher. The transfer price is the dial that splits bundle value between the legs.

**Not double-charging the customer.** Follow one solar electron: consumed live it is billed once as solar; charged into the battery it is billed once as storage on the way out; never both. Charging units are internal and never appear on the customer invoice.

## Standalone Floor vs Entity Consolidation

Each leg **solves to 18% on its own standalone tax** — that is the floor, the minimum tariff for that leg alone. The entity then applies actual tax with pooled IT losses and MAT. The leg solves use **normal tax with loss carry-forward, no MAT**; the entity applies MAT on top.

The consequence, and it is counter-intuitive, so state it plainly:

- Because the entity pays MAT that the leg solves did not assume, **entity tax is higher than the sum of the leg-solve taxes**, which pulls the blended IRR **just below** 18% (17.83% in the base example). This is a **MAT drag**, not an error.
- The **tax synergy of bundling is essentially nil** on a like-for-like basis. Measured properly — each leg taxed alone WITH its own loss carry-forward AND MAT (130.1 in the example) versus the entity (129.5) — bundling saves about 0.6, i.e. nothing. Loss-pooling defers normal tax but entity MAT offsets it.

**Do not report the naive synergy.** An earlier build measured standalone tax with no carry-forward and no MAT (162.4), which produced a fictitious +32.8 synergy. That basis is wrong: it throws away the loss carry-forward a real standalone company would use, and ignores MAT. The engine now computes the like-for-like basis (each leg with its own c/f and MAT) in `consolidate`. If you touch the tax logic, keep the standalone measure on the same basis as the entity, or the synergy lies.

## The Cross-Subsidy — Keep It Visible

On the base numbers the **bundle works but the battery alone does not**. Combined corridor is positive (about +Rs20 L/yr), but it splits into solar +Rs26 L and **storage −Rs6 L**. The solar leg carries the battery. This is deliberate and it must stay legible on the Summary and Value Stack — never let a negative storage corridor hide inside a positive blend. Whether to run a loss-making storage leg to win the bundle is a commercial decision for Ram to make consciously, not a number to bury.

The storage leg is underwater because the solar it consumes has a high alternative value (export at the feed-in rate). The floor has to beat foregone export, survive the round-trip loss, and still fund 18%. Where the surplus would otherwise be curtailed (regime 1, export value zero), the transfer price drops to production cost and the storage floor falls sharply — see Sensitivity grid B. So "storage is underwater" really means "storage is underwater when the solar it eats could have been sold."

## Assumptions — Defaults and the Colour Convention

Key defaults (all on the Assumptions sheet, all overridable):

- Solar: 40% IT depreciation, 20% book (for MAT), 12-yr loan, generation as kWh/kWp/yr with a degradation curve.
- Battery: **40% WDV depreciation** on an integrated-capitalisation basis — **needs CA sign-off**; at 15% the storage floor rises materially. Tenure 5/7/10 yr, loan capped at the shorter of loan tenor and exit year. Salvage credited at exit.
- Round-trip efficiency, DoD, availability, cycle life, fade-over-life drive discharge.
- **Regime is an operator input, never hardcoded and never search-populated** (search results rot). Four regimes: 1 curtailed (Rs0), 2 net-meter, 3 banking, 4 RESCO-internal. Export/feed-in rate is entered by the operator from the customer's bill or SERC order and flagged `[VERIFY]`.

**Cell shading shows what may change:** input = pale blue (type here); headline levers = pale blue with a bordered accent; computed = grey (do not edit, they recompute); solved output = lavender (rebuild to refresh). A legend sits at the foot of Assumptions. Editability is the shading, not a font colour. The solved tariffs and production cost are outputs, not inputs.

## Cycles Are Capped at 1.0 — and the Domain Guard

The battery charges only from the single daytime solar window, so it turns over **at most once a day**. `cyc = 1.0` is a hardcoded premise in `batt_discharge`, not a lever — the transfer-price netting and surplus-cap logic depend on it. Do not promote it to an input in v1.0.

The **domain guard** on the Feasibility sheet enforces this. It takes a "Required cycles/day (customer duty)" input `[VERIFY from load profile]`. If the duty needs **more than one cycle a day**, a second cycle has no solar source, so the model does not apply:

- The Feasibility "Domain verdict" flips to **OUT OF DOMAIN**.
- Summary and Value Stack deal status show "OUT OF DOMAIN — multi-cycle bundled deal, use bess-model + solar-model pending v2".
- The blended IRR and combined corridor are **suppressed** (the underlying formulas keep computing; only the reader-facing figures are replaced with a pointer to the deal status).

A single cycle the surplus cannot fully fill is a PARTIAL fill (Check 1), not out of domain — the battery just under-uses and the deal still prices. The guard fires only on multi-cycle duty.

## Physical Feasibility — Four Checks (verdict side)

On the Feasibility sheet, kept OFF the Summary reconciliation block (see integrity-vs-verdict below):

1. **One charging window** — can one daytime window fully charge a cycle? OK if solar surplus ≥ full-cycle charge need; PARTIAL if surplus-limited.
2. **Sizing band** — surplus / charge-need ratio near 1.0–2.0. UNDER = battery starved; OVER = extra array just exports cheaply.
3. **Grid economics** — storage tariff floor vs the peak grid tariff it displaces. UNDERWATER is the expected result here (the cross-subsidy).
4. **PCS power** — usable discharge per cycle ÷ the **discharge** window (evening peak, `[VERIFY]`) must be ≤ installed PCS kW. Charging-side timing does not enter this test.

## Sizing — the Optimum Logic

The combined corridor peaks in a band (about 465–530 kWp in the base example). **Below** it the battery is starved of charging surplus; **above** it the extra array just exports at the feed-in rate and dilutes the solar corridor. Array size is an operator input on Assumptions (kWp). The Sizing Helper sweeps candidate sizes: energy rows are live formulas of each candidate; the tariff-floor and corridor rows re-solve to 18% per size and are **static — rebuild to refresh** (an IRR-target solve has no closed-form Excel formula). A full hourly optimiser is a later tool.

## Build the Workbook — 13 Sheets

`build_ss.py` builds from `engine_ss.py`. Order: Summary, Consolidation, Value Stack, Assumptions, Sizing Helper, Solar Debt, Battery Debt, Solar Model, Battery Model, Scenario Comparison, Sensitivity, Feasibility, Negotiation Points.

- **Consolidation** is the 25-yr entity spine: solar to 25, battery to exit, transfer nets to zero, pooled IT losses, MAT with book-loss carry-forward. Blended IRR at the foot.
- **Solar Model / Battery Model** are standalone per-leg P&Ls that each read 18% at the solved tariff — energy linked from Consolidation, debt from the two debt sheets, standalone tax and IRR computed on-sheet.
- **Scenario Comparison** (tenure × depreciation) is the governance source of truth for tenure pricing — static, Python-solved. Hold salvage and warranty as negotiable-until-fixed; do not invent tenure-specific residuals.
- **Colour convention:** blue = input, black = formula, green = link, purple = solved/static; input shading as above.

**Build order dependency:** the Assumptions row map `A{}` is built first; Summary is inserted at index 0 but its reconciliation formulas are written AFTER Consolidation (they reference the `C{}` map); the Summary live links and domain gate are wired at the very end (after all sheets exist, referencing `V{}`, `C{}`, the leg sheets and Feasibility). If you reorder sheets, preserve this build-order dependency or the cross-refs break.

## Reconciliation Checks — Non-Negotiable (six, on Summary)

Transfer nets to zero; energy balance (direct + charge + export = generation) Y1; blended IRR computed; solar loan amortised by tenor; battery cash stops after exit; **load split ties to annual total** (the daytime/peak/shoulder/night split must sum to annual consumption). All read OK/CHECK live.

### Bug patterns to watch — every one of these has bitten

1. **Self-referential prior-column formulas.** In a year-columns layout where the current column is `4+i`, the previous column is `get_column_letter(2+y)`, NOT `3+y` (which self-references). Hit in generation and every WDV/loss chain.
2. **WDV opening references the previous column's CLOSING row.** Pattern is opening(r)/dep(r+1)/closing(r+2); prev-year opening = prev-col closing = `{r+2}`. Getting this wrong makes book depreciation follow the IT rate and throws blended IRR to 14%.
3. **MAT needs book-loss carry-forward.** Early heavy 20% book depreciation on both assets creates book losses that must carry forward to offset later book profit. Without the b/f chain, MAT is charged too early and blended reads ~17.1% instead of 17.83%. Chain: book PBT → book loss b/f → book taxable → book loss c/f → MAT.
4. **Note text starting with `=` or `@`** parses as a formula (#N/A). Reword.
5. **Stale LibreOffice `.~lock` files** silently block recalc — `recalc.py` clears them.
6. **Standalone-tax basis for the synergy.** Measure standalone legs on the SAME basis as the entity (c/f + MAT), or the synergy reads a fictitious positive number. See "Standalone Floor vs Entity Consolidation".

## Integrity Checks vs the Deal Verdict — Keep Them Apart

Summary reconciliation confirms the model **computes correctly**. Feasibility (and the corridor sign, and the domain guard) judge whether the **deal exists**. A correctly-reported negative storage corridor is a working model, not a bug. Never move a red verdict green by tweaking an assumption — decide the deal on its merits. "Customer ceiling above floor" is a verdict output, never a model-integrity check.

## Metering and M&V — how the billing is actually kept honest

The customer's generation meter and the DISCOM meter cannot see the direct-vs-charge-vs-discharge split (the flows mix on the AC bus first). So **meter the battery**: a dedicated bidirectional revenue-grade meter at the PCS AC terminals gives charge-in and discharge-out separately. Four nodes total — solar generation, battery (bidirectional), point-of-common-coupling (with your own check meter, never bill off the DISCOM meter alone), and optionally the load incomer to close the balance. Use 15-minute ToD interval data, reconciled block by block, not monthly totals. Bill off the revenue meter, not the BMS/PCS telemetry (operational, not billing-grade); reconcile the two. Write the M&V methodology and a **solar-only charging** clause into the PPA — the whole cost basis assumes the battery never charges from the grid, so the EMS must enforce it and the meters must prove it (grid import ≈ zero during charging blocks). The battery meter also yields actual round-trip efficiency block by block — the live check against the RTE guarantee.

## Rebuild Protocol

1. Confirm the spine builds clean before adding anything: `python3 build_ss.py` then `python3 recalc.py <out.xlsx> 240` — expect status success, 0 errors.
2. Cross-check the engine: `python3 engine_ss.py` — expect solar 5.75, storage 17.99, blended 0.1783, corridor 20.0.
3. Change one thing, rebuild, recalc, verify the recon checks still read OK and the leg IRRs still read 18%.
4. Tariffs stay at their solved values on a toggle — **rebuild to re-solve**. This is the accepted house pattern.
5. LibreOffice cold-start can time out on the first recalc and leave a stale `.~lock`; clear it and re-run.

## Negotiation Points

Supplier and EPC asks, each tied to the model input it protects: RTE guarantee (charging need), SOH warranty and restoration SLA (discharge and availability), FX cap on cells and price validity (battery capex), O&M scope split (battery P&L), salvage/buy-back (terminal value), solar generation guarantee with PR backstop (solar revenue), module/inverter warranties and degradation cap (long-tail generation), export regime and feed-in rate confirmed in writing (transfer price and export revenue), sanctioned load and MD terms (value stack).

## The Chat Summary

Lead with: solved solar tariff | solved storage tariff | combined corridor | the split (solar +X, storage −Y) | deal status. Then the sizing optimum, the depreciation and MAT caveats, and the field data that decides viability. Always disclaim: for discussion, needs professional review (tax including MAT and 40% depreciation defensibility, Ind AS 116, lender terms).

## File Naming

`ProjectName_DocType_vX.Y`, no spaces, increment versions, never overwrite. Workbook default: `<Project>_SolarStorage_Model_v1.0.xlsx`.

## Parked for v2 (do not build in v1.0)

- **Multi-cycle bundled engine** — `cyc` promoted to a parameter with a two-source charging waterfall (cycle one from solar surplus at transfer price and internal netting; cycles two-plus from off-peak grid or DG as a real cost stream at an entered tariff), discharge split by source, PCS as a binding constraint, degradation re-cut for higher cycling. The v1.0 domain guard routes these deals out.
- **Storage-lease option** — fixed rental solved to 18% instead of a per-kWh tariff, ceiling pitched against the full avoided-cost stack, Ind AS 116 / GST characterisation flagged for the CA. Port the mechanics from `bess-model`, which already prices both a lease and a PPA.
- **Battery replacement toggle** — a second pack at exit, model continues to 25 to match solar; salvage is the v1.0 base case.
- **Load-profile-to-surplus tool** — derive surplus from an 8760 profile instead of taking it as an input.
- **Synergy line already corrected in v1.0** — standalone on the like-for-like c/f + MAT basis; kept here so it is not "re-fixed" back to the naive basis.
