# solar-holdco-model — defect register (17 Dec 2026)
Each item must be closed by a code change AND a passing test before delivery.

## H. Correctness

H1  THE BALANCE SHEET IS PLUGGED, SO ITS CHECK CANNOT FAIL.
    model-engine.md:218  "Other CA = TOTAL E&L - NCA - Cash (balancing item)"
    model-engine.md:224  "BALANCE CHECK (must = 0)"  =  Total Assets - Total E&L
    Other CA is defined as the residual that makes assets equal equity and liabilities,
    so the check is identically zero by construction. SKILL.md Step 6 lists it first
    among the verifications and Common Pitfall 6 treats a non-zero result as the signal
    that a flow is missing. It can never be non-zero. The one test the skill leans on
    tests nothing.
    Fix: build other current assets from drivers - DISCOM receivable at the stated
    billing lag, GST and input balances, prepaid insurance - and let the check expose
    whatever does not tie.

H2  MAT with no credit utilisation. SKILL.md:120  Actual_Tax = MAX(Normal_Tax, MAT).
    A one-way ratchet. Credit generated when MAT exceeds normal tax is never carried
    forward or set off, so lifetime tax is overstated in every portfolio where MAT bites.

H3  MAT applied regardless of regime. The default table carries Tax 25.17% and MAT 15.6%
    together. 25.168% is the concessional rate (22% + 10% surcharge + 4% cess) under
    s.115BAA, now s.200 of the Income-tax Act 2025. s.115JB(5A)(ii) excludes a company in
    that regime from MAT, and Circular 29/2019 confirms no credit survives the election.
    Ram confirmed on 17 Dec 2026 that the concessional regime is valid for both SPVs.
    The model is computing a tax that cannot arise.

H4  PAT struck on a different base from the tax that reduces it. SKILL.md:122
    PAT = Book_PBT - Actual_Tax, where Actual_Tax comes off the IT base after 40% WDV
    and loss set-off. Defensible for statutory reporting, but the skill does not say so,
    and Step 5 then takes PAT + Depreciation as operating cash flow without saying which
    depreciation. If the code adds back IT depreciation, operating cash flow is wrong.

H5  Debt engine cannot represent either real sanction. CUMIPMT and CUMPRINC assume a level
    annuity. SPV Beta is a thirteen-block step-up over 144 months. SPV Alpha is a thirteen-block step-up over 162 months with a six-month moratorium. Neither
    moratorium nor step-up is supported at all.

H6  Rows addressed by hand-written index. O['int']=27; O['princ']=28; ... BLOCK_SIZE = 45.
    Insert one line item in a vintage block and every downstream reference moves. This is
    the defect class that caused the solar-model rebuild on 17 Dec 2026.

H7  Formula count presented as a correctness test. SKILL.md Step 6.6 and Common Pitfall 1
    both treat "formula count > 2,000" as confirmation. It confirms that cells hold
    formulas, not that any of them is right.

H8  The anchor project's parameters are stale. "Anchor" is SPV Alpha: Anchor
    and Construction Company is the Solar Power Generator on the Project Alpha LOA. Against the
    sanction, the DPR and the September 2026 RUVNL invoice confirmed on 17 Dec 2026:

        item            skill says          actual
        EPC             Rs 30,000/kW        Rs 676.20 L ex-GST
        total cost      Rs 755 L            Rs 743.78239 L
        tariff          2.68                2.690
        debt : equity   80 : 20             67.22 : 32.78
        loan tenure     13 years            162 months
        interest        9.5%                9.75%
        O&M             Rs 450 / kW AC      Rs 250 / kW DC
        generation      1,450 kWh/kWp       1,689
        moratorium      none                6 months
        DSRA            none                Rs 18.65751 L at 6.5%

H9  Ground-mount generation default of 1,450 kWh/kWp. Both Rajasthan ground-mounts are
    designed at 1,689. 1,450 is a rooftop figure carried into a DISCOM vintage.

H10 No DSRA, contingency fund, escrow or capitalised financing cost anywhere. SPV Alpha alone carries Rs 7.40059 L of fees and duties and an Rs 18.65751 L DSRA.

H11 No reconciliation sheet, no independent validator, no regression suite.

H12 GST TREATED AS NON-DEPRECIABLE, WHICH IS BACKWARDS AND MATERIAL.
    SKILL.md:253  "Depreciable base = EPC ex-GST + Development Fee" while EPC cost
    includes GST at 8.9%. Electricity is exempt under Notification 02/2017-CT(Rate)
    entry 104, so s.17(2) blocks the credit and the GST is a cost. Ram's standing
    position, recorded in ways-of-working: the incl-GST cost is the capitalised
    depreciation and financing base. Excluding roughly 8.9% of EPC from the depreciable
    base understates depreciation and overstates tax across the whole portfolio.
    Must become an explicit switch, defaulting to not creditable, driving the base.

H13 Holdco opex escalation of 11% p.a. carries no source. Make it an input with a note.
