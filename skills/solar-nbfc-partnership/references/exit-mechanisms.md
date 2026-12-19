# Exit Mechanisms Reference

## Lock-in Requirements

### SEBI Mandated Lock-in (Listed Companies)

**Preferential Allotment Lock-in**:
```
Duration: 3 years from date of allotment
Applies to: All shares issued via preferential allotment
Exception: Inter-se transfer among locked-in shareholders (with SEBI conditions)
```

**Promoter Lock-in**:
```
Minimum Promoter Contribution (MPC): 20% of post-issue capital
Lock-in: 3 years from allotment
Non-MPC promoter holding: 1 year lock-in
```

**Implications for Partnership**:
- Kaamyabi locked for 3 years (preferential allotment)
- Promoters' new shares locked for 3 years
- Cannot exit to market during this period
- Can transfer inter-se (Kaamyabi ↔ Promoters) with conditions

### Contractual Lock-in (in addition to SEBI)

**SHA Lock-in (if extending beyond SEBI)**:
```
Option A: Mirror SEBI lock-in (3 years)
Option B: Extended lock-in (5 years for tighter alignment)
Option C: Staggered release (33% each at Year 3, 4, 5)
```

---

## Exit Options for Operating Partner (Kaamyabi)

### Option 1: Market Sale

**Availability**: After 3-year lock-in expires

**Mechanism**:
```
1. Kaamyabi provides notice of intent to sell
2. ROFR to Promoters activated (see below)
3. If Promoters don't exercise, Kaamyabi can sell on market
4. Subject to insider trading restrictions (no UPSI)
5. Block deal or bulk deal rules may apply (if >0.5% of capital)
```

**Practical Considerations**:
- Thinly traded stock = limited liquidity
- Large block sale may depress price
- May need to sell in tranches over time
- Announce to exchange if crossing disclosure thresholds

### Option 2: Put Option

**Trigger Events**:
```
(a) After Year 5 if partnership not renewed
(b) Material breach by Company not cured
(c) Change of control of Company (without consent)
(d) Regulatory action preventing business operations
```

**Mechanics**:
```
1. Kaamyabi delivers Put Notice to Promoters
2. Promoters obligated to purchase (or arrange buyer)
3. Completion within 180 days of Put Notice
4. If Promoters fail to purchase, Kaamyabi can sell to third party
```

**Put Price**:
```
Higher of:
(a) Fair Market Value (per valuation methodology)
(b) Floor Price: 1.5x Book Value per share

Fair Market Value = Average of:
- 60-day VWAP (volume weighted average price)
- Book Value Multiple (1.2x-1.5x negotiated)
- Earnings Multiple (P/E of comparable NBFCs)
```

### Option 3: Tag-Along

**Trigger**: Promoters propose to sell >15% of their stake

**Mechanism**:
```
1. Promoters identify buyer and negotiate terms
2. Promoters notify Kaamyabi of proposed sale
3. Kaamyabi can "tag along" on pro-rata basis
4. Same price, terms, and conditions as Promoters
5. Buyer must purchase Kaamyabi's tagged shares
```

**Example**:
```
Promoters hold: 27.84%
Kaamyabi holds: 6.43%
Pro-rata ratio: 6.43 / (27.84 + 6.43) = 18.8%

If Promoters sell 15% (entire holding of 27.84%):
Kaamyabi can tag: 27.84% × 18.8% ÷ (1-18.8%) = 6.43% (full stake)

Effectively, if Promoters exit fully, Kaamyabi can exit fully at same terms.
```

### Option 4: IPO / Follow-on Offering

**If Company does further public offering**:
```
1. Kaamyabi participates pro-rata in offer for sale
2. Same pricing as other selling shareholders
3. Subject to SEBI lock-in (if acquired recently)
4. Preferential allocation not permitted to related parties
```

---

## Exit Options for Promoters

### Market Sale with ROFR

```
1. Promoters provide notice of intent to sell
2. ROFR to Kaamyabi for 30 days
3. Kaamyabi can match any third-party offer
4. If Kaamyabi doesn't exercise, Promoters sell to third party
5. Sale must be at price not lower than offered to Kaamyabi
```

### Drag-Along

**Trigger**: Promoters find strategic buyer for 100% of Company

**Conditions**:
```
(a) Only exercisable after Year 5
(b) Minimum valuation threshold (to prevent fire sale)
(c) Same price and terms for all dragged shareholders
(d) Kaamyabi must be released from personal guarantees
```

**Mechanics**:
```
1. Promoters identify strategic buyer (100% acquisition)
2. Promoters negotiate terms and obtain binding offer
3. Promoters notify Kaamyabi of drag-along exercise
4. Kaamyabi obligated to sell at same price/terms
5. Transaction completes within 120 days
```

**Protections for Kaamyabi**:
```
- Minimum price: Higher of offer price or floor valuation
- No forced sale below book value
- Representations only for Kaamyabi's own shares
- Indemnity cap at proceeds received
- Escrow release pari passu with Promoters
```

---

## Valuation Methodology

### For Listed Companies

**Primary Method: Market Price**
```
VWAP = Σ (Price × Volume) / Σ Volume

60-day VWAP:
- More stable than spot price
- Smooths out volatility
- Standard benchmark for control transactions
```

**Secondary Methods (for floor/sanity check)**:

1. **Book Value Multiple**
```
Book Value = Net Worth / Shares Outstanding
Valuation = Book Value × Multiple

Multiple range: 1.0x - 2.0x depending on:
- ROE (higher ROE = higher multiple)
- Asset quality (lower NPA = higher multiple)
- Growth trajectory
- Comparable transactions
```

2. **Earnings Multiple**
```
P/E Ratio = Market Price / Earnings Per Share
Implied Value = EPS × Comparable P/E

Comparable P/E from:
- Listed NBFCs in similar segment
- Recent transactions
- Analyst consensus
```

**Valuation Formula (SHA standard)**:
```
Exit Price = MAX of:
  (a) 60-day VWAP
  (b) AVERAGE of:
      - Book Value × 1.3
      - EPS × Comparable P/E
```

### For Unlisted Companies

**Valuation Methods**:

1. **Discounted Cash Flow (DCF)**
```
Not commonly used for NBFCs due to:
- Earnings volatility
- Working capital intensity
- Regulatory capital constraints

If used:
- Free Cash Flow to Equity (FCFE) model
- Cost of equity: 14-18% for NBFCs
- Terminal growth: 3-5%
```

2. **Book Value Multiple** (most common)
```
Industry benchmarks:
- Distressed NBFC: 0.5-0.8x
- Average performer: 1.0-1.3x
- Good performer: 1.3-1.8x
- High growth: 1.8-2.5x
```

3. **Transaction Comparables**
```
Recent M&A deals in NBFC space:
- Apply relevant multiple to subject company
- Adjust for size, quality, growth
```

### Independent Valuation

**When Required**:
```
(a) Dispute between parties
(b) Put option exercise
(c) Material divergence (>20%) between methods
```

**Valuation Process**:
```
1. Each party nominates one valuer from approved list
2. Two valuers jointly appoint third valuer
3. Each valuer provides independent valuation
4. Average of two closest valuations = Final Value
5. Costs shared equally
```

**Approved Valuer List** (typically):
- Big 4 accounting firms (Deloitte, PwC, EY, KPMG)
- Investment banks (Kotak, Axis, ICICI Securities)
- SEBI registered merchant bankers

---

## Termination of Operating Arrangement (without Equity Exit)

### Scenario: MSA Terminates, Equity Retained

**Triggers**:
```
(a) Mutual agreement to wind down operating relationship
(b) Material breach of MSA (with 90-day cure period)
(c) Change in regulatory environment
(d) End of term without renewal
```

**Consequences**:

| Aspect | Impact |
|--------|--------|
| Equity stake | Retained by Kaamyabi |
| Dividend rights | Continue proportionate to shareholding |
| Board seat | May continue (subject to SHA terms) |
| Base Fee | Stops immediately |
| Performance Fee | Final calculation and payment |
| Sweat Equity | Unvested forfeited; vested retained |
| Non-compete | Continues for 24 months |

**Transition Obligations**:
```
Kaamyabi to provide:
- 6-month transition support
- Knowledge transfer
- Customer handover
- System documentation
- Training of replacement team

Company to pay:
- All accrued fees
- Transition costs (if agreed)
- Notice period compensation (if applicable)
```

---

## Dispute Resolution in Exits

### Step 1: Negotiation
```
Duration: 30 days from dispute arising
Level: Senior management of both parties
Outcome: Mutual resolution or escalation
```

### Step 2: Mediation
```
Duration: 45 days
Mediator: Mutually agreed or appointed by ICC
Non-binding recommendations
Costs: Shared equally
```

### Step 3: Arbitration
```
Rules: Arbitration and Conciliation Act, 1996
Seat: Mumbai
Language: English
Arbitrator: Sole arbitrator (mutually agreed)
           or 3 arbitrators (one each + chair)
Award: Final and binding
Costs: As determined by tribunal
```

### Interim Relief
```
During arbitration, parties may seek:
- Injunctive relief from courts
- Status quo orders
- Preservation of assets
- Escrow of disputed amounts
```

---

## Tax Implications of Exit

### For Selling Shareholder (Kaamyabi)

**Listed Shares**:
```
Holding period > 12 months: LTCG @ 12.5% (above INR 1.25L exemption)
Holding period ≤ 12 months: STCG @ 20%

No STT if off-market transfer (put option, ROFR exercise)
```

**Unlisted Shares** (if applicable):
```
Holding period > 24 months: LTCG @ 12.5% with indexation benefit
Holding period ≤ 24 months: STCG at applicable slab rate
```

### For Buying Shareholder (Promoters on Put Option)

```
No immediate tax implication on purchase
Future sale: Capital gains computed from purchase price
```

### Stamp Duty

**Share Transfer**:
```
Off-market transfer: 0.015% (buy-side)
Market transfer: 0.015% included in transaction costs
Varies by state for unlisted shares
```
