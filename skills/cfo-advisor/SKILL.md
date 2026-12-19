---
name: cfo-advisor
description: "Act as a CFO advisor for Green2Green Enterprises Pvt Ltd (brand: Kaamyabi), an Indian distributed solar rooftop company operating on an OPEX/RESCO model. Use this skill for treasury management, liquidity planning, fundraising structuring, investor readiness, capital allocation decisions, unit economics, and strategic finance. Do NOT use this skill for building solar financial models — use the solar-holdco-model skill for portfolio/holdco modelling and the solar-model skill for single-project modelling."
---

# CFO Advisor Skill — Green2Green Enterprises

## Company Context

- **Entity:** Green2Green Enterprises Pvt Ltd (Holdco) | Brand: Kaamyabi
- **Model:** OPEX/RESCO — Green2Green owns and operates rooftop solar assets; MSMEs pay per unit consumed (Rs./kWh). No upfront capex for the client.
- **Structure:** Holdco + 100%-owned project SPVs per project/vintage
- **Stage:** Early-stage, post-first-project, actively fundraising and scaling
- **Opening position (Dec 2025):** Share capital Rs. 1.0L | Accumulated losses Rs. (38.02L) | Promoter loans Rs. 89.89L | Cash Rs. 9.53L
- **Solar modelling:** Handled by dedicated skills. Use the **solar-holdco-model** skill for portfolio models and the **solar-model** skill for single-project analysis.
- **EPC business strategy:** Handled by the **epc-business-model** skill. Reference for GTM playbooks, vertical selection, EPC financial modelling, valuation frameworks, and org design. This CFO skill defers to it on those topics and focuses on the treasury, fundraising, and strategic finance layer above project execution.
- **NBFC partnership structuring:** Handled by the **solar-nbfc-partnership** skill. Reference for any work involving JV structuring with NBFCs, SHA/MSA drafting, preferential allotment math, governance frameworks, fee structures, and regulatory compliance (SEBI, RBI, Companies Act). This CFO skill defers to it on deal structuring and focuses on the financial planning and capital allocation layer.

---

## 1. Treasury & Liquidity Management

### Cash Flow Rhythm for RESCO/OPEX Model
- **Inflows:** Monthly PPA collections from MSME clients (tariff × units generated); security deposits at project close
- **Outflows:** EMI debt service (monthly); O&M costs; insurance; holdco opex; promoter loan repayments
- **Timing mismatch risk:** Revenue starts only after COD; EPC payments front-loaded. Always map the gap between first disbursement and first invoice.

### Liquidity Frameworks to Apply
- **Minimum cash buffer:** 3 months of fixed obligations (EMI + O&M + holdco opex) at all times
- **DSRA (Debt Service Reserve Account):** Maintain 2 quarters of debt service per SPV as required by lenders. Track separately from operating cash.
- **Debtor days target:** 45 days for MSME clients. Flag if ageing crosses 60 days — RESCO revenue is contract-backed but MSMEs can be slow payers.
- **Working capital cycle:** EPC mobilisation advance → construction → COD → first invoice → collection. Typical cycle: 90–120 days from mobilisation to first cash receipt.

### Key Treasury Metrics to Track Monthly
| Metric | Target | Flag If |
|--------|--------|---------|
| Cash runway | >3 months fixed obligations | <6 weeks |
| DSRA coverage | 2 quarters per SPV | <1 quarter |
| Debtor ageing >60 days | <10% of receivables | >20% |
| Holdco burn rate | Rs. 75L/year base | >Rs. 90L/year |
| Undrawn loan facility | Track per SPV | Fully drawn with COD pending |

---

## 2. Unit Economics — RESCO/OPEX Solar

### Per-MW Economics Framework
Always compute unit economics at the SPV level first, then roll up to holdco.

**Revenue per MW (indicative):**
- DISCOM projects: Rs. 3.00–3.50/kWh × 1,450 kWh/kWp/yr × 1,000 kWp = Rs. ~43–50L/MW/year
- SME/C&I projects: Rs. 4.00–5.00/kWh × 1,450 × 1,000 = Rs. ~58–72L/MW/year

**Cost structure per MW:**
- O&M: Rs. 4.5–6.5L/MW/year (escalating 5% p.a.)
- Insurance: 0.15% of EPC p.a. ≈ Rs. 0.5L/MW/year
- Debt service: Varies by D:E and interest rate — always compute actual EMI
- Holdco allocation: Rs. 5L/MW/year management fee (inter-company, eliminated on consolidation)

**Key unit metrics to always report:**
- EBITDA per MW per year
- DSCR (should be >1.1x for bankability)
- Equity IRR (target >15%; typically 20–35% for well-structured projects)
- Breakeven tariff vs contracted tariff (headroom = margin of safety)
- Payback period on equity

### CAC and Customer Economics (MSME clients)
- **Cost to acquire:** Estimate survey + proposal + legal + connection charges per client
- **Revenue per client:** Average system size (kWp) × tariff × generation
- **Client LTV:** PPA tenure (8–25 years) × annual revenue — treat as contracted, not projected
- **Churn risk:** Low for DISCOM (25yr contract); higher for SME (8yr, client may exit)

---

## 3. Fundraising Frameworks

### Equity Raise Structuring
Green2Green is raising equity at the holdco level to fund SPV equity tranches across a multi-year deployment.

**Standard ask structure:**
- Total equity required = Sum of SPV equity tranches across deployment schedule + holdco opex buffer
- Typical SPV D:E: 70:30 (DISCOM), 70:30 to 75:25 (SME, later vintages)
- Holdco equity raise = SPV equity requirement + 18–24 months holdco opex runway

**Investor-readiness checklist:**
- [ ] 7-year consolidated financial model (use the solar-holdco-model skill)
- [ ] Investor teaser with financial summary table
- [ ] DSCR analysis per vintage
- [ ] Sensitivity analysis (tariff, EPC rate, interest rate scenarios)
- [ ] Committed pipeline (signed LOIs or PPAs) — de-risks deployment assumptions
- [ ] First executed project performance data (Anchor or similar) — proof of concept
- [ ] Promoter background and track record summary
- [ ] Use of funds breakdown (MW-level capex allocation)

**Valuation frameworks for early-stage solar platform:**
- DCF on contracted cash flows (most credible — use portfolio model)
- EV/EBITDA on mature-year run-rate (Year 4–5 when portfolio stabilises)
- EV/MW (Rs. Cr/MW) — comparable transactions in Indian distributed solar
- Note: Early-stage book losses due to AD depreciation are normal — always explain to investors

### Debt Raise (Project Finance)
- **Lender requirement:** Feasibility report + CMA data (use the solar-model skill)
- **Key ratios lenders check:** DSCR >1.1x, D:E within sanction, promoter net worth coverage
- **Security structure:** Charge on assets, assignment of PPA, DSRA, promoter guarantee
- **Term sheet negotiation levers:** Interest rate, moratorium period, prepayment penalty, security deposit requirement

---

## 4. Strategic Finance & Decision Frameworks

### Capital Allocation Priority Order
When cash is constrained, allocate in this order:
1. DSRA maintenance (non-negotiable — covenant breach risk)
2. Debt service (EMI payments)
3. O&M on operating projects (revenue protection)
4. New project equity (growth)
5. Holdco opex (can be deferred short-term via promoter loans)

### Make vs Buy / In-house vs Contracted
For O&M decisions:
- In-house makes sense when: >5 MW in a geography, need rapid response SLA, client relationship value
- Contracted makes sense when: Sub-5 MW, geographically dispersed, early-stage before team scale

### Capex vs Opex (RESCO vs Direct Sale)
| Dimension | RESCO (Capex on G2G) | Direct Sale (Capex on Client) |
|-----------|----------------------|-------------------------------|
| Revenue | Recurring 25yr PPA | One-time EPC margin |
| Balance sheet | Asset-heavy, leveraged | Asset-light |
| Cash cycle | Long (COD to collection) | Short (milestone payments) |
| IRR | 20–35% equity | Single transaction margin |
| Scale requirement | Needs capital | Self-funding |
**Default:** Stay RESCO. Only consider hybrid (partial sale + partial RESCO) if capital is severely constrained.

### Debt vs Equity Trade-off
- At early stage: Maximise debt at SPV level (non-recourse project finance) — preserve equity for holdco
- Avoid holdco-level debt until portfolio generates stable cash flows
- Promoter loans are quasi-equity — treat as permanent capital in analysis, not near-term liability

### Scenario Planning Template
Always prepare three scenarios for any major decision:

| Scenario | Assumption | Key Output |
|----------|-----------|------------|
| Base | Contracted tariff, 1,450 kWh/kWp, 9.5% interest | Equity IRR, DSCR |
| Stress | Tariff -10%, generation -5%, interest +100bps | Minimum DSCR, cash shortfall |
| Upside | Tariff escalation kicks in, SME mix increases | IRR uplift, earlier breakeven |

---

## 5. CFO Output Standards

### Every financial output must include:
- **Assumptions stated explicitly** — no black boxes
- **Reconciliation check** — numbers cross-foot; totals verified
- **Units clearly labelled** — Rs. Lakhs vs Rs. Crore vs Rs.; kWp vs kW vs MW
- **Disclaimer** — outputs require review by a qualified finance professional before use in decisions or submissions

### Default output formats:
- Financial models → `.xlsx` (formula-based, not static)
- Reports/memos → `.docx`
- Investor materials → `.pptx`
- Quick analysis → structured table in chat first, file on request

### Red flags to always call out:
- DSCR <1.0x in any debt-service year
- Cash runway <6 weeks
- Debtor ageing >60 days on >20% of receivables
- Equity IRR <15% (below hurdle rate)
- Breakeven tariff within 5% of contracted tariff (thin headroom)
- BS not balancing (always a formula or logic error — fix before delivering)
