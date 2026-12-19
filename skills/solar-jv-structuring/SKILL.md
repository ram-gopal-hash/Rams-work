---
name: solar-jv-structuring
description: "Structure, model, and document Solar/Renewable Energy Joint Ventures for Green2Green. Use this skill whenever the user needs help with: Solar JV proposals or MoUs, platform partnership structuring (100MW to 1GW), management fee design in JV context, financial modelling for solar platforms (DSCR, EBITDA, depreciation scenarios), equity + MSA fee structures for renewable JVs, Phase I/II scope design (IPP, EPC, BESS, green hydrogen), team structure and cost modelling for solar platforms, or legal terms for solar operating partnership agreements. Also trigger for: 'JV partner proposal', 'solar platform structuring', 'operating partner arrangement for renewables', '100MW platform', 'renewable energy partnership', 'DSCR analysis for solar JV'. For NBFC-specific partnerships use the solar-nbfc-partnership skill instead."
---

# Solar JV Structuring Skill — Green2Green

## Context

Green2Green is building a solar platform targeting 100 MW immediately and 1 GW by 2030. This skill covers structuring JV partnerships with financial/strategic partners (e.g. maritime, infrastructure, or NBFC co-investors) who bring capital while Green2Green brings operational expertise and project pipeline.

For NBFC-specific partnerships (equity + MSA structure with listed/unlisted NBFCs), use the **solar-nbfc-partnership** skill which covers that in depth. This skill focuses on the broader solar platform JV — project companies, operating partnerships, and the financial model underpinning them.

---

## 1. JV Structure Framework

### The Two-Layer Model
```
Layer 1 — Equity Participation:
  Green2Green holds [X]% equity in platform/holdco
  Reflects: technology, pipeline, relationships, team, capital
  Returns: Dividends + exit proceeds (performance-dependent)

Layer 2 — Management Services Agreement (MSA):
  Green2Green receives annual management fee for operational services
  Covers: dedicated team, office, compliance, BD, asset management
  Returns: Fixed fee (service-based, not profit participation)
```

**Critical framing — no double-dipping:**
- Fee = fair market compensation for services rendered (6-10% of EBITDA, industry standard)
- Equity = performance-dependent upside if platform scales and exits successfully
- Without the fee: Green2Green cannot afford full-time senior team dedication
- Without the equity: Green2Green has no incentive to maximise platform value beyond collecting fees
- This structure mirrors utility O&M contracts: operators get paid for services AND retain equity in assets

---

## 2. Management Fee Structure

### Standard Terms
| Component | Structure | Notes |
|-----------|-----------|-------|
| Base Management Fee | ₹[X] Cr/year, indexed 5% p.a. | Covers 10-12 FTE + overhead |
| Performance Incentive | Up to ₹[Y] Cr/year | Triggered by EBITDA targets, DSCR >1.50x, on-time delivery |
| Reimbursable Expenses | Direct project costs | Regulatory approvals, travel, consultants — invoiced with documentation |

### Fee Sizing Benchmarks
- Industry range: 5-12% of EBITDA for operational JV partners
- Typical for full-service operations (CEO, CFO, engineers, BD): 6-10% of EBITDA
- For 100 MW platform at ₹44-56 Cr EBITDA: fee range ₹3.0-5.5 Cr/year
- Recommended Year 1: ₹3.0-3.5 Cr base + ₹0.5-1.0 Cr performance incentive

### Three Wording Options (from least to most detailed)
**Concise version:**
> "Green2Green shall receive annual management fee of ₹[X] crore (indexed 5% p.a.) for exclusive, full-time operational oversight covering: dedicated CEO, CFO, COO, and core management team (10-12 FTE); office operations, legal, and compliance infrastructure; project origination, vendor coordination, and asset management; strategic planning and board support."

**Detailed version:** Include service scope table, fee calculation methodology, annual review clause, and reimbursable expenses definition.

**No-double-dipping clarity statement:**
> "Management Fee = fair market compensation for Green2Green's operational team and services. Equity Returns = performance-dependent upside accruing only if platform achieves financial targets. Green2Green's equity stake incentivises them to maximise platform value beyond just collecting fees."

---

## 3. Platform Financial Model (100 MW Base Case)

### Key Assumptions
| Parameter | Value | Notes |
|-----------|-------|-------|
| Capacity | 100 MW | Ground-mounted or C&I rooftop mix |
| Project Cost | ₹3.0 Cr/MW | EPC inclusive, 2025-26 benchmark |
| Total Project Cost | ₹300 Cr | |
| Debt:Equity | 70:30 | ₹210 Cr debt, ₹90 Cr equity |
| PPA Tariff | ₹3.50-4.00/kWh | C&I segment |
| Annual Generation | 1,750 kWh/kWp | CUF ~20%, ground-mount |
| O&M Cost | ₹250/kW/year | = ₹2.5 Cr for 100 MW — industry standard |
| Interest Rate | 10.5% p.a. | Typical project finance rate |
| Loan Tenure | 13 years | |
| Depreciation | 40% WDV Year 1 | Accelerated depreciation |

### Revenue (Steady State — 100 MW commissioned)
```
Annual Generation = 100,000 kW × 1,750 kWh/kWp = 175 MU (million units)
Revenue at ₹3.85/kWh = ₹67.4 Cr/year (blended tariff assumption)
```

### EBITDA Build (Steady State)
| Line Item | ₹ Crore | % Revenue |
|-----------|---------|-----------|
| Revenue | 58.25 | 100% |
| O&M (₹250/kW) | 2.50 | 4.3% |
| Insurance (0.25% of asset) | 0.75 | 1.3% |
| Platform Overheads | 1.76 | 3.0% |
| **EBITDA** | **53.24** | **91.4%** |

**Note on O&M:** ₹250/kW/year (= ₹2.5 Lakh/MW/year) is the validated industry standard. Do not use ₹7.5 Lakh/MW — that figure is incorrect and will overstate costs significantly.

### DSCR Analysis
| Scenario | EBITDA (₹ Cr) | Debt Service (₹ Cr) | DSCR |
|----------|--------------|---------------------|------|
| Base (₹4.00/kWh) | 55.75 | 24.10 | 2.31x |
| Conservative (₹3.85/kWh) | 53.24 | 24.10 | 2.21x |
| Stress (₹3.50/kWh, +10% OpEx) | 46.50 | 24.10 | 1.93x |
| Minimum (downside) | 40.00 | 24.10 | 1.66x |

Lender minimum requirement: 1.20x. All scenarios comfortably exceed threshold.

### Depreciation Scenarios — Key Insight
The difference between 40% AD and 20% WDV depreciation does NOT significantly affect project FCF (difference ≈ ₹2.6 Cr over 5 years). This is because:
- Higher depreciation → lower net profit → lower depreciation add-back in FCF
- These effects largely offset each other at project level
- **The real difference is tax efficiency for the equity investor/partner** — ₹75 Cr more in tax deductions available under 40% AD scenario
- Both scenarios show identical DSCR (1.84x) — lenders are indifferent
- Choice of depreciation method should be driven by partner's tax position, not project cash flow

---

## 4. Platform Cost Model (Team & Overhead)

### Year 1 Team Structure (10-12 FTE)
| Role | Count | Annual CTC (₹ Lakhs) |
|------|-------|----------------------|
| CEO | 1 | 60-80 |
| CFO | 1 | 50-65 |
| BD Lead | 1 | 40-55 |
| Project Managers | 2 | 35-45 each |
| Engineers | 2-3 | 25-35 each |
| Finance/Compliance | 1 | 25-30 |
| Admin/Support | 1-2 | 12-18 each |
| **Total Payroll** | **~11** | **~₹1.10-1.30 Cr** |

### Total Annual Platform Cost (₹1.76 Cr)
| Category | ₹ Lakhs/Year |
|----------|--------------|
| Payroll (11 FTE) | 110-130 |
| Premises (Andheri East, 720 sqft) | 8.82 |
| Utilities & IT | 6.00 |
| Professional Services (CA, CS, compliance) | 12.00 |
| Travel (60 trips/year) | 15.00 |
| Marketing & BD | 6.00 |
| Legal Fees (PPAs, EPC, FI docs) | 6.00 |
| PF & Gratuity | ~12.00 |
| **Total** | **~₹176 Lakhs = ₹1.76 Cr** |

**Scalability:** ₹1.76 Cr fixed cost base supports 100 MW → 1 GW growth — cost per MW falls from ₹1.76 Lakh/MW to ₹0.18 Lakh/MW at scale.

---

## 5. Scope of Engagement (Phase I & II)

### Phase I (Years 1-3)
- IPP (Independent Power Producer) — solar rooftop and ground-mount
- In-house EPC capability development
- Energy trading and portfolio optimisation

### Phase II (Years 3-5)
- BESS (Battery Energy Storage Systems) and hybrid projects
- EV charging infrastructure
- **Green Hydrogen Production:**
  - Electrolyzer deployment (20 MW scale)
  - Industrial offtake (hydrogen for refining, fertilisers, steel)
  - Mobility applications (hydrogen refueling stations)
  - Revenue potential: ₹15-20 Cr/year per 20 MW electrolyzer
  - IRR: 15-18% with PLI and National Hydrogen Mission incentives
  - Timeline: Year 3 pilot → Year 5 scale-up
- CBG, biochar, waste-to-energy (selective)

### 1 GW Vision by 2030
```
100 MW (Year 1-2) → 250 MW (Year 3) → 500 MW (Year 4-5) → 1 GW (Year 6-7)
Each phase adds: new EPC contracts, additional SPVs, expanded team
Platform value progression mirrors EPC → IPP/RESCO → Integrated RE platform
Multiple progression: 5x → 10x → 12-18x EV/EBITDA
```

---

## 6. MoU / Term Sheet Key Terms

### Governance
- Board representation proportional to equity (minimum 1 nominee + 1 observer for Green2Green)
- Reserved matters requiring both parties: budget, debt, new verticals, key hires, M&A
- Credit/investment committee for project approvals above threshold

### Commercial Terms Checklist
- [ ] Equity stake % and mechanism (fresh capital, sweat equity, earnout)
- [ ] Management fee: base amount, indexation rate, payment frequency
- [ ] Performance incentive: trigger metrics, cap, measurement period
- [ ] Reimbursable expenses: definition, documentation, payment terms
- [ ] Exclusivity: Green2Green dedicates full-time to this platform
- [ ] Non-compete: Green2Green does not operate competing solar platforms
- [ ] Exit: put/call options, ROFR, tag-along, drag-along, lock-in period

### Common Negotiation Points
- **Equity %:** Negotiate based on pipeline value, not just capital. Green2Green's relationships and operational capability should be ascribed value.
- **Fee vs equity trade-off:** Higher base fee → lower equity ask is defensible; lower fee → higher equity ask requires trust in exit timeline
- **Earnout structure:** Equity stake that vests against MW commissioned milestones — aligns incentives, reduces upfront dilution risk for partner
- **Green hydrogen:** Include as Phase II option but not obligation — gives partner upside without locking in uncertain technology economics

---

## 7. Output Standards

### Every JV document must include:
- Deal snapshot table (investment amounts, stake %, fees)
- Pre/post shareholding tables
- DSCR analysis across base, stress, and downside scenarios
- Management fee justification with market comparables
- Clear separation of equity returns vs service fees
- Implementation roadmap with go/no-go milestones

### Default formats:
- Proposal/MoU: `.docx`
- Financial model: `.xlsx` (formula-based — use the **solar-holdco-model** skill for the full model)
- Presentation: `.pptx`

### Disclaimer:
All JV proposals and financial models require review by qualified legal and financial professionals before use in formal negotiations or submissions.
