# Default parameters, and where each one comes from

Every value here lives in the `P` dictionary at the top of
`builder_template.py`. This file explains the defaults and names their source,
so a figure can be challenged rather than inherited.

Superseded on 17 December 2026. The earlier version of this file carried a
generation figure, an O&M rate and a set of anchor-project overrides that no
longer matched the sanction letters and the DPR. Those are corrected below and
the differences are listed at the foot.

## Technical

| Parameter | Default | Source |
|---|---|---|
| Specific yield, ground mount | 1,689 kWh/kWp | Project Alpha DPR Table 2: first-year supply of 4.05 MU on 2,400 kWp. Project Beta uses the same design figure |
| Specific yield, rooftop C&I | 1,450 kWh/kWp | Portfolio planning figure. Replace with a site PVSyst where one exists |
| Degradation, year 2 | 0.3% | Module warranty profile |
| Degradation, year 3 onward | 0.4% | Module warranty profile |
| DC to AC ratio, ground mount | 1.2 | Project Alpha and Project Beta as built |
| DC to AC ratio, rooftop | 1.25 | Portfolio planning figure |

A measured run-rate is not a design figure and the two should not be mixed.
Project Alpha's recorded output runs near 1,590 kWh/kWp because of shading and O&M
problems at that site. Fix the site before lowering the design assumption for
every other one.

## Operating cost

| Parameter | Default | Source |
|---|---|---|
| O&M, ground mount | Rs 250 per kW DC | Contracted rate while the EPC retains O&M at Project Beta and Project Alpha |
| O&M, competitive tender | Rs 418 per kW DC | Rate if O&M goes to open tender |
| O&M, rooftop C&I | Rs 650 per kW DC | Portfolio planning figure |
| O&M escalation | 3% | Contract |
| Insurance | 0.156% of project cost | Project Alpha policy 47G75808, IFFCO-Tokio, plus ITGI commercial general liability. Asset-only is 0.121% |
| Land | Rs 33,750 per acre, 3% escalation | Project Alpha and Project Beta leases |

The capacity basis matters: Rs 250 on DC and Rs 250 on AC differ by twenty per
cent at a 1.2 ratio. `om_basis` carries it explicitly.

## Capital cost and financing

| Parameter | Default | Source |
|---|---|---|
| GST on EPC | 8.9% | Blended 70:30 goods to services at 5% and 18% |
| GST creditable | No | Electricity is exempt under Notification 02/2017-CT(Rate) entry 104, so s.17(2) blocks the credit |
| Capitalised fees | Per sanction | Processing, valuation, legal, CERSAI, stamp duty, surcharge, registration, CSI, e-GRAS and advocate fees |
| DSRA | 3 months of the largest instalment | AU sanction covenant on both SPVs |
| DSRA deposit rate | 6.5% | Current fixed deposit rate on the lien-marked deposit |
| Contingency fund | 2 instalments | AU sanction |
| Escrow | 1 instalment | AU sanction |

## Tax

| Parameter | Default | Source |
|---|---|---|
| Regime | Concessional | Form 10-IC filed; confirmed 17 December 2026 |
| Rate | 25.168% | 22% plus 10% surcharge plus 4% cess, s.200 of the Income-tax Act 2025 |
| MAT | Does not apply | s.115JB(5A)(ii) excludes a concessional-regime company. The block is still computed and still proved nil |
| MAT rate, if the regime changes | 15.6% | s.206 |
| Tax depreciation | 40% written-down value | New Appendix I, III(8)(xiii), capped by the proviso to Rule 5(1) |
| Book depreciation | 20% written-down value | Companies Act |

## Working capital

| Parameter | Default | Source |
|---|---|---|
| Receivable days | 60 | DISCOM billing and settlement lag observed on Project Alpha |
| Payable days | 30 | Vendor terms |
| Prepaid insurance | 6 months | Annual premium paid in advance |

These build the balance sheet. They are not presentation.

## Holdco

| Parameter | Default | Source |
|---|---|---|
| Holdco opex, year 1 | Rs 75 lakhs | Platform cost |
| Holdco opex escalation | 11% | Management estimate. No external source |
| Management fee | Rs 5 lakhs per MW, 5% escalation | Intra-group charge, eliminated on consolidation |

## The anchor projects

Both are real SPVs with sanction letters. Their figures come from the documents,
not from a rate card.

| | SPV Alpha (Project Alpha) | SPV Beta (Project Beta) |
|---|---|---|
| Capacity | 2,400 kWp DC, 2,000 kW AC | 2,400 kWp DC, 2,000 kW AC |
| Tariff | Rs 2.690 | Rs 3.019 |
| EPC ex-GST | Rs 676.20 L | Rs 690.00 L |
| Fees and duties | Rs 7.40059 L | Rs 7.83879 L |
| Project cost | Rs 743.78239 L | Rs 759.24879 L |
| Term loan | Rs 500.00 L sanctioned | Rs 540.00 L |
| Promoter margin | 32.78% against a 25.60% floor | 28.88% against a 19.64% floor |
| Interest | 9.75% | 9.75% |
| Term | 162 months, 6 of them moratorium | 144 months, 6 of them moratorium |
| Repayment | 13 step-up blocks | 13 step-up blocks |
| Land | 6.402 acres | 6.803 acres |
| DSCR covenant | None in the sanction | None in the sanction |
| Lender reference | Lender A, account <account number> | Lender A, sanction `<ref>` |

Rs 4,93,94,241 of the SPV Alpha facility is drawn against Rs 5 crore
sanctioned. The model runs on the sanctioned figure by instruction; the bank's
own post-disbursement schedule is the alternative.

## What changed on 17 December 2026

| Item | Was | Now | Why |
|---|---|---|---|
| Ground-mount yield | 1,450 | 1,689 | 1,450 is a rooftop figure. The DPR commits to 4.05 MU on 2,400 kWp |
| O&M | Rs 450 per kW AC | Rs 250 per kW DC | Contracted rate, and the basis was not stated before |
| Anchor tariff | 2.68 | 2.690 | DPR Tables 1 and 2, and the September 2026 RUVNL invoice |
| Anchor EPC | Rs 30,000 per kW | Rs 676.20 L ex-GST | EPC contract |
| Anchor total cost | Rs 755 L | Rs 743.78239 L | EPC plus GST plus the fee schedule |
| Anchor gearing | 80:20 | 67.22:32.78 | Sanction, against a 25.60% margin floor |
| Anchor interest | 9.5% | 9.75% | Sanction |
| Moratorium | Not modelled | 6 months | Sanction |
| MAT | Applied alongside the concessional rate | Resolved by regime | s.115JB(5A)(ii) |
| Depreciation base | EPC ex-GST | Project cost including GST | The credit is blocked, so the tax is part of the asset |
