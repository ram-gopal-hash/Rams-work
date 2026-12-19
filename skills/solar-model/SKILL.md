---
name: "solar-model"
description: Build a single-project Indian solar financial model as a nine-sheet Excel workbook, with live formulas throughout, tax loss carry-forward, a full MAT block, CFADS-basis DSCR and a self-testing reconciliation sheet. Triggers on "solar model", "build a model", "financial model for [project]", "run the numbers", "does this deal work", "what's the IRR", or whenever project parameters appear (kW, tariff, EPC cost, PPA tenor, sanction terms). Use for RESCO, OPEX, captive, DISCOM and PM-KUSUM single projects. For a portfolio or holdco use solar-holdco-model; for a bank DPR use solar-debt-feasibility.
---

# Single-project solar financial model

## Project IRR: one definition, and it is not CFADS

**Project IRR is the total project cost discounted against EBITDA less a tax struck as
if the asset carried no debt.** Not CFADS. The two differ by the interest tax shield,
which is worth about 0.7 to 1.0 percentage points on a geared Indian solar project.

This is the standard definition rather than a house preference:

- Brealey, Myers and Allen, *Principles of Corporate Finance*: "Calculate taxes as if
  the company were all-equity-financed. The value of interest tax shields is reflected
  in the post-tax WACC formula."
- Standard corporate finance teaching on free cash flow to the firm: "Interest expense
  is not deducted from EBIT when we calculate NOPAT... financing costs such as interest
  expense are not relevant and should be excluded from the analysis."
- Project finance modelling practice: "A separate unlevered tax calculation feeds the
  project internal rate of return. This keeps the project return separate from the
  benefit of the interest tax shield."
- Forvis Mazars lists the opposite as a common error: "Financing cash flows in the
  project IRR. Project IRR uses unlevered cash flows."

The reasoning is simple enough to say to an investor in one line: if the tax in the
project return depends on how much debt you raised, the measure no longer tells you
whether the asset is any good, and the shield gets counted twice because the equity
return already has it.

**So the model runs two tax blocks and they are not interchangeable.**

| | Tax base | Feeds |
|---|---|---|
| Levered, `TAX` | EBITDA + DSRA interest − interest − depreciation | CFADS, DSCR, PAT, equity IRR |
| Unlevered, `UTAX` | EBITDA + DSRA interest − depreciation | Project cash flow, project IRR |

Each carries its own loss pool and its own MAT position. Reusing one for both jobs is
what this skill got wrong until December 2026: `PCF` was set to `CFADS`, and the
Returns sheet labelled the result "post-tax, unlevered" when it was neither. The
regression baselines moved 0.72 points when it was fixed, from 12.6851% to 11.9650%.

Two checks on the Checks sheet guard it. The unlevered charge can never fall below the
levered one, because removing a deduction can only raise taxable income. And project
cash flow must equal EBITDA less the unlevered tax, which fails loudly if anyone points
it back at CFADS.

**CFADS keeps the tax actually paid.** Cover is about what leaves the bank account, so
the levered figure is right there and the unlevered one would be wrong. The two
conventions sit one row apart on the Cash Flow sheet and the only thing keeping them
straight is the labelling. Do not relabel either.

## The one rule

**Edit only the `P` dictionary at the top of `references/builder_template.py`. Never edit the engine below the line.**

Everything in the workbook is generated from `P`: every sheet, every formula,
every cross-reference, every row height. The engine addresses every column by key, so inserting a line item leaves
every formula pointing where it should. That failure mode cost a full rebuild of a validated model in December
2026 and is the reason this skill is shaped the way it is.

## Workflow

```bash
cd references
# 1. edit the P dictionary only
python3 -I builder_template.py
# 2. compute the formulas (openpyxl writes no cached values)
python3 /mnt/skills/public/xlsx/scripts/recalc.py <outfile> 240
# 3. three-pass validation: recomputation, second route, rendering
python3 -I ../scripts/validate.py <outfile>
```

`validate.py` exits non-zero on any failure. **Do not send a workbook until it
exits zero.** A green `recalc.py` proves the formulas evaluate; it says nothing
about whether they are right.

Before shipping any change to the engine, run the suite:

```bash
python3 -I scripts/run_tests.py
```

Six cases: the SPV Beta regression, normal regime, accelerated
depreciation surrendered, GST creditable, level annuity, and a rooftop C&I deal
on gearing rather than a sanctioned amount. All six must pass.

## Filling in P

| Group | Keys | Notes |
|---|---|---|
| Identity | `spv`, `parent`, `guarantor`, `scheme`, `offtaker`, `offtaker_type`, `site`, `lender`, `sanction_ref`, `facility_ref`, `dpr_ref`, `cod`, `version`, `model_date` | Every reference printed on the Cover. Leave a string empty rather than inventing one. |
| Technical | `project_type`, `dc_kw`, `dc_ac_ratio`, `yield_kwh`, `yield_source`, `deg_y2`, `deg_y3` | `yield_kwh` is specific yield in kWh per kWp per year. Name its source in `yield_source`; a design estimate and a PVSyst P50 are different claims. |
| Revenue | `tariff`, `tariff_esc`, `esc_rate`, `esc_start`, `esc_end`, `ppa_years` | `ppa_years` sets the model horizon. Revenue, opex and tariff all stop after it. |
| Capital cost | `epc_ex_gst_l`, `gst_rate`, `fee_origination_l`, `fee_security_l`, `other_capex_l`, `gst_creditable` | Decomposed on purpose. Never pass a single total: the GST answer changes the depreciation base, and the fees are capitalised. |
| Financing | `debt_l` **or** `equity_pct`, `margin_min`, `interest`, `term_months`, `moratorium_months`, `repay_blocks`, `dsra_months`, `dsra_rate`, `contingency_months`, `escrow_months`, `security_deposit_l`, `return_deposit` | Set `debt_l` to the sanctioned amount and leave `equity_pct` as `None`; or set `equity_pct` and leave `debt_l` as `None`. `repay_blocks` is the lender's own step-up table as `[[from_inst, to_inst, monthly_principal_rupees], ...]`, numbered from first disbursement, so a table the bank numbers from the end of a moratorium must be shifted by the moratorium months; an empty list gives a level annuity. `dsra_rate` is what the lien-marked deposit earns. |
| Operating | `om_rate`, `om_basis`, `om_note`, `om_esc`, `ins_rate`, `land_acres`, `land_rate`, `land_esc` | `om_basis` is `"DC"` or `"AC"`. Getting this wrong is a 20% swing in the O&M line. |
| Tax | `regime`, `rate_concess`, `rate_normal`, `mat_rate`, `ad_claimed`, `dep_accel`, `dep_normal`, `book_dep` | See the tax rules below. |
| Evaluation | `hurdle`, `dscr_benchmark`, `dscr_is_covenant` | Set `dscr_is_covenant` to `"No"` where the sanction imposes no cover ratio, and the workbook says so on the Summary and the Cover. |

To build scenario variants from one template without editing it, set
`SOLAR_MODEL_OVERRIDE` to a JSON file of `P` keys. Unknown keys are rejected.

## What the engine already handles

Do not recompute any of this by hand, and do not paste a value where the engine
puts a formula.

- **Debt.** Monthly schedule in rupees, either the lender's step-up blocks or a
  level annuity, with the instalment capped at the outstanding balance. A
  lender's own block table can total a few rupees more than the loan; uncapped,
  the balance runs negative. Annual interest and principal aggregate by
  `SUMIFS` on the year column.
- **Depreciation.** Tax written-down value and book written-down value side by
  side, both for the full horizon, both reconciled on the Checks sheet.
- **Tax.** Loss carry-forward and set-off, then the full MAT block: liability,
  credit brought forward, credit generated, credit utilised, credit carried
  forward. Tax payable is `MAX(normal, MAT) − credit utilised`.
- **Cover.** DSCR on CFADS, being EBITDA less cash tax. The EBITDA-basis figure
  is shown on the Returns sheet for comparison with lenders who quote cover
  before tax, and nowhere else.
- **Sensitivity.** Tariff and total project cost, five scenarios each, every one
  a complete mini-model carrying its own loss pool and its own MAT position and
  the same tariff escalation as the main sheet. The Checks sheet ties each base
  case back to the Returns sheet to two hundredths of a basis point, because a
  loose tolerance there is what let a scenario compute tax differently from the
  model it claimed to vary.
- **DSRA.** Funded at year 0 from promoter funds, so it is an equity outflow. Its
  interest compounds inside the lien-marked deposit, is taxed as other income
  each year, and stays out of CFADS, because a lien-marked deposit is not cash
  available to service debt. The whole balance, principal plus accumulated
  interest, is released in the year the loan retires. The deposit is sized on
  the largest monthly instalment over the life, which is conservative where the
  schedule steps up. A term that is not a whole number of years is handled: the
  release falls in the year the last instalment is paid.
- **Checks.** Thirty-one reconciliations, each recomputing a figure by a second
  route or against the sanction documents. The sheet is the first thing to read
  after a rebuild.

## Tax rules that are easy to get wrong

**The concessional regime and MAT cannot coexist.** Section 115BAA is now
section 200 of the Income-tax Act 2025, in force 1 April 2026; MAT moved from
115JB to section 206. Rates are unchanged and an existing option carries over.
Section 115JB(5A)(ii) excludes a company in the concessional regime from MAT,
and Circular 29/2019 confirms no MAT credit survives the election. So with
`regime = "Concessional"`, `mat_applies` resolves to `"No"` and the MAT block
returns nil in every year. It is still computed, and the Checks sheet still
proves it returns nil, because a block that silently disappears is how the
figure comes back wrong later.

**Normal depreciation survives the concessional regime.** Only the additional
depreciation under section 32(1)(iia) is surrendered. Renewable energy devices
keep the 40% written-down-value rate under New Appendix I, III(8)(xiii), capped
at 40% by the proviso to Rule 5(1). So `ad_claimed = "No"` gives 20%.
A model that returned nil depreciation for 25 years overstated tax by about
Rs 127 lakhs on a 2.4 MWp project and understated project IRR by 1.64 points.

**GST on an exempt output stays in the capital cost.** Electricity is exempt under
Notification 02/2017-CT(Rate) entry 104, HSN 2716, so section 17(2) blocks input
tax credit and Rule 43 requires proportionate reversal. It cannot be transferred
to the parent: section 18(3) with Rule 41 allows transfer only on a business
transfer with liabilities. It cannot be offset against GST on the SPV's own
legal or consultancy spend either, because those are also inputs, and credit
offsets output tax. Reverse charge is the only GST such an SPV actually pays,
and section 49(4) with Rule 85(4) requires it in cash. So `gst_creditable` is
`"No"` for a DISCOM or any other exempt-output project, and the GST is
capitalised into the depreciation base.

## Reading a sanction letter

- **A promoter margin is a minimum.** A letter saying "promoter margin 19.64% of
  total project cost" sets the lowest margin the bank will accept. Project cost
  does not follow from it. Take the cost from the EPC contract and the fee
  schedule, then test the margin against the floor. `margin_min` holds the
  floor and the Checks sheet runs the test as `>=`.
- **No DSCR covenant means no DSCR covenant.** Where the sanction imposes none,
  say so rather than importing a 1.20x convention and reporting a breach of
  something that does not exist.
- **Capitalise the one-time charges.** Processing and origination fees, stamp
  duty, surcharge, registration, CSI, e-GRASS and advocate fees are part of the
  project cost and the depreciation base.

## Defects this skill exists to prevent

Each has a test in `scripts/run_tests.py` or a row on the Checks sheet.

1. Depreciation nil for the whole horizon because a toggle returned zero.
2. DSCR computed on EBITDA and labelled CFADS.
3. A summary cell reading one column to the right of the IRR it names.
4. An instalment count multiplied by twelve in place of the instalment itself.
5. A scenario sheet of hardcoded numbers presented as a live sensitivity.
6. A scenario that computes tax differently from the model it varies.
7. A scenario that ignores the tariff escalation the main sheet applies.
8. A cash-flow formula left pointing at a pre-insertion column letter.
9. Year-one loss brought forward written as the text `"0"`, which left-aligns
   into the neighbouring figure and breaks every `>=` comparison downstream.
10. A check whose comparand is text, so the operator never coerces and the row
    reads PASS on a false premise.
11. A "fix" that destroyed two years of carried-forward losses and raised tax by
    Rs 58 lakhs while reporting success.
12. A column of text that the column is too narrow to show.
13. A wrapped note in a row too short to display it.
14. A project cost back-solved from a stated minimum as though it were an
    equality.

## Output

Nine sheets in this order: Cover, Summary, Assumptions, Debt, Depreciation,
Cash Flow, Returns, Sensitivity, Checks. All money in Rs. Lakhs except the
monthly debt table, which is in rupees. Blue on cream is an input, black is a
formula within the sheet, green is a link to another sheet. A4, fit to width,
repeating header rows, footer on every page.

Save to `iCloudDrive\Windows Downloads\Kaamyabi\` in the project subfolder as
`ProjectName_FinancialModel_vX.Y.xlsx`. Increment the version; never overwrite.

Add the professional-review disclaimer. It is already on the Cover; repeat it in
the delivery note.
