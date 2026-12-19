# Fee Structures Reference

## Base Management Fee

### Calculation Methodology

**Formula**:
```
Base Fee = AUM × Fee Rate

Where:
- AUM = Average Assets Under Management for the period
- Fee Rate = 1.5% to 2.0% per annum (negotiated)
```

**AUM Calculation Options**:

1. **Simple Average**:
   ```
   AUM = (Opening AUM + Closing AUM) ÷ 2
   ```

2. **Daily Average** (more accurate):
   ```
   AUM = Sum of daily AUM ÷ Number of days in period
   ```

3. **Weighted Average** (accounts for disbursement timing):
   ```
   AUM = Σ (Principal Outstanding × Days Outstanding) ÷ Days in Period
   ```

**Recommendation**: Use daily average for quarterly calculation; simpler methods acceptable for annual true-up.

### Payment Mechanics

```
Payment Frequency: Quarterly in arrears
Due Date: 15th of month following quarter-end
Invoice: Kaamyabi to submit with AUM calculation
Verification: Company to verify within 7 days
Dispute Resolution: Escalate to CFOs; if unresolved, use audited figures
```

### Minimum Fee Provisions

For Year 1 (ramp-up period):
```
Minimum Quarterly Fee: INR 15-25 Lakhs
Rationale: Cover fixed costs during portfolio build-up
Step-down: Minimum fee reduces or eliminates from Year 2
```

---

## Performance Fee

### Net Profit Calculation

**Step-by-step methodology**:

```
1. GROSS INCOME
   + Interest income on green assets loans
   + Processing fees and charges
   + Penal interest and late fees
   + Insurance commission (if any)
   + Other ancillary income from green vertical
   ─────────────────────────────────
   = Total Gross Income

2. LESS: COST OF FUNDS
   Method A: Actual allocation
   - If green book funded by specific borrowings, use actual cost
   
   Method B: Pool allocation
   - Blended cost of all borrowings × (Green AUM ÷ Total AUM)
   
   Method C: Transfer pricing
   - Internal benchmark rate (e.g., 1-year G-Sec + spread)
   ─────────────────────────────────
   = Net Interest Income

3. LESS: OPERATING COSTS
   Direct costs (100% allocated):
   - Salaries of green assets team
   - Technology costs for green vertical
   - Marketing and lead generation
   - Travel and conveyance for green ops
   - Legal and professional (green-specific)
   
   Indirect costs (% allocated):
   - Rent and utilities (by headcount or sq ft)
   - Corporate overhead (by revenue or headcount)
   - Compliance costs (by regulatory effort)
   - Audit fees (by revenue proportion)
   ─────────────────────────────────
   = Operating Profit before Credit Costs

4. LESS: CREDIT COSTS
   + Provisions for standard assets (as per RBI norms)
   + Provisions for NPAs (ECL model or regulatory)
   + Write-offs during the period
   + Recovery costs (legal, collection agency)
   - Recoveries from written-off accounts
   ─────────────────────────────────
   = Profit before Base Fee

5. LESS: BASE MANAGEMENT FEE
   - As calculated per Base Fee section
   ─────────────────────────────────
   = Net Operating Profit

6. PERFORMANCE FEE
   = Net Operating Profit × 40% (or 45%)
```

### High Water Mark

**Purpose**: Ensures no Performance Fee on profits that merely recover previous losses.

**Mechanism**:
```
Cumulative Net Profit Tracker:
- Start at zero on Effective Date
- Add Net Operating Profit each period
- Subtract Performance Fee paid each period
- Track cumulative balance

Performance Fee Payable = MAX of:
  (a) Zero
  (b) (Cumulative Tracker - Prior High Water Mark) × Fee Rate

New High Water Mark = Higher of:
  (a) Prior High Water Mark
  (b) Cumulative Tracker after fee payment
```

**Example**:
```
Year 1: Net Profit INR 50L → Perf Fee INR 20L → HWM = INR 30L
Year 2: Net Loss INR 40L → Perf Fee NIL → HWM = INR 30L (unchanged)
Year 3: Net Profit INR 60L → Cumulative = -40+60 = INR 20L
        Since 20L < HWM of 30L → Perf Fee = NIL
Year 4: Net Profit INR 80L → Cumulative = 20+80 = INR 100L
        Excess over HWM = 100-30 = INR 70L
        Perf Fee = 70 × 40% = INR 28L → New HWM = INR 72L
```

### Claw-back Provisions

**Quarterly Accrual**:
- Performance Fee calculated quarterly on provisional basis
- Accrued but not paid until annual audit

**Annual True-up**:
- Final calculation based on audited annual accounts
- If annual profit < quarterly accruals, claw-back excess
- Claw-back mechanism: deduction from next year's fees

**Material Misstatement**:
- If restatement of accounts within 3 years
- Full claw-back of excess Performance Fee
- Interest at SBI PLR + 2%

---

## Industry Benchmarks

### Asset Management / Fund Management

| Model | Base Fee | Performance Fee | Notes |
|-------|----------|-----------------|-------|
| PE Fund Manager | 1.5-2% of committed capital | 20% above 8% hurdle | Carried interest model |
| Hedge Fund | 1-2% of AUM | 15-20% of profits | Often with HWM |
| Real Estate PE | 1-1.5% of asset value | 20-30% above pref return | "Promote" structure |
| Infrastructure Fund | 1-1.5% of invested capital | 15-20% above hurdle | Long-dated assets |

### NBFC Operating Partnerships

| Structure | Base Fee | Performance Component | Context |
|-----------|----------|----------------------|---------|
| Fintech-NBFC collab | 2-3% of disbursements | Revenue share 20-40% | FLDG model common |
| Co-lending | 0.5-1% processing | Interest spread sharing | Risk-weighted |
| White-label lending | 1-2% of AUM | 30-50% profit share | Full ops responsibility |
| Sourcing arrangement | 1-2% upfront | Nil | Lead gen only |

### Solar/Green Financing Specific

| Comparator | Fee Structure | Notes |
|------------|---------------|-------|
| IREDA partnerships | Cost + margin | Government entity |
| Tata Cleantech | Internal allocation | Subsidiary model |
| Bank-NBFC co-lending | 80:20 split | Regulatory model |
| Proposed (Kaamyabi) | 2% Base + 40-45% Perf | Full ops responsibility |

---

## Total Economic Value Illustration

### 5-Year Projection

**Assumptions**:
- AUM growth: Y1 INR 40 Cr → Y5 INR 400 Cr
- NIM: 10% declining to 8%
- Operating costs: 3% of AUM
- Credit costs: 1.5% of AUM
- Base Fee: 2% of AUM
- Performance Fee: 40% of Net Profit

```
                          Y1      Y2      Y3      Y4      Y5
──────────────────────────────────────────────────────────────
AUM (INR Cr)              40     100     175     275     400
Interest Income           4.0    10.0    15.8    22.0    32.0
Cost of Funds            (1.6)   (4.0)   (6.3)   (8.8)  (14.4)
Net Interest Income       2.4     6.0     9.5    13.2    17.6
Operating Costs          (1.2)   (3.0)   (5.3)   (8.3)  (12.0)
Credit Costs             (0.6)   (1.5)   (2.6)   (4.1)   (6.0)
Profit before Base Fee    0.6     1.5     1.6     0.9    (0.4)
Base Fee (2% AUM)        (0.8)   (2.0)   (3.5)   (5.5)   (8.0)
Net Operating Profit     (0.2)   (0.5)   (1.9)   (4.6)   (8.4)
Performance Fee (40%)     Nil     Nil     Nil     Nil     Nil

Total Fee to Kaamyabi:
- Base Fee                0.8     2.0     3.5     5.5     8.0
- Performance Fee         0.0     0.0     0.0     0.0     0.0
- Total (INR Cr)          0.8     2.0     3.5     5.5     8.0
```

**Note**: This projection shows aggressive scaling leads to losses (operating leverage not achieved). A more conservative build-up would show profits and Performance Fee.

### Alternative Scenario: Profitable Growth

**Adjusted Assumptions**: Slower growth, better unit economics

```
                          Y1      Y2      Y3      Y4      Y5
──────────────────────────────────────────────────────────────
AUM (INR Cr)              25      60     100     150     200
Interest Income           2.5     6.0    10.0    13.5    18.0
Cost of Funds            (0.9)   (2.2)   (3.5)   (4.5)   (6.0)
Net Interest Income       1.6     3.8     6.5     9.0    12.0
Operating Costs          (0.5)   (1.2)   (2.0)   (3.0)   (4.0)
Credit Costs             (0.3)   (0.6)   (1.0)   (1.5)   (2.0)
Profit before Base Fee    0.8     2.0     3.5     4.5     6.0
Base Fee (2% AUM)        (0.5)   (1.2)   (2.0)   (3.0)   (4.0)
Net Operating Profit      0.3     0.8     1.5     1.5     2.0
Performance Fee (40%)     0.1     0.3     0.6     0.6     0.8

Total Fee to Kaamyabi:
- Base Fee                0.5     1.2     2.0     3.0     4.0
- Performance Fee         0.1     0.3     0.6     0.6     0.8
- Total (INR Cr)          0.6     1.5     2.6     3.6     4.8

Equity Value (@ 2x BV):
- Initial investment      5.0
- Book value growth      ~15% CAGR
- Y5 Equity Value        ~9.5 Cr (1.9x return on invested capital)
```

---

## Tax Implications

### For Kaamyabi (Service Provider)

| Income Type | Tax Treatment | Rate |
|-------------|---------------|------|
| Base Management Fee | Business income | Corporate tax rate (25-30%) |
| Performance Fee | Business income | Corporate tax rate |
| Dividends | Other income | Slab rate (abolished DDT) |
| Sweat Equity | Perquisite | Slab rate at allotment |
| Capital Gains (equity sale) | LTCG/STCG | 12.5% LTCG / 20% STCG |

**GST on fees**: 18% on Base Fee and Performance Fee
- Kaamyabi charges GST to Brijlaxmi
- Brijlaxmi claims input credit

### For Brijlaxmi (Company)

| Expense Type | Tax Treatment |
|--------------|---------------|
| Base Management Fee | Deductible business expense |
| Performance Fee | Deductible business expense |
| GST paid | Input tax credit |
| Sweat Equity issued | Not an expense (equity transaction) |
| Dividends paid | Not deductible (paid from PAT) |

---

## Fee Negotiation Considerations

### Factors Favoring Higher Fees (Kaamyabi's leverage)

- Proprietary technology or processes
- Proven track record in solar lending
- Strong EPC partnerships
- Exclusive channel relationships
- Willingness to provide credit enhancement (FLDG)
- Capital contribution (skin in game)

### Factors Favoring Lower Fees (Company's leverage)

- NBFC license is scarce asset
- Listed platform provides credibility
- Access to cheaper funding
- Brand and distribution
- Regulatory compliance capabilities
- Multiple potential operating partners

### Typical Negotiation Range

| Component | Low End | High End | Typical |
|-----------|---------|----------|---------|
| Base Fee | 1.0% | 2.5% | 1.5-2.0% |
| Performance Fee | 25% | 50% | 35-45% |
| Sweat Equity | 5% | 15% | 8-10% |

**Trade-offs**:
- Higher Base Fee → Lower Performance Fee acceptable
- More sweat equity → Lower cash fees acceptable
- FLDG provision → Higher fees justified
- Exclusive arrangement → Lower fees (volume guarantee)
