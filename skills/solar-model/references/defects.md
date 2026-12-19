# solar-model / solar-holdco-model — defect register
Each item must be closed by a code change AND a passing test before delivery.

## A. Correctness defects found reviewing the existing skill
A1  DSCR computed pre-tax: builder_template.py:212 `dscr = ebitda / total_ds`. actual_tax is
    computed 25 lines later and never enters the ratio. On SPV Gamma this reported
    1.402x where the true CFADS figure was 1.081x.
A2  p['ad'] is written to the workbook (lines 438, 764) but never read. Line 196 applies
    p['it_dep'] = 0.40 unconditionally. Setting ad='No' leaves the sheet claiming AD it says
    it is not claiming.
A3  MAT is keyed to the AD election, not the tax regime. MAT applicability turns on whether the
    company is in the concessional regime, and has nothing to do with the depreciation rate.
A4  25.17% is labelled "25% + 4% cess", which is arithmetically 26.0%. 25.168% is 22% + 10%
    surcharge + 4% cess, i.e. the concessional rate (s.115BAA, now s.200 of the IT Act 2025).
A5  MAT taken as MAX(normal, MAT) with no credit utilisation. A one-way ratchet that overstates
    lifetime tax whenever MAT bites.
A6  SKILL.md Step 1 asks whether GST is creditable; the engine has no path for the answer.
    epc_ex is the base for cost, debt, equity, depreciation and insurance regardless.
A7  Bankability threshold hardcoded at 1.25x (line 794); solar-holdco-model uses 1.1x. Must be
    an input carrying the lender's actual covenant.
A8  Loss carry-forward seed and recursion must be correct at year 1 and year 2. A patched
    version of this engine destroyed Rs 231.67 lakhs of year 1-2 losses by leaving the old
    formula in row 5 and a hardcoded 0 in row 6.
A9  solar-holdco-model SKILL.md line 239 defines project DSCR as "SPV EBITDA / Debt Service".
    Same pre-tax error.

## B. Completeness gaps proved by the SPV Beta build (17 Dec 2026)
B1  No support for a non-level repayment schedule. The AU sanction was a thirteen-block step-up.
    Modelling it as a level annuity gave min DSCR 0.943x against an actual 1.119x.
B2  No moratorium handling. The sanction carried 6 months of interest-only.
B3  No capitalised financing costs: processing fee, valuation, legal, CERSAI, Loan Suraksha,
    stamp duty, surcharge, registration, CSI, e-GRAS, advocate fees. Rs 7.84 lakhs on this deal.
B4  No DSRA, contingency fund or escrow. DSRA is a real equity outflow (Rs 20.91 lakhs here).
B5  O&M capacity basis (DC vs AC) is not an explicit input. A 20% swing in O&M cost.
B6  Insurance default 0.7% of capex against roughly 0.156% evidenced from an actual policy.
B7  O&M default Rs 350 flat, with no split by mounting type.
B8  Project cost is a single number. It must decompose into EPC ex-GST, GST, capitalised fees
    and other, so the depreciation base can follow the GST answer.
B9  A sanction letter stating a promoter margin as a MINIMUM must not be back-solved as an
    equality to derive project cost. My own error on this deal.

## C. Output-quality defects
C1  Zero live formulas in 1,147 lines. Every workbook is a static snapshot of one Python run,
    while the Assumptions sheet colours inputs blue to imply they are editable.
C2  Text zeros: writing "0" as a string left-aligns into the neighbouring figure and breaks
    >= comparisons silently. Present in the user's own files and in my first build today.
C3  No recalculation step in the audit protocol.
C4  No rendered-output check for column widths and row heights.
C5  Scenario heat maps are Python-computed with no banner saying so.
C6  No reconciliation-checks sheet.
C7  Column-letter mapping: inserting a column without repointing downstream formulas. My own
    bug today on the Cash Flow sheet.

## D. Regression test — the skill must reproduce a triple-validated model
Running the rebuilt builder on the SPV Beta inputs must return:
    project cost 759.24879 | debt 540.00 | equity 219.24879 | DSRA 20.91249
    project IRR 12.69% | equity IRR 15.78% | min DSCR 1.119x in year 11 | avg DSCR 1.393x
    year 1 EBITDA 112.90 | total tax 367.3 | MAT nil | first tax year 11
