# Ram Gopal: working repository

I spent 30 years running banking operations and technology (Citibank, Standard Chartered, Barclays, where I was CEO of Barclays Bank PLC India from 2017 to 2023). In 2024 I co-founded Kaamyabi, a distributed solar company that owns and operates plants and sells the power per unit. This repository holds two kinds of material. The skills are the working procedures I use with Claude every day, with client and counterparty details removed. The analytics folder holds compact versions of analyses I run at Kaamyabi, rebuilt with Claude on synthetic data so they can be shared.

## 1. `skills/`: instructions that make a language model safe to rely on in finance

Most of my analytical work now runs through Claude. Early on I found that the output was fluent and often wrong in ways that are expensive in my line of work: a debt schedule that does not close to zero, an IRR quoted for cash flows that have no single IRR, a savings figure built on an average tariff when the tariff is telescopic, a confident sentence with an invented source behind it.

The skills in this folder are my response. Each one is a written procedure that the model loads before it works on a task of that type. The common thread is verification: recompute every headline number by a second route, test what the arithmetic must produce before trusting what it did produce, tag every claim as sourced, inferred or assumed, and refuse to fill a gap with generic content.

**Verification and writing discipline.** These apply to every other skill in the folder.

| Skill | What it does | Why it exists |
|---|---|---|
| `numbers-integrity` | Nine passes run before any numbers-bearing document ships, including independent recomputation in a second tool, structural sanity tests (monotonicity, dominance, sign), citation provenance, regression across versions, and a check that corrections are made in the document instead of narrated inside it | A figure can match across the model, the memo and the deck and still be wrong |
| `writing` | A fabrication firewall, register rules, a pattern catalogue of machine-written prose, a measured voice profile and a lint script (`scripts/lint.py`) | Readers stop trusting text they think a model wrote, and invented specifics are worse than vagueness |
| `premortem` | Assumes a plan has already failed at a fixed date and writes the autopsy: ranked causes traced to the plan's own details, the load-bearing assumption, dated numeric tripwires | Before an irreversible commitment, the useful question is how it dies |
| `minto-framework` | Answer first, three reasons that are mutually exclusive and collectively exhaustive, then a line-by-line test of what each sentence adds | Board and credit papers get read once |

**Financial models.** Each builds a live Excel workbook with no hardcoded outputs, and each ships with a self-testing reconciliation sheet and a regression suite that must pass before the file goes anywhere.

| Skill | What it does | Why it exists |
|---|---|---|
| `solar-model` | A nine-sheet single-project model: MAT and loss carry-forward, a monthly debt schedule on the lender's own step-up blocks, CFADS-basis DSCR, DSRA, and a sensitivity grid where every scenario carries its own tax position | A scenario that computes tax differently from the model it varies is the commonest silent error in a project model |
| `solar-holdco-model` | Eleven sheets consolidating a holdco and its SPVs: vintage stacking, management-fee elimination, and a three-statement model whose balance sheet is built from drivers instead of plugged | A portfolio is not a single project multiplied, and a plugged balance sheet hides the year the equity plan runs out |
| `bess-model` | Prices a battery as a capacity lease, a share of the customer's verified saving, or a storage PPA, solved against whichever constraint actually binds | Usually the binding constraint is the lender's cover ratio, not the return threshold, and first drafts solve the wrong one |
| `solar-plus-storage-model` | A greenfield site where the array and the battery are designed together in one entity, each with its own tariff, consolidated with pooled tax | The transfer price between the two legs decides which one is carrying the other |
| `solar-acqui` | Prices an operating asset for acquisition: solves for what to pay at a return threshold, and separates what the asset is worth as it runs from what it is worth in our hands | An asking price invites you to report a return instead of setting one |
| `solar-debt-feasibility` | The bank-facing feasibility report around a model: DPR structure, security package, lender documentation | Credit committees read the report, not the spreadsheet |
| `solar-dpr` | A scheme-format Detailed Project Report for PM-KUSUM Component-A | The format is prescribed; deviating from it costs weeks |

**Legal.** Drafting and review positions under Indian company law, for discussion rather than as advice.

| Skill | What it does |
|---|---|
| `indian-pe-vc-legal-core` | SHA, SSA, inter-corporate loans, board composition, reserved matters, liquidation preference, waterfalls, Sections 185 and 186 |
| `indian-pe-vc-legal-compare` | Diffs two versions of any agreement and produces a colour-coded comparison document to take into the negotiation |
| `indian-pe-vc-legal-nda` | Pre-investment NDAs, including three-party intermediary structures and non-circumvention |
| `indian-pe-vc-legal-odi` | Outbound investment under FEMA and the ODI Rules 2022, and the three documents an AD bank asks for |
| `indian-solar-epc-legal` | EPC agreements, Project Development Agreements and ground-mount O&M: warranty taxonomy, PR guarantees, liability carve-outs, commissioning |

**Strategy and operations.**

| Skill | What it does |
|---|---|
| `cfo-advisor` | Treasury, liquidity, capital allocation and investor readiness for a distributed solar RESCO |
| `epc-business-model` | Vertical selection, go-to-market, working capital in a project business, and the valuation gap between EPC, IPP and trading |
| `financial-research` | Expectations investing, moat analysis, ROIC and capital allocation, for research written to a peer standard |
| `solar-jv-structuring` | Platform joint ventures: management fee design, phased scope, team cost |
| `solar-nbfc-partnership` | NBFC partnerships, including why a profit share through an SHA does not work for a listed counterparty and what to use instead |
| `resco-billing` | Monthly energy bills from inverter data, as a GST-exempt Bill of Supply, with a generation annexure and reconciliation |
| `disbursement-letter` | Bank disbursement applications against EPC invoices, with invoice computation and balance tracking |

Client names, counterparties, sites, lenders, bank accounts, registration numbers, addresses, file paths and personal details have been removed and replaced with placeholders. Where a worked example needed a real-looking subject I substituted an invented one. Model defaults (hurdle rates, debt terms, tariffs) are illustrative inputs, not offers. Public regulatory references stay as they are: MERC and SERC tariff orders, DISCOM names, and the PM-KUSUM scheme format are published material and the skills are no use without them.

## 2. `analytics/`: small, tested tools in Python, R and SQL

These were written with Claude in November 2026 for this repository. Each one reproduces an analysis I run on real projects (bill review, quotation review, plant performance and billing reconciliation), using synthetic data in place of client data.

| Folder | Language | Question it answers |
|---|---|---|
| `bill-review-python` | Python | What will solar actually save on this customer's bills? Back-solves the slab tariff from the bills (searching for the escalation factor when the published order is stale), verifies it to within Rs 1 on every bill, then computes savings bill by bill for three yield cases and the payback with and without subsidy |
| `quote-benchmark-r` | R (base R only) | Is this quotation fair? Places each line item inside a researched market range, scores the payment terms, sets a counter-offer and a walk-away price, and prints a payback sensitivity grid |
| `generation-sql` | SQL (SQLite) | Is the plant performing, and is the invoice right? Reconciles inverter energy to the billing meter, computes weather-corrected performance ratio, finds runs of underperforming sunny days with a gaps-and-islands query, tracks soiling and cleaning with a rolling window, and puts a rupee figure on the faults |

Each folder runs on its own and has tests:

```bash
cd analytics/bill-review-python && python bill_review.py sample_bills.json && python -m unittest
cd analytics/quote-benchmark-r  && Rscript quote_benchmark.R && Rscript test_quote_benchmark.R
cd analytics/generation-sql     && python seed.py && sqlite3 solar.db < queries.sql && python -m unittest
```

The SQL data set has three faults planted in it (an inverter trip, soiling, a meter under-recording) and the tests check that the queries find each one and nothing else.

## 3. `experiments/`: a pilot study

[Verification under pressure](experiments/verification-under-pressure/) tested whether a written verification procedure makes Claude Sonnet 5.5 and Haiku 5.5 more reliable on financial analysis when the inputs are flawed or adversarial. Both models were already close to perfect without help, so the study stopped after the pilot. The [pilot report](experiments/verification-under-pressure/PILOT_REPORT.md) sets out what was tested, what was found, what went wrong in the task design, and what to test next. Code, tasks and every pilot reply are in the folder.

The follow-on study, testing repeated pressure over several turns and hidden instructions acted on by agents, is proposed in [experiments/NEXT_STUDY_PROPOSAL.md](experiments/NEXT_STUDY_PROPOSAL.md).

## What I do not claim

I am not a software engineer. I write Python, R and SQL for analysis, and I have spent three decades accountable for large technology estates (core banking, card processing, payments, AML monitoring, the first cloud platform for payments in the Barclays group), but I have not built production systems myself.

## Rights

Shared for review. © 2026 Green2Green Enterprises Pvt Ltd. All rights reserved. No licence is granted to copy, modify or reuse this material; contact agr7116@gmail.com for any reuse.

## Contact

Ram Gopal · [LinkedIn](https://www.linkedin.com/in/ram-gopal) · agr7116@gmail.com
