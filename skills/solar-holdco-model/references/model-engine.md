# Engine map

The engine is `builder_template.py` in this folder. This file maps it. Where
the two disagree, the code is right.

Superseded on 17 December 2026. The earlier version of this file described a
row-indexed engine with a plugged balance sheet and a level-annuity debt
schedule. None of that is how the model is built now.

## Shape

```
P                       the only block to edit
HOLDCO_MODEL_OVERRIDE   optional JSON of P keys, for scenario builds
helpers                 sheet, title, band, hdr, wrapnote, put, line, num
                        cpl and wrap_height, the text metric validate.py mirrors
1  Assumptions          every input, with R[key] -> row
2  Debt Detail          one monthly block per vintage, whole loan
3  Vintages             one keyed block per SPV, VR[vi][key] -> row
4  Consolidation        sums, holdco layer, fee elimination, CR[key] -> row
5  Consolidated P&L     PL[key] -> row
6  Cash Flow Statement  CF[key] -> row, written in two passes
7  Balance Sheet        BS[key] -> row
8  Key Metrics          MT[key] -> row
9  Checks               reconciliations, then plan tests below the roll-up
10 Summary
11 Cover
REFS                    every row map written to /tmp/holdco_model_refs.json
```

## Addressing

Nothing counts rows or letters. A vintage block declares `PKEYS` and `YKEYS` and
the engine builds `VR[vi][key]`. Year columns come from `YC(y)`. Statement rows
come from the store each sheet fills. A sheet whose first row refers to its last,
as the cash flow statement does, is written in two passes: `plan()` assigns every
row, then `emit()` writes the formulas.

This is the whole reason the rebuild happened. A fixed 45-row block with
`O['int']=27` cannot survive an inserted line item.

## Debt

Each vintage gets a monthly table for the whole loan, tagged with the model
year. Two modes: the lender's block table, or a level annuity after the
moratorium. The instalment is capped at the outstanding balance, because a
lender's own blocks can total a few rupees more than the loan. Annual figures
aggregate by `SUMIFS` on the year tag, so months past the horizon are built but
not counted. The DSRA takes the largest instalment over the life, which is often
outside the horizon.

## Balance sheet

Every asset is built from its driver:

```
net fixed assets   cumulative depreciation base less cumulative book depreciation, plus opening WIP
GST credit         project cost less depreciation base, nil when the credit is blocked
DSRA deposits      funded plus interest earned
receivables        revenue at the stated lag
prepaid insurance  premium at the stated months
other current      opening balance, held constant
cash               from the cash flow statement
```

Nothing is a residual. The identity closes because the cash flow statement
carries every movement, and the check at the foot fails when one is missing.
That is the test. A balancing figure makes it unfalsifiable.

## Validation

`scripts/validate.py` recomputes the model rather than reading it, and
`scripts/run_tests.py` runs six cases. The first builds a single-vintage
portfolio holding only SPV Alpha and compares it line by line against the
standalone `solar-model` workbook for the same SPV. Two engines, one answer.
