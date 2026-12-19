---
name: solar-acqui
description: Price an operating solar asset for acquisition. Solves for what to pay at a return threshold rather than reporting the return at an asking price, and separates what the asset is worth as it runs from what it is worth in Kaamyabi's hands.
---

# Pricing a solar acquisition

A greenfield model fixes capex and solves for return. An acquisition poses the
opposite question, so this one fixes the return and solves for price.

## The four prices

Only the first two are numbers you would say out loud.

| Price | What it is | What it is for |
|---|---|---|
| **Standalone** | What the asset is worth as the seller runs it | The anchor: the price that needs no faith |
| **Probability-weighted** | Standalone plus the improvement we can expect to keep | The offer, and the walk-away |
| **In-our-hands** | Every lever at full effect | A ceiling. Never an opening offer |
| The ask | What the seller wants | The thing being tested |

Pay **below** the standalone price and we earn more than the hurdle on the asset
alone. Pay **above** it and we are spending improvement value before we have
created it. The walk-away is not the anchor but the weighted price: past that we
are backing the levers at better odds than we assigned them.

Everything between standalone and in-our-hands is **work we have not yet done.**
A seller asking above standalone is asking to be paid for our labour, and the
negotiation is entirely about how much of that transfers. The model states it as
a line: *ask less standalone*.

## The levers

Four, each an input on the Improvements sheet carrying what it changes, whether
we can evidence it today, and the chance it lands:

- **Offtake** — contracting merchant output. Usually the largest, and the only
  one that is distinctly ours rather than available to any financial buyer
- **Yield** — lifting generation through O&M, cleaning and availability. Set as
  a target CUF on the DC base, not as a units figure, so it is measured the same
  way the platform measures itself
- **Operating cost** — in-house at portfolio scale
- **Cost of acquisition debt** — the rate we fund the purchase at. Where the
  seller sells debt free, nothing is being refinanced and both rates are ours

Costs to achieve are stated for judgement and are **not** deducted, so every
improved price is before the cost of getting there. Say so when quoting one.

**Levers that depend on each other carry the product of the two chances.** A
contracted asset funds cheaper than a merchant one, so the debt lever only exists
once the offtake lever lands. Weighting those independently credits a rate we
cannot obtain. Set `depends` on the lever and the Improvements sheet shows both
the standalone chance and the effective one.

## Provenance: one sheet types a number, and nothing else does

The **Sources** sheet is the only place in the workbook where a figure is typed.
Every other cell is a formula reaching back to a row there. Each row carries the
document, the exact place in it, the day it was read, and a class:

| Class | Meaning |
|---|---|
| **S** | Stated. The counterparty said it, in a document we hold |
| **A** | Assumed. We chose it. No source exists yet |
| **P** | Policy. Our own standing parameter, not a view about this asset |
| **L** | Law. Statute or rule, cited |

The count of class A is the honest measure of how much of a price is judgement
rather than evidence, and it belongs in any summary of the deal. On the merchant
asset tested it was 24 of 61.

Assumptions becomes a view of Sources rather than a second copy of it. The
validator enforces both directions: nothing typed outside Sources, and nothing
on Sources that is itself a formula. It also fails the build on any sourced
figure that nothing references, which catches the worst defect of all — a cell
an investor edits while the model does not move.

## Solve the price at the binding constraint, not the intended gearing

Gearing is an intention; the cover test is an entitlement. Solve both and take
the lower:

```
P_gearing = PVT / ((1 − g) + g·k·A)
P_cover   = PVT + D_max·(1 − k·A)
Price     = MIN(the two)
```

where `PVT` is the present value of CFADS plus any residual at the hurdle,
`k = i/(1−(1+i)^−n)` is the annual instalment per rupee of debt, `A` is the
present value of one rupee of annual service at the hurdle, and `D_max` is the
worst CFADS inside the tenor divided by the cover and by `k`. Neither is
circular: nothing in the cash flow depends on the price.

Reporting that the cover test binds and then pricing at the intended gearing
anyway overstates the price. On both assets tested it did so by about Rs 0.85 Cr,
and the sheet now names which constraint set the number, as a code rather than a
sentence.

## Two rules the engine enforces

**The hurdle is policy, not a lever.** Cheaper debt changes the cash reaching
equity and belongs in the model. A lower hurdle changes nothing about the asset:
it means accepting less return. If it moves with the deal, the model will
justify whatever price was already chosen. The Hurdle sheet shows what another
appetite would pay without calling it value created — and on both assets tested
it barely moved the price, because a lower discount rate raises the present value
and the price divisor together.

**A share sale inherits the seller's tax written-down value.** It does not step
up to the price paid, so the depreciation shield is theirs, not yours. The model
prices what restructuring as an asset sale would be worth, which is also the most
worth paying a seller to agree to it.

## Build the inherited tax base; never assume it

The base drives the shield, the shield drives cash tax, and cash tax drives the
price. It is too load-bearing to be a typed number. Build it phase by phase from
original cost and age:

```
remaining = (1 − d·f) × (1 − d)^y
```

where `d` is the depreciation rate (40% written down for renewable energy
devices, New Appendix I), `f` is 0.5 where the asset ran under 180 days in its
first financial year and 1 otherwise, and `y` is the number of complete years
since. The base date is the **last completed** financial year before closing.

Two consequences worth stating to anyone reading the output:

- At 40% written down a base is all but gone in six years, so the newest phase
  dominates. On a five-vintage asset commissioned 2016 to 2024, the 2024 phase
  carried 54% of the whole base
- That makes the answer **insensitive to the cost assumption**. Across Rs 3.2 to
  Rs 6.0 Cr per MWp the block moved only between Rs 8.0 and Rs 9.3 Cr. What it is
  sensitive to is whether the seller claimed additional depreciation under
  Section 32(1)(iia), which is a question for the tax audit report

Section H prices the whole exposure as the band between the base built and a base
of nil. The nil case is exact rather than approximated: with no base there is no
depreciation and no loss to carry, so tax is simply the rate on EBITDA.

Where the cover test binds, the shield is worth **less** than a gearing-solved
model suggests, because part of its value came through supporting more debt and
the cover test has already capped that.

## Where the edge actually applies

On the two assets tested, a merchant plant yielded roughly twice the improvement
value of a contracted one, because the offtake lever does not exist on an asset
that is already contracted. Against a contracted asset you are competing on price
with any financial buyer. That is a sourcing conclusion, not a modelling one.

## Running it

Edit only the `P` block at the top of `references/acquisition_builder.py`, or set
`ACQ_OVERRIDE` to a JSON patch to price a second asset through the same engine.
Validate with `scripts/validate_acquisition.py`, which recomputes both cases in
pure Python and proves the back-solve by checking that equity earns exactly the
hurdle at the price returned.

## Things that have caught people out

- A capacity utilisation factor quoted on the **AC** base flatters a plant with a
  high DC:AC ratio. The model shows both, and on one asset the gap was 20.5%
  against 16.9%
- Check whether a seller's generation figure is **metered or derived**. On one
  asset the quoted range of 26.3 to 27.6 million units was back-computed from the
  CUF claim, so carrying both as evidence counted one claim twice. Derive
  generation from the CUF and say so, rather than sourcing both
- A figure shown as **zero** reads as "worth nothing". Where an open item carries
  no reliable price, leave the cell empty and code it, or the diligence list
  quietly says four real conditions are free
- Two cells holding the same rate will **drift**. Where a figure appears both as
  an assumption and as a lever's "as it runs", point them at one source row
- Each vintage retires on its own date, so generation **steps down** rather than
  ending at once. A single weighted life hides that
- Land held in a sister company is **not conveyed** by a share sale of the project
  company. Carry it at nil until the transfer instrument and its cost exist
- A warranty from a **related-party** manufacturer is worth what that party is
  worth
- Attributing levers one at a time at today's tax **overstates** them, because the
  improved asset pays tax sooner. The engine scales the attribution back to the
  uplift the two full models produce
