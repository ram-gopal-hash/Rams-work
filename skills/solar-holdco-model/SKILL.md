---
name: "solar-holdco-model"
description: Build a consolidated holdco plus SPV portfolio model as an eleven-sheet Excel workbook, with live formulas throughout, vintage stacking, management-fee elimination, a three-statement model whose balance sheet is built from drivers rather than plugged, CFADS-basis DSCR and a self-testing reconciliation sheet. Triggers on "holdco model", "portfolio model", "SPV economics", "consolidated projections", "vintage stacking", "equity requirement", "how much do we need to raise", or a megawatt target over several years. For a single project use solar-model; for a bank DPR use solar-debt-feasibility.
---

# Consolidated portfolio model

## Two builders, one rule

**Edit only the `P` dictionary at the top of the builder. Never edit the engine below the line.**

| Builder | Use it for | Unit |
|---|---|---|
| `references/builder_template.py` | A portfolio of like solar vintages stacked by commissioning year | Rs Lakhs |
| `references/platform_builder.py` | A platform of unlike business lines, each its own financing unit under a holdco | Rs Crore |


### Pricing an acquisition

Buying an operating asset is a different question and lives in its own skill,
`solar-acqui`: it fixes the return and solves for price, and separates what the
asset is worth as it runs from what it is worth in our hands.

### Sensitivity runs on the platform builder

Set `PLATFORM_MODEL_OVERRIDE` to a JSON file to build a variant without editing
the builder. Unknown keys are rejected, so a typo cannot pass as a new
parameter:

```json
{"interest": 0.1075,
 "lines_patch": {"4": {"cycles": 400}},
 "outfile": "/tmp/rate_up.xlsx",
 "refs": "/tmp/rate_up.json"}
```

Each run is a real build of the same engine, recalculated and read from its own
workbook, so a sensitivity figure quoted in a deck or plan traces to a file.

**The builder refuses to overwrite an existing output.** Bump `outfile` to a new
version, or set `PLATFORM_MODEL_OUT` for a scratch path, or use
`PLATFORM_MODEL_OVERWRITE=1` when you mean it. The guard exists because the
builder wrote a fixed filename for several versions, and a corrected rebuild
silently replaced a model that had already been delivered.

**`scripts/sweep.py` re-runs every published sensitivity in one pass** and writes
`/tmp/sweep_all.json` and `/tmp/scen.json`, which `restate.py` reads to rebuild
the plan's sensitivity table and the deck's tornado. Run it after any change
that moves a return. Both tables are solver outputs. Nothing in the workbook
recalculates them, and nothing will warn you when they go stale.

About twenty builds, roughly ninety seconds. Measure before deciding a job like
this is too slow to do properly. The first estimate made of this one was forty
minutes, reached by guessing instead of timing a single run, and it was wrong by
a factor of twenty-five. A wrong estimate here does not just waste time; it
tempts you into shipping a stale table.

### Per-line financing

A line's `debt_pct` sets its own gearing, defaulting to the portfolio `gearing`
when absent or 1.0; `dsra_months: 0` gives a facility that carries no funded
reserve. A line with `term_months: 0` draws no debt at all. The scenario engine
follows the monthly schedule whenever the rate is unchanged and reamortises only
when it moves, so the base case reproduces the main model exactly rather than
approximately.

Every sheet, formula, row and cross-reference is generated from `P`. Rows inside
a vintage block and columns across the horizon are addressed by key, never by a
hand-written index, so inserting a line item or changing the horizon cannot
leave a formula pointing at the wrong cell.

## Workflow

```bash
cd references
# 1. edit the P dictionary only
python3 -I builder_template.py
# 2. compute the formulas (openpyxl writes no cached values)
python3 /mnt/skills/public/xlsx/scripts/recalc.py <outfile> 400
# 3. three-pass validation
python3 -I ../scripts/validate.py <outfile>
```

`validate.py` rebuilds every vintage in pure Python from the sheet's own inputs,
month by month for debt and year by year for everything else, then tests the
consolidation, the three statements and the balance-sheet identity by a
different route from the one the workbook uses. It exits non-zero on any
failure. **Do not send a workbook until it exits zero.**

Before shipping any change to the engine:

```bash
python3 -I scripts/run_tests.py
```

Six cases. The first is the one that matters: a single-vintage portfolio holding
only SPV Alpha is compared line by line against the standalone
`solar-model` workbook for the same SPV. Two engines written independently, one
answer. The others cover the normal regime, accelerated depreciation
surrendered, GST creditable, level annuity, and a working-capital stress that
the balance sheet must survive.

## Filling in P

| Group | Keys | Notes |
|---|---|---|
| Identity | `platform`, `holdco`, `version`, `model_date`, `horizon_years`, `fy_labels` | The horizon drives the column count everywhere. |
| Opening balance sheet | `open_share_capital_l`, `open_reserves_l`, `open_promoter_loans_l`, `open_cash_l`, `open_wip_l`, `open_other_ca_l`, `open_other_cl_l` | Take these from the trial balance. The model computes an opening balance check and the Checks sheet tests it, because nothing built on an opening sheet that does not tie can be believed. |
| Holdco | `holdco_opex_y1_l`, `holdco_opex_esc`, `mgmt_fee_per_mw_l`, `mgmt_fee_esc` | The fee is an SPV expense and holdco income. It is eliminated on consolidation, so it is neutral to group profit and changes only the cover ratio a lender reads at the SPV. |
| Tax | `regime`, `rate_concess`, `rate_normal`, `mat_rate`, `ad_claimed`, `dep_accel`, `dep_normal`, `book_dep` | See the tax rules below. |
| GST | `gst_rate`, `gst_creditable` | Drives the depreciation base. Default is not creditable. |
| Working capital | `receivable_days`, `payable_days`, `prepaid_insurance_months` | These build the balance sheet. They are not cosmetic. |
| Evaluation | `dscr_benchmark`, `dscr_is_covenant`, `hurdle` | Set `dscr_is_covenant` to `"No"` where no sanction imposes a cover ratio. |
| Funding | `equity_raises_l` | One figure per year. An input, never a plug. |
| Portfolio | `vintages` | One entry per SPV; the fields match `solar-model`'s `P` closely enough to move a project between the two. `repay` takes the lender's own block table, or `[]` for a level annuity. |

To build scenario variants without editing the template, set
`HOLDCO_MODEL_OVERRIDE` to a JSON file of `P` keys. Unknown keys are rejected.

## What the engine already handles

- **Debt.** A monthly schedule per vintage for the whole loan, either the
  lender's step-up blocks or a level annuity after the moratorium, with the
  instalment capped at the outstanding balance. Annual figures aggregate by
  `SUMIFS` on a year tag, so months past the horizon are carried but not
  counted. The DSRA is sized on the largest instalment over the life of the
  loan, which can fall outside the horizon.
- **Tax.** Per vintage: its own loss pool, its own written-down-value chain at
  the tax rate and a second chain at the book rate, and the full MAT block with
  credit generated, utilised and carried forward. Tax is struck on the
  written-down-value base; the profit reported is on the book base, and the
  cash flow adds back the book charge. Both are stated on the face of the model.
- **Consolidation.** Vintages summed, holdco layer added, management fee
  eliminated against itself.
- **Balance sheet.** Every asset built from its own driver: net fixed assets
  from the depreciation base less cumulative book depreciation, receivables from
  the billing lag, prepaid insurance from the premium, DSRA deposits from what
  was funded plus interest earned, GST credit where it is creditable, cash from
  the cash flow statement. **Nothing is a balancing figure**, so the check at
  the foot can fail, which is the only thing that makes it worth running.
- **Checks.** Forty-seven reconciliations, each recomputing a figure by a second
  route, plus three plan tests kept deliberately outside the roll-up.

## Reconciliations against plan tests

A reconciliation that fails means the model is wrong. A plan test that fails
means the model is right and the plan is short. They sit in separate blocks on
the Checks sheet and only the reconciliations feed `ALL CHECKS`. The plan tests
are cash staying positive, equity raised covering equity deployed, and minimum
DSCR against the benchmark. A negative cash line is the model telling you the
equity schedule does not fund the build-out.

## Tax rules that are easy to get wrong

**The concessional regime and MAT cannot coexist.** 25.168% is 22% plus 10%
surcharge plus 4% cess, the concessional rate under s.115BAA, now s.200 of the
Income-tax Act 2025. Section 115JB(5A)(ii) excludes a company in that regime
from MAT and Circular 29/2019 confirms no credit survives the election. So
`regime = "Concessional"` resolves MAT to `"No"` and the block returns nil. It
is still computed, and the Checks sheet still proves it returns nil, because a
block that silently disappears is how the figure comes back wrong later. A
default table carrying 25.17% and a MAT rate side by side, with MAT applied
regardless, is the shape of this error.

**Normal depreciation survives the concessional regime.** Only s.32(1)(iia)
additional depreciation is surrendered. Renewable energy devices keep the 40%
written-down-value rate under New Appendix I, III(8)(xiii). So
`ad_claimed = "No"` gives 20%, never nil.

**GST on an exempt output belongs in the depreciation base.** Electricity is
exempt under Notification 02/2017-CT(Rate) entry 104, so s.17(2) blocks the
credit and Rule 43 requires proportionate reversal. The tax is a cost of the
asset. Setting the base to EPC ex-GST while capitalising the GST-inclusive cost
understates depreciation and overstates tax across the whole portfolio.

## The BESS line, and why it is not priced like the others

Lines 1 to 4 sell electricity under a PPA: volume times tariff. Line 5 does not,
and modelling it that way is what kept it below its cost of capital through four
rebuilds. Four rules, each of which cost a rebuild to learn.

**Sell a share of a measured saving, not a price per unit.** A C&I battery earns
from demand-charge reduction, time-of-day shifting and displaced diesel, and
demand charges run 30 to 70% of an industrial bill. Pricing the line at Rs/kWh
discharged captures one of the three and runs into the customer's ceiling, which
binds long before the line clears its hurdle. It is also the worse tax answer:
supply of electrical energy is exempt, so a per-kWh bill reverses the input
credit under Section 17(2), where a peak-shaving and availability service is
taxable at 18% and preserves it.

**One solar charging window means one cycle a day.** 365 a year is a hard
ceiling, and no Indian tariff now makes a second cycle pay: Maharashtra removed
its night rebate in March 2026, leaving about Rs 1.28/kWh on overnight charging
against Rs 7.73 on the host's own surplus. A second cycle also halves the
warranty life and pulls an augmentation into the asset's life. Any model showing
600 cycles is either grid-charged at a charging cost it has not paid for, or
wrong.

**Every duty draws on the same battery and the same budget.** Peak shaving,
diesel displacement and a reserved state of charge for backup all consume the
same cycles and the same stored energy. Adding a duty takes cycles from another;
holding charge back for an outage cuts arbitrage depth proportionately. The
model enforces this with a check, because published analyses routinely stack all
three at full value.

**Capex scales with two things, so price it with two.** The energy component
moves with MWh, the inverter with MW, and a 2-hour system therefore costs about
15% more per kWh than a 4-hour one. A single Rs/kWh rate cannot test the
duration choice. Each site's own size sets the band: ten 2 MWh units sit in the
2 to 10 MWh band at Rs 20,000 to 28,000/kWh, not the 10 MWh-and-above band,
because site works and commissioning stay fixed per location.

**Cap the demand clip at the power the evening duty sustains.** Billed demand is
read over a 15 or 30 minute block, and across that block the battery delivers
only what its daily energy budget allows while it is also meeting the evening
duty. Sizing the clip at a share of the inverter alone claims a demand reduction that
no kilowatt delivers: at 20 MWh over a four-hour window the duty sustains 4.5 MW,
so a clip set at 50% of a 10 MW inverter overstated the stream by Rs 0.39 Cr a
year. The existing power check passed it, because that check tested the host
duty plus the Line 6 headroom against the inverter and never looked at the clip.
There is now a check for the clip itself. A deeper clip needs a shorter
discharge window, which is a design change with a cost.

**Scale the demand stream by whether the billed peak falls in the discharge
window.** `demand_coincidence` is now an explicit input, where it used to be a silent 1.00. A
host whose maximum demand is set at midday gets nothing from an evening battery.
Across industrial sites carrying their own solar the array collapses net grid
demand in solar hours and moves the peak into the evening, which is what makes
the stream reachable at all. Say so in the model, and ask for twelve months of
interval data.

**Derive our share from the host's floor, never type both.** `host_min_share` is
the input and the share is one minus it. Carrying `savings_share` as its own
parameter let an 85% share sit beside a 20% minimum for a whole version, leaving
the host 15% while the model asserted they would keep 20%. Every gate passed it,
because no gate compared two inputs that were never linked. A counterparty doing
the arithmetic would have found it first.

What decides the line's return is none of the above: it is whether the host
already burns diesel. 13.67% with no genset, 20.30% at the industrial-estate
benchmark of 900 hours a year, 24.34% on a weak grid. Price diesel off the bulk
rate, not the retail pump price, and net it of the energy that refills the
battery.

## Defects this skill exists to prevent

Each has a case in `scripts/run_tests.py` or a row on the Checks sheet.

1. A balance sheet with a residual asset, so its check cannot fail.
2. An opening balance sheet that does not tie, hidden inside that residual.
3. MAT taken as the higher of two taxes with no credit utilisation.
4. MAT applied regardless of the tax regime.
5. A depreciation base that excludes non-creditable GST.
6. Debt modelled as a level annuity when the sanction is a step-up, or with no
   moratorium when the sanction has one.
7. Rows addressed by hand-written index inside a fixed-size block.
8. Formula count presented as a correctness test.
9. An anchor project whose parameters have drifted from its sanction letter.
10. A ground-mount vintage carrying a rooftop generation figure.
11. No DSRA, capitalised fees or escrow anywhere.
12. A DSRA sized on the slice of the loan inside the horizon rather than the
    whole loan.
13. A funding shortfall reported in the same block as a reconciliation failure,
    so a real modelling error hides behind it.
14. A storage line sold at Rs/kWh, which captures one of three value streams and
    reverses its input tax credit.
15. More cycles assumed than the state's tariff has charging windows.
16. Peak shaving, diesel displacement and reserved backup charge counted at full
    value from one battery.
17. Revenue held flat while operating cost escalates, on any line.
18. A flat Rs/kWh capex that cannot price the duration choice.
19. A cross-line carve-out that sells the same hour twice: the flexibility line
    may contract only the inverter headroom the host duty leaves free.

## Project IRR: the same definition as the single-project model

The project return here is **total project cost against EBITDA less a tax struck as if
the asset carried no debt**, which is the standard definition. Brealey, Myers and Allen:
"Calculate taxes as if the company were all-equity-financed." The interest tax shield is
a financing benefit and stays in the equity return.

The Line Returns block computes it correctly: taxable PBT is EBITDA less depreciation
with no interest, and the final column is EBITDA less that tax. **That column was headed
"CFADS" until December 2026 and it is not CFADS** — it has no interest in its tax base.
It is now headed "Unlevered free cash flow". Cover is computed elsewhere, on the Lines
sheet, from EBITDA less the tax actually paid, which is the right input for a ratio
about servicing debt.

Keep the two apart and keep the labels honest. A unit-economics case built for one of
these lines must use the same definition or the comparison means nothing: the gap is
0.7 to 1.0 points on a geared Indian solar project, which is the difference between
clearing a 15% threshold and missing it.

## What a validator cannot catch

`validate.py` and `validate_platform.py` recompute everything from the sheet's
own inputs by a second route. That catches a broken range, a stale reference, a
transcription slip. It cannot catch a concept you have wrong, because you will
write it the same way in both places and the two will agree.

A worked example from the BESS pricing model built alongside this one: the
equity cash flow subtracted the whole debt instalment from profit after tax,
which already has interest in it, so interest was charged to equity twice. The
symptom was an equity return *below* the project return, which is impossible
when the asset out-earns the post-tax cost of debt. An independent recomputation
of 94 figures confirmed the wrong answer. What found it was someone asking why
the debt tenor was seven years.

This platform builder does not have that bug: it sweeps cash rather than
computing a formulaic FCFE, so interest can only be counted once. Keep it that
way, and when a result contradicts theory, treat it as a bug to find before you write
the explanation.

## Output

Eleven sheets: Cover, Summary, Assumptions, Debt Detail, Vintages,
Consolidation, Consolidated P&L, Cash Flow Statement, Balance Sheet, Key
Metrics, Checks. All money in Rs. Lakhs except the monthly debt table, which is
in rupees. Blue on cream is an input, black is a formula within the sheet, green
is a link to another sheet.

### Restating the documents

The order matters, and skipping a step leaves a gate passing on stale evidence.

```bash
python3 -I scripts/sweep.py                       # 1. refresh the solver outputs
python3 -I references/platform_builder.py         # 2. build, recalc, validate
python3 -I scripts/dump_register.py <model.xlsx>  # 3. register from the Tie-out sheet
python3 -I scripts/restate.py deck_in.pptx plan_in.docx \
        deck_out.pptx plan_out.docx <model.xlsx>  # 4. tables, charts, prose
```

Restate from the **last published** deck and plan. The table rebuilds are
positional, so a partly edited copy leaves them nothing to anchor on.

`references/tie_restated.json` records what the documents currently print. After
a restatement it is stale by definition, so rewrite it from the new register and
rebuild the model before running the gates. Until you do, `sync_check.py`
compares the model against what the documents said *last* time and reports
disagreements that are already fixed.

Restating the deck and the plan after the model moves is a pass of its own, and
the two gates are what make it safe: `scripts/sync_check.py` proves every
published figure agrees with the model and appears as printed, and
`scripts/sync_gate.py` proves every numeric token in both documents is either
reproducible from the model or on `references/published_allowlist.json`. Run
both, and treat a figure that moved in the model but not in the documents as a
failure, not a rounding difference.

Gate 1 proves each published figure appears somewhere as printed. It does not
prove the old value is gone. A figure restated in a table while an older copy of
it survives in a sentence passes gate 1 and fails gate 2, which is the whole
reason gate 2 exists. Run both, every time, and treat a new solver output as
something to add to the allow-list with the override that reproduces it, never
as something to wave through without one.

For the investor teaser built from this model, read
[references/teaser-template.md](references/teaser-template.md).

Save to `iCloudDrive\Windows Downloads\Kaamyabi\` in the project subfolder as
`ProjectName_PortfolioModel_vX.Y.xlsx`. Increment the version; never overwrite.

Add the professional-review disclaimer. It is already on the Cover; repeat it in
the delivery note.
