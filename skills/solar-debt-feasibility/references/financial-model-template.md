# Financial Model Template for Solar Project Debt Feasibility

## Overview

This reference provides guidance on building financial projections for solar debt feasibility reports. Banks expect clear, conservative, and internally consistent financial projections.

## Key Input Parameters

### Project Parameters
```
Capacity (MW): [User Input]
Project Cost (₹ Cr/MW): 2.5-3.5 (rooftop), 2.8-4.0 (ground-mounted)
Total Project Cost (₹ Cr): Capacity × Cost per MW
Construction Period: 6-12 months
Project Life: 25 years
```

### Generation Parameters
```
Annual Generation (kWh/kWp): 1,400-1,800 (rooftop), 1,600-2,000 (ground-mounted)
CUF (%): Generation ÷ (8760 × 1000) × 100
Degradation Rate: 0.5-0.7% per annum
Auxiliary Consumption: 0.5-1.0%
```

### Revenue Parameters
```
PPA Tariff (₹/kWh): 3.50-5.00 (Year 1)
Escalation Rate: 0-3% per annum
Contract Tenure: 10-25 years
```

### Cost Parameters
```
O&M Cost (₹ Lakhs/MW/year): 4-6 (rooftop), 3-5 (ground-mounted)
O&M Escalation: 3-5% per annum
Insurance (% of asset value): 0.15-0.25%
```

### Financing Parameters
```
Debt (% of Project Cost): 70-80%
Equity (% of Project Cost): 20-30%
Interest Rate: 9-12% p.a.
Loan Tenure: 10-15 years
Moratorium: 6-12 months
Repayment: Equal principal (typical) or EMI
```

### Tax Parameters
```
Corporate Tax Rate: 25.17%
Depreciation Method: Written Down Value
Depreciation Rate: 40% (Year 1 - Accelerated), 5.28% (subsequent years)
MAT Rate: 15% (if applicable)
```

## Revenue Projection Model

### Year 1 Revenue
```
Revenue (₹ Cr) = Capacity (MW) × Generation (kWh/kWp) × 1000 × PPA Tariff (₹/kWh) ÷ 10,00,00,000
```

### Subsequent Years
```
Generation Year N = Generation Year 1 × (1 - Degradation Rate)^(N-1)
Tariff Year N = Tariff Year 1 × (1 + Escalation Rate)^(N-1)
Revenue Year N = Capacity × Generation Year N × 1000 × Tariff Year N ÷ 10,00,00,000
```

### Example: 25 MW Portfolio
| Year | Capacity (MW) | Generation (kWh/kWp) | Tariff (₹/kWh) | Revenue (₹ Cr) |
|------|---------------|---------------------|----------------|----------------|
| 1 | 10 | 1,750 | 4.00 | 7.00 |
| 2 | 20 | 1,750 | 4.00 | 14.00 |
| 3 | 25 | 1,741 | 4.00 | 17.41 |
| 4 | 25 | 1,733 | 4.00 | 17.33 |
| 5 | 25 | 1,724 | 4.00 | 17.24 |

Note: Assumes capacity ramp-up in Years 1-3, then steady state.

## Cost Projection Model

### Operating Costs
```
O&M Cost Year N = O&M Cost Year 1 × (1 + O&M Escalation)^(N-1)
Insurance Year N = (Asset Value Year N) × Insurance Rate
Total OpEx = O&M + Insurance + Platform Overheads
```

### Platform Overheads (for distributed portfolios)
```
Personnel Costs: ₹60-200 Lakhs/year (scales with portfolio size)
Office & Admin: ₹20-50 Lakhs/year
Technology & Monitoring: ₹10-30 Lakhs/year
Travel & Marketing: ₹10-30 Lakhs/year
```

### Example: 25 MW Portfolio (Steady State)
| Cost Component | ₹ Crores | % of Revenue |
|----------------|----------|--------------|
| O&M Costs | 1.38 | 8% |
| Insurance | 0.19 | 1% |
| Platform Overheads | 1.50 | 9% |
| **Total Operating Costs** | **3.07** | **18%** |

## Depreciation Schedule

### Accelerated Depreciation (if claimed)
```
Year 1: 40% of Asset Value
Year 2 onwards: 5.28% of Written Down Value (WDV)
WDV Year N = WDV Year N-1 × (1 - 5.28%)
```

### Straight Line Method (for simpler projections)
```
Annual Depreciation = Asset Value ÷ Useful Life (25 years)
Rate = 4% per annum
```

### Example: ₹75 Cr Asset
| Year | Opening WDV | Depreciation | Closing WDV |
|------|-------------|--------------|-------------|
| 1 | 75.00 | 30.00 (40%) | 45.00 |
| 2 | 45.00 | 2.38 (5.28%) | 42.62 |
| 3 | 42.62 | 2.25 | 40.37 |
| 4 | 40.37 | 2.13 | 38.24 |
| 5 | 38.24 | 2.02 | 36.22 |

## Debt Service Schedule

### Loan Parameters
```
Loan Amount: ₹50 Cr
Interest Rate: 10.5% p.a.
Tenure: 10 years
Moratorium: 6 months
Disbursement: Tranche-based (linked to MW commissioning)
```

### Equal Principal Repayment
```
Annual Principal = Loan Amount ÷ Tenure
Interest Year N = Outstanding Balance × Interest Rate
Total Debt Service = Principal + Interest
```

### Example Schedule
| Year | Opening Balance | Principal | Interest | Total Service | Closing Balance |
|------|-----------------|-----------|----------|---------------|-----------------|
| 1 | 50.00 | 5.00 | 5.25 | 10.25 | 45.00 |
| 2 | 45.00 | 5.00 | 4.73 | 9.73 | 40.00 |
| 3 | 40.00 | 5.00 | 4.20 | 9.20 | 35.00 |
| 4 | 35.00 | 5.00 | 3.68 | 8.68 | 30.00 |
| 5 | 30.00 | 5.00 | 3.15 | 8.15 | 25.00 |

## Projected Profit & Loss

### Template (Steady State Year)
| Particulars | Amount (₹ Cr) | % of Revenue |
|-------------|---------------|--------------|
| Revenue from Operations | X | 100% |
| Less: O&M Costs | Y | a% |
| Less: Insurance | Z | b% |
| Less: Platform Overheads | W | c% |
| **EBITDA** | **X-Y-Z-W** | **d%** |
| Less: Depreciation | D | e% |
| **EBIT** | **EBITDA-D** | **f%** |
| Less: Interest | I | g% |
| **PBT** | **EBIT-I** | **h%** |
| Less: Tax @ 25% | T | i% |
| **PAT** | **PBT-T** | **j%** |

### Typical Margin Profile (Steady State)
| Metric | Range |
|--------|-------|
| EBITDA Margin | 75-85% |
| EBIT Margin | 50-65% |
| PBT Margin | 30-45% |
| PAT Margin | 22-35% |

## Cash Flow Projections

### Operating Cash Flow
```
EBITDA
- Working Capital Changes
- Taxes Paid
= Cash Flow from Operations
```

### Free Cash Flow to Firm (FCFF)
```
EBITDA
- Taxes (adjusted for interest tax shield)
- CapEx
- Working Capital Changes
= FCFF
```

### Free Cash Flow to Equity (FCFE)
```
FCFF
- Interest Payment
- Principal Repayment
+ New Debt
= FCFE
```

## Key Ratios for Banks

### Debt Service Coverage Ratio (DSCR)
```
DSCR = (EBITDA - Taxes) ÷ (Principal + Interest)
Minimum Required: 1.20x
Comfortable: 1.40-1.60x
```

### Interest Coverage Ratio (ICR)
```
ICR = EBIT ÷ Interest
Minimum Required: 1.50x
Comfortable: 2.00x+
```

### Debt to Equity Ratio
```
D/E = Total Debt ÷ Total Equity
Maximum Allowed: 2.33x (70:30)
```

### Current Ratio
```
Current Ratio = Current Assets ÷ Current Liabilities
Minimum Required: 1.10x
```

### Example Ratio Projections
| Year | DSCR | ICR | D/E |
|------|------|-----|-----|
| 1 | 1.05 | 1.80 | 2.33 |
| 2 | 1.35 | 2.20 | 1.80 |
| 3 | 1.55 | 2.80 | 1.33 |
| 4 | 1.65 | 3.20 | 0.92 |
| 5 | 1.75 | 3.80 | 0.56 |

## IRR Calculation

### Project IRR (Pre-tax)
```
Cash Flows:
Year 0: -Project Cost
Year 1-25: EBITDA - Taxes - Working Capital Changes
IRR = Rate where NPV = 0
Typical Range: 12-18%
```

### Equity IRR (Post-tax)
```
Cash Flows:
Year 0: -Equity Investment
Year 1-N: FCFE (after debt service)
IRR = Rate where NPV = 0
Typical Range: 15-25%
```

### Payback Period
```
Simple Payback = Equity Investment ÷ Annual Cash Flow to Equity
Typical Range: 4-7 years
```

## Sensitivity Analysis

Banks expect sensitivity analysis on key variables:

### Scenarios to Model
| Variable | Base Case | Downside | Upside |
|----------|-----------|----------|--------|
| Generation | 1,750 kWh/kWp | 1,575 (-10%) | 1,925 (+10%) |
| Tariff | ₹4.00/kWh | ₹3.60 (-10%) | ₹4.40 (+10%) |
| Project Cost | ₹3.0 Cr/MW | ₹3.3 (+10%) | ₹2.7 (-10%) |
| Interest Rate | 10.5% | 12.0% (+150bps) | 9.0% (-150bps) |

### Break-Even Analysis
```
Break-Even Generation = (Fixed Costs + Debt Service) ÷ PPA Tariff
Break-Even CUF = Break-Even Generation ÷ (Capacity × 8760 × 1000)
```

## LCOE Calculation

Levelized Cost of Energy (LCOE) helps assess project viability:

```
LCOE = (Total Life Cycle Costs) ÷ (Total Life Cycle Generation)

Where:
Total Life Cycle Costs = Project Cost + NPV of O&M + NPV of Replacement Costs
Total Life Cycle Generation = Sum of Annual Generation (with degradation)
```

### Typical LCOE (2025-26)
- Rooftop Solar: ₹2.50-3.50/kWh
- Ground-mounted: ₹2.00-3.00/kWh

For project to be viable: PPA Tariff > LCOE + Required Margin

## Working Capital Requirements

### Receivables
```
Receivable Days: 30-45 days
Receivables = (Annual Revenue ÷ 365) × Receivable Days
```

### Payables
```
Payable Days: 30-60 days
Payables = (Annual OpEx ÷ 365) × Payable Days
```

### DSRA (Debt Service Reserve Account)
```
DSRA = 3-6 months of debt service
Funded from: Equity or initial debt tranche
```

## Red Flags for Banks

Avoid these in financial projections:

1. **DSCR < 1.2x** in any year
2. **Negative operating cash flow** post-commissioning
3. **Generation assumptions above 90th percentile** for location
4. **O&M costs below market** (< ₹3.5 Lakhs/MW/year)
5. **No contingency in project cost**
6. **100% capacity operational in Year 1** (unrealistic)
7. **No degradation assumed**
8. **Interest rate assumptions too low** (< 9%)

## Presentation Tips

1. **Round numbers appropriately**: Use ₹ Lakhs for costs < ₹1 Cr, ₹ Cr for larger amounts
2. **Show assumptions clearly**: Separate assumptions table
3. **Maintain consistency**: Same assumptions throughout all tables
4. **Include notes**: Explain any unusual items
5. **Provide Excel model**: As annexure with formulas visible
