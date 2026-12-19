# EPC Financial Model Specification Guide

## Model Structure Overview

A comprehensive EPC financial model should cover 60-84 months (5-7 years) with monthly granularity, enabling detailed cash flow analysis and working capital planning.

## Sheet 1: Assumptions

### Organization

Group all inputs into logical sections with clear headers:

```
GENERAL ASSUMPTIONS
- Model start date
- Initial equity capital
- Working capital line availability (month)
- Series A timing and amount (if applicable)

REVENUE ASSUMPTIONS
- Average system size (kW)
- Average EPC price (₹/kW)
- Average project value (calculated)
- O&M annual rate (₹/kW/year)
- O&M attach rate (%)
- EPC gross margin by year (Y1, Y2, Y3, Y5+)
- O&M gross margin (%)

PROJECT RAMP
- Quarterly project signing targets for each year
- Should show growth trajectory

OPERATING EXPENSES (MONTHLY)
- Payroll by category (founders, engineering, design, projects, sales, admin)
- Office & utilities
- Travel & conveyance
- Marketing
- Legal & compliance
- Insurance
- Miscellaneous
- Show progression Y1 → Y2 → Y3+

WORKING CAPITAL ASSUMPTIONS
- Customer payment milestones (advance %, delivery %, commissioning %, retention %)
- Vendor payment terms (advance %, balance timing)
- Project duration (days)
- Retention release period (months)
- Peak WC per project (₹)

CAPEX ASSUMPTIONS
- Item, amount, timing (month)
- Office setup, design software, vehicles, monitoring platform, etc.
```

### Formatting Standards

- **Blue text**: All input cells (user can modify)
- **Light blue fill**: Input cell backgrounds
- **Black text**: All formulas and calculations
- **Green text**: Cross-sheet references
- **Yellow fill**: Key assumptions needing attention

---

## Sheet 2: Monthly Model

### Row Structure

```
Row 1: Title
Row 3: Year headers (Y1, Y2, etc.)
Row 4: Month numbers (1-84)
Row 5: Period names (Mar-26, Apr-26, etc.)

PROJECTS (Rows 7-16)
- Projects Signed (Monthly) [INPUT - linked to ramp]
- Projects Signed (Cumulative)
- Projects Commissioned (Monthly) [3-month lag from signing]
- Projects Commissioned (Cumulative)
- MW Signed (Monthly)
- MW Signed (Cumulative)
- MW Commissioned (Monthly)
- MW Commissioned (Cumulative)
- O&M Portfolio (MW) [Cumulative commissioned × attach rate]

REVENUE (Rows 18-25)
- EPC Revenue - Advance (30%) [on signing]
- EPC Revenue - Delivery (30%) [1-month lag]
- EPC Revenue - Commissioning (35%) [3-month lag]
- EPC Revenue - Retention Release (5%) [9-month lag]
- Total EPC Revenue [SUM]
- O&M Revenue [Portfolio × rate / 12]
- TOTAL REVENUE [SUM]

COST OF GOODS SOLD (Rows 27-32)
- EPC COGS (Variable) [EPC Revenue × (1 - margin)]
- O&M COGS [O&M Revenue × 60%]
- TOTAL COGS [SUM]
- GROSS PROFIT [Revenue - COGS]
- Gross Margin % [IF check for divide by zero]

OPERATING EXPENSES (Rows 34-46)
- Payroll - Founders
- Payroll - Engineering
- Payroll - Design
- Payroll - Projects
- Payroll - Sales
- Payroll - Admin
- Office & Utilities
- Travel
- Marketing
- Legal & Insurance
- Miscellaneous
- TOTAL OPEX [SUM]

PROFITABILITY (Rows 48-56)
- EBITDA [Gross Profit - OPEX]
- EBITDA Margin %
- Depreciation [Cumulative Capex × 10% / 12]
- EBIT [EBITDA - Depreciation]
- Interest Expense [MAX(0, -Cash) × 11% / 12]
- PBT [EBIT - Interest]
- Tax (25%) [IF PBT > 0]
- NET PROFIT [PBT - Tax]

WORKING CAPITAL (Rows 58-63)
- Receivables (Retention) [Locked retention amount]
- Work-in-Progress [(Signed - Commissioned) × Peak WC]
- Payables [Prior month COGS × 15%]
- Net Working Capital [Receivables + WIP - Payables]
- Change in NWC [Current - Prior]

CASH FLOW (Rows 65-84)
- Net Profit [reference]
- Add: Depreciation [reference]
- Less: Change in NWC [reference]
- Operating Cash Flow [SUM]

- Capex [INPUT per schedule]
- Investing Cash Flow [-Capex]
- Cumulative Capex [Running total]

- Equity Infusion [INPUT per schedule]
- Debt Drawdown [Formula based on cash position]
- Debt Repayment [Formula based on cash position]
- Financing Cash Flow [SUM]

- NET CASH FLOW [OCF + ICF + FCF]
- Opening Cash [Prior closing]
- CLOSING CASH [Opening + Net]

- Debt Balance [Running total of draws - repayments]
```

### Key Formulas

**Projects Commissioned (3-month lag):**
```
=IF(month<=3, 0, [Projects_Signed_3_months_ago])
```

**EPC Revenue by Milestone:**
```
Advance:      =Projects_Signed × Project_Value × 0.30
Delivery:     =Projects_Signed_LastMonth × Project_Value × 0.30
Commissioning: =Projects_Signed_3MonthsAgo × Project_Value × 0.35
Retention:    =Projects_Signed_9MonthsAgo × Project_Value × 0.05
```

**O&M Revenue:**
```
=O&M_Portfolio_MW × 1000 × O&M_Rate_per_kW / 12
```

**Work-in-Progress:**
```
=(Cumulative_Signed - Cumulative_Commissioned) × Peak_WC_per_Project
```

**Debt Drawdown Logic:**
```
=IF(AND(month>=12, Prior_Cash<5000000), MIN(5000000, Max_Debt-Prior_Debt), 0)
```

---

## Sheet 3: Annual Summary

Roll up monthly data for quick reference:

```
OPERATIONAL METRICS
- Projects Signed [SUM of year]
- Projects Commissioned [SUM of year]
- MW Signed [SUM of year]
- MW Commissioned [SUM of year]
- O&M Portfolio (End) [Last month of year]

REVENUE (₹ Lakhs)
- EPC Revenue [SUM / 100000]
- O&M Revenue [SUM / 100000]
- Total Revenue [SUM / 100000]

PROFITABILITY (₹ Lakhs)
- Gross Profit [SUM / 100000]
- Gross Margin % [Total GP / Total Rev]
- Total OPEX [SUM / 100000]
- EBITDA [SUM / 100000]
- EBITDA Margin % [Total EBITDA / Total Rev]
- Net Profit [SUM / 100000]

CASH FLOW (₹ Lakhs)
- Operating Cash Flow [SUM / 100000]
- Capex [SUM / 100000]
- Closing Cash [Last month value / 100000]
```

---

## Sheet 4: Dashboard

Key metrics at a glance:

```
CUMULATIVE KPIs (Model Period)
- Total MW Commissioned
- Total EPC Revenue (₹ Cr)
- Total O&M Revenue (₹ Cr)
- Total Revenue (₹ Cr)
- Total Net Profit (₹ Cr)
- Final Cash Balance (₹ Cr)
- Total Equity Invested (₹ Cr)
- Cash Multiple (x)

BREAKEVEN ANALYSIS
- First Month of Positive EBITDA
- First Month of Positive Net Profit
- Months to Recover Initial Investment
```

---

## Sheet 5: Sensitivity Analysis

Test impact of key variables:

```
Variables to Test:
- EPC Price (₹/kW): -20%, -10%, Base, +10%, +20%
- EPC Gross Margin: -20%, -10%, Base, +10%, +20%
- Project Volume: -20%, -10%, Base, +10%, +20%
- Operating Expenses: -20%, -10%, Base, +10%, +20%
- Project Cycle Time: -20%, -10%, Base, +10%, +20%

Output Metrics:
- Year 5 EBITDA
- Year 5 Net Profit
- Final Cash Balance
- IRR on Equity
```

---

## Working Capital Deep Dive

### Payment Timing Model

**Standard C&I Payment Terms: 30-30-35-5**

| Milestone | % | Timing | Cash Impact |
|-----------|---|--------|-------------|
| Advance | 30% | Day 0 (signing) | +Cash |
| Delivery | 30% | Day 30 | +Cash |
| Commissioning | 35% | Day 90 | +Cash |
| Retention | 5% | Day 270-360 | +Cash (delayed) |

**Vendor Payment Obligations**

| Component | % of Cost | Payment Timing |
|-----------|-----------|----------------|
| Modules (60%) | 20% advance | Day 0 |
| Modules (60%) | 80% balance | Day 60 |
| Inverters (15%) | 30% advance | Day 0 |
| Inverters (15%) | 70% balance | Day 45 |
| Installation (25%) | Weekly | Days 30-90 |

### Peak Exposure Calculation

For a ₹2.5 Cr project (500 kW × ₹50,000):

```
By Day 60:
Customer received: ₹75L (advance) + ₹75L (delivery) = ₹1.50 Cr
Vendor committed: ₹2.55 Cr
Gross gap: ₹1.05 Cr
After staging/negotiation: ₹55L peak exposure
```

### Concurrent Project Stacking

For 5 MW/year run rate:
- 10 projects of 500 kW each
- 3-4 running simultaneously at different stages
- Project A at Day 60: ₹55L exposure
- Project B at Day 45: ₹40L exposure
- Project C at Day 30: ₹25L exposure
- Project D at Day 75: ₹20L exposure
- **Total simultaneous: ₹1.4-1.8 Cr**

Add 25% buffer → **₹1.8-2.2 Cr WC requirement**

---

## Model Validation Checklist

Before delivering the model:

- [ ] All formulas calculate correctly (no #REF!, #DIV/0!, etc.)
- [ ] Input cells are blue text on light blue background
- [ ] All assumptions are in Assumptions sheet (no hardcodes in Monthly)
- [ ] Revenue timing matches payment milestone logic
- [ ] WIP calculation reflects project lifecycle
- [ ] Cash flow ties to balance sheet movements
- [ ] Annual summary ties to monthly totals
- [ ] Sensitivity scenarios are reasonable ranges
- [ ] Model extends for full planning period (60-84 months)
- [ ] Headers frozen for navigation
- [ ] Column widths appropriate for readability
