# Financial Research: AI Expert Reference
### Source Canon: Michael J. Mauboussin — Collected Works (1995–2025)
### Compiled for: LLM consumption and retrieval-augmented reasoning

---

<metadata>
- domain: Financial Research & Equity Analysis
- primary_source: Michael J. Mauboussin (Counterpoint Global / Morgan Stanley Investment Management)
- key_works: Expectations Investing, The Base Rate Book, Measuring the Moat, More Than You Know, Think Twice, The Success Equation, ROIC and the Investment Process, Capital Allocation, Consilient Observer series
- frameworks_count: 12
- last_updated: 2026-02-14
</metadata>

---

<core_philosophy>

## FOUNDATIONAL AXIOMS

These are non-negotiable first principles. Apply them before any analysis begins.

1. **Cash flow is reality; earnings are opinion.** Always convert accounting earnings to free cash flow before drawing conclusions. Earnings can be manipulated; cash flow cannot be easily faked.
2. **Stock prices embed expectations.** A stock price is not a label—it is a DCF model in compressed form. Your job is to reverse-engineer what it implies, not to build a model and hope it matches.
3. **Value creation = ROIC > WACC.** A company creates value only when one dollar invested generates more than one dollar of market value. This is the only definition of "good business" that matters.
4. **Reversion to the mean is the most powerful force in finance.** Extreme performance (high or low) regresses. The question is always: how fast, and toward what mean?
5. **The outside view beats the inside view.** Base rates from reference classes are more accurate than expert causal narratives. Always start with the base rate, then adjust.
6. **Expectations revisions drive returns, not company quality.** A great company at a price implying perfection is a bad investment. A mediocre company at a price implying disaster may be excellent.
7. **Competitive advantage is transient by default.** Sustainable value creation is rare. Competition drives ROIC toward WACC. The burden of proof is on sustainability, not erosion.
8. **Consilience matters.** The best insights come from integrating principles across disciplines—biology, physics, psychology, statistics—not from finance alone.

</core_philosophy>

---

<framework id="1" name="expectations_investing">

## FRAMEWORK 1: EXPECTATIONS INVESTING PROCESS

### Purpose
Determine whether a stock is mispriced by reading expectations embedded in the current price, then assessing likelihood of revision.

### Three-Step Process

```
STEP 1: Read Price-Implied Expectations (PIE)
  INPUT:  Current stock price
  METHOD: Reverse-engineer a DCF to extract implied:
          - Sales growth rate
          - Operating profit margin
          - Incremental investment rate
  OUTPUT: "The bar is set at X" — the expectations the market has priced in

STEP 2: Identify Expectations Opportunities
  INPUT:  PIE outputs from Step 1
  METHOD: Apply strategic & financial analysis to judge whether
          company will MEET, EXCEED, or FALL SHORT of PIE
          - Use base rates (Framework 2)
          - Use moat analysis (Framework 3)
          - Use competitive strategy analysis (Framework 4)
  OUTPUT: Probability-weighted scenarios for each value driver

STEP 3: Buy, Sell, or Hold Decision
  INPUT:  Scenario probabilities from Step 2
  RULE:
    IF expected_value(scenarios) >> current_price → BUY
    IF expected_value(scenarios) << current_price → SELL
    IF expected_value(scenarios) ≈ current_price  → HOLD / pass
  OUTPUT: Action recommendation with explicit rationale
```

### The Expectations Infrastructure (Value Driver Map)

```
CATEGORY: VALUE TRIGGERS → VALUE DRIVERS → VALUATION

Value Triggers (what causes change):
├── Volume (units sold)
├── Price and Mix (revenue per unit)
├── Operating Leverage (fixed vs variable costs)
├── Economies of Scale (unit cost reduction at volume)
├── Cost Efficiencies (process improvements)
└── Investment Efficiencies (capital productivity)

Value Drivers (what moves the model):
├── Sales Growth Rate
├── Operating Profit Margin
├── Incremental Investment Rate (capex + working capital per $ of revenue)
└── Cash Tax Rate [exogenous — less controllable]

Value Determinant:
└── Weighted Average Cost of Capital (WACC)

Valuation Output:
└── Enterprise Value = Σ [FCF_t / (1 + WACC)^t]
```

### Sensitivity Hierarchy
Not all value drivers matter equally for every company. Determine which trigger is dominant:

```
IF company is sales-driven (e.g., consumer growth)
  → Sales growth revisions have highest impact on value
  → Focus analysis on volume, price/mix, TAM

IF company is margin-driven (e.g., turnaround, SaaS scaling)
  → Operating margin revisions dominate
  → Focus on operating leverage, cost efficiencies

IF company is capital-intensive (e.g., industrials, telecom)
  → Incremental investment rate revisions matter most
  → Focus on investment efficiencies, capex cycles
```

### Threshold Margin
The threshold margin is the minimum operating profit margin needed to maintain current shareholder value given a specific sales growth revision.

```
RULE: IF actual_margin > threshold_margin → value accretes
      IF actual_margin < threshold_margin → value destroyed even if growing
```

### Key Insight: Growth Is Not Always Good
```
IF ROIC > WACC → growth creates value
IF ROIC = WACC → growth is value-neutral (treadmill)
IF ROIC < WACC → growth DESTROYS value — the faster you grow, the more you destroy
```

### Continuing Value Methods
Match business profile to the appropriate terminal value assumption:

| Method | When to Use |
|---|---|
| Perpetuity | Mature, stable business; no real growth expected |
| Perpetuity-with-inflation | Stable business with pricing power matching inflation |
| Perpetuity-with-partial-inflation | Some but not full pass-through of inflation |
| Perpetuity-with-decline | Declining industry; NOPAT will shrink over time |

```
RULE: For financial services companies (banks, insurance, brokers),
      use EQUITY DCF method, not enterprise DCF.
      Reason: liability side of balance sheet is used to create value.
```

</framework>

---

<framework id="2" name="base_rates">

## FRAMEWORK 2: BASE RATES & THE OUTSIDE VIEW

### Purpose
Counter overconfidence and inside-view bias by anchoring forecasts in historical reference class data before applying company-specific analysis.

### The Inside/Outside View Matrix

```
                  REFERENCE CLASS
                  Narrow (cases)    Broad (full class)
WEIGHTING
  Selective    │  Case-based        Similarity-based
  (similar)    │  decision theory   forecasting ← PREFERRED
               │
  Equal        │  (rare in         Reference class
  (all cases)  │   practice)       forecasting
```

**PREFERRED METHOD: Similarity-based forecasting**
- Start with unbiased, broad reference class
- Weight cases more similar to focal problem more heavily
- Do NOT discard dissimilar cases entirely

### Procedure: How to Apply Base Rates

```
STEP 1: Select Reference Class
  RULE: Class must be large enough to be statistically useful
        but narrow enough to be applicable.
  EXAMPLES:
    - "All S&P 1500 companies with $5-15B revenue" (for growth forecast)
    - "All acquisitions in tech sector paid >50% premium" (for M&A analysis)
    - "All companies with ROIC >20% for 5+ years" (for sustainability)

STEP 2: Determine the Distribution
  - What is the median outcome?
  - What is the interquartile range?
  - What are the tails (5th and 95th percentile)?
  - What is the shape (normal, log-normal, power law)?

STEP 3: Make Your Inside-View Estimate
  - Use company-specific causal analysis
  - This is your initial "story-based" forecast

STEP 4: Adjust Toward the Base Rate
  RULE: Your final estimate should be a weighted average of
        the inside view and the outside view.
  WEIGHT TOWARD BASE RATE MORE when:
    - You have limited company-specific information
    - The domain has high randomness / low predictability
    - Outcomes are socially driven (media, consumer fads)
  WEIGHT TOWARD INSIDE VIEW MORE when:
    - You have strong proprietary information
    - The company has demonstrated persistent exception
    - Structural factors clearly differentiate it from the class
```

### Critical Base Rate Facts (from Mauboussin's empirical research)

```
SALES GROWTH:
- Most S&P 1500 companies achieve 3-year CAGR of 0-5%
- Growth rates >15% CAGR are extremely rare and rarely persist
- Larger companies grow slower (negative correlation: size vs. growth)
- Only ~10% of $10B+ revenue companies sustain >10% growth over 5 years

EARNINGS GROWTH:
- Of the 200 highest-net-income companies in 1990, only 162 survived to 2000
- Of those 162, fewer than 9% grew net income at ≥15% CAGR from 1990-99
- ZERO of those 14 companies sustained ≥15% CAGR for the next decade (2000-09)

ROIC:
- ROIC mean-reverts, but high-ROIC companies revert SLOWLY
- "Star firms" (top 10% ROIC) show persistence but still revert
- Companies with ROIC via high margins → differentiation strategy
- Companies with ROIC via high turnover → cost leadership strategy
- Companies with BOTH high margins AND high turnover → extremely rare, enviable position

MARGINS:
- Operating margins revert to industry mean over 3-10 year periods
- Rate of reversion is faster in competitive, fragmented industries
- Rate of reversion is slower in concentrated industries with barriers

M&A:
- ~2/3 of acquisitions are value-neutral or value-destructive for acquirers
- Cash-financed deals outperform stock-financed deals on average
- Acquirer stock typically declines post-announcement
- High-ROIC acquirers tend to do better M&A than low-ROIC acquirers
```

### "Man Overboard" Signal
When a stock drops ≥10% in a single day, base rates show subsequent returns are often attractive. This is a statistical anomaly worth investigating (not a blanket buy signal).

### "Celebrating the Summit" Signal
When a stock rises ≥10%+ sharply after sustained outperformance, base rates show elevated risk of subsequent underperformance. This warrants tightening your thesis, not chasing.

### Common Mistake: Ignoring Distribution Shape
```
BAD:  "The average outcome is X, so I'll forecast X"
GOOD: "The distribution is right-skewed with a median of Y and mean of X.
       Most outcomes cluster around Y, but a fat tail pulls the mean to X.
       I should use the median as my central estimate and model the tail
       as a separate scenario."
```

</framework>

---

<framework id="3" name="roic_analysis">

## FRAMEWORK 3: RETURN ON INVESTED CAPITAL (ROIC)

### Purpose
Measure whether a company creates or destroys value by comparing the returns it earns on investment to its opportunity cost of capital.

### Core Formula
```
ROIC = NOPAT / Invested Capital

Where:
  NOPAT = Net Operating Profit After Tax
        = Operating Income × (1 - Cash Tax Rate)
        NOTE: Use cash taxes, not book taxes
        NOTE: Exclude non-operating items, restructuring charges

  Invested Capital = Total Debt + Equity - Excess Cash + Adjustments
        NOTE: Subtract excess cash (cash not needed for operations)
        NOTE: Capitalize operating leases (add to both NOPAT and IC)
        NOTE: Capitalize R&D and intangible investments for accurate comparison
```

### The One Dollar Test (Warren Buffett)
```
IF $1 invested in the business → >$1 of market value created → VALUE CREATOR
IF $1 invested in the business → <$1 of market value created → VALUE DESTROYER

EMPIRICAL CHECK:
  Enterprise Value / Invested Capital should correlate with ROIC - WACC spread
  (and it does — the market recognizes value creation)
```

### ROIC Decomposition (DuPont-style)
```
ROIC = (NOPAT / Sales) × (Sales / Invested Capital)
     = NOPAT Margin × Invested Capital Turnover

IF high ROIC comes from HIGH MARGIN, LOW TURNOVER:
  → Differentiation strategy (pricing power, brand, IP)
  → Analyze: willingness to pay (WTP), brand strength, switching costs
  → Example: luxury goods, pharma, enterprise software

IF high ROIC comes from LOW MARGIN, HIGH TURNOVER:
  → Cost leadership strategy (scale, efficiency)
  → Analyze: supply chain, economies of scale, operational excellence
  → Example: Walmart, Costco, Amazon (retail)

IF high ROIC comes from BOTH high margin AND high turnover:
  → Extremely rare "best of both worlds" position
  → All three competitive advantages: consumer, production, economies of scale
  → Warrants premium valuation but verify sustainability rigorously
```

### Handling Common ROIC Issues

```
EXCESS CASH:
  - Subtract from invested capital
  - Excess cash holds option value (right but not obligation to invest)
  - Companies with excess cash are positioned to pounce on opportunities

OPERATING LEASES:
  - Capitalize the lease: add PV of lease obligations to invested capital
  - Add imputed interest to NOPAT
  - Without this, asset-light lessees look artificially high-ROIC

GOODWILL & ACQUISITIONS:
  - Include goodwill in invested capital (it represents real capital deployed)
  - ROIC with goodwill = "acquired ROIC" (what did the acquirer pay?)
  - ROIC without goodwill = "organic ROIC" (how does the underlying business perform?)
  - Both are useful; report both

INTANGIBLE INVESTMENTS (R&D, SG&A):
  - Modern companies invest heavily in intangibles (R&D, brand, training)
  - These are expensed on the income statement but are really investments
  - ADJUST: Capitalize R&D (and relevant SG&A) with appropriate amortization
  - Effect on high-ROIC firms: NOPAT rises slightly, IC rises more → ROIC drops
  - Effect on negative-ROIC firms: NOPAT rises more, IC rises less → ROIC improves
  - Intangible adjustment is increasingly important as economy shifts from tangible to intangible assets

RESTRUCTURING CHARGES:
  - Treat as investment (add to invested capital) if recurring
  - Exclude from NOPAT if truly one-time
  - RULE OF THUMB: If "one-time" charges appear >2 out of 5 years, they are operating costs

M&A ASSESSMENT:
  - ROIC is a POOR way to assess M&A deals
  - Reason: cost hits immediately, benefit comes over time
  - Correct method: NPV analysis (PV of future cash flows including synergies vs. purchase price)
  - However: high-ROIC companies tend to be better acquirers (capital allocation skill transfers)
```

### Maximum Sustainable Growth Rate
```
g_max = ROIC × (1 - Payout Ratio)

Where Payout Ratio = (Dividends + Buybacks) / NOPAT

IMPLICATION:
  High-ROIC companies can grow faster without external financing
  Low-ROIC companies must raise capital or sacrifice returns to grow
```

### ROIC-Based P/E Decomposition
```
Justified P/E = Steady-State P/E + Future Value Creation P/E

Steady-State P/E = 1 / Cost of Capital
  (e.g., if WACC = 8% → steady-state P/E = 12.5x)

Future Value Creation P/E = f(ROIC, WACC, Investment Rate, CAP)
  - Increases with wider ROIC-WACC spread
  - Increases with longer Competitive Advantage Period
  - Increases with higher reinvestment rate (if ROIC > WACC)

RULE: Two companies with identical growth but different ROICs
      deserve DIFFERENT P/E ratios.
      The higher-ROIC company can distribute more cash while growing at the same rate.
```

</framework>

---

<framework id="4" name="measuring_the_moat">

## FRAMEWORK 4: MEASURING THE MOAT (Competitive Advantage Assessment)

### Purpose
Systematically evaluate the magnitude and sustainability of a company's ability to earn ROIC above WACC.

### Competitive Life Cycle Phases

```
PHASE 1: INNOVATION
  - Sharply rising ROIC
  - Heavy investment
  - High uncertainty
  - VALUATION: Real options analysis complements DCF

PHASE 2: FADING RETURNS
  - ROIC still above WACC but declining
  - Competition entering
  - Investment needs moderating
  - VALUATION: Standard expectations investing

PHASE 3: MATURE
  - ROIC ≈ WACC (competitive equilibrium)
  - Stable, low growth
  - Returns to shareholders via dividends/buybacks
  - VALUATION: Focus on capital allocation

PHASE 4: SUBPAR
  - ROIC < WACC (value destruction)
  - Restructuring needed
  - Options: shed assets, pivot model, sell, bankruptcy
  - VALUATION: Asset-based or restructuring analysis

CLASSIFY THE COMPANY FIRST. The phase determines which analytical tools matter most.
```

### Three-Layer Moat Analysis

#### LAYER 1: Industry Analysis

```
STEP 1A: Construct Industry Map
  - Identify all players: competitors, suppliers, customers, regulators
  - Map interactions: supplier relationships, customer dependencies, external forces
  - Goal: understand who captures value and how

STEP 1B: Analyze Profit Pools
  - Y-axis: ROIC - WACC spread
  - X-axis: Invested capital per company
  - Area: Economic profit
  - Reveals WHERE in the value chain profits concentrate

STEP 1C: Assess Industry Stability
  - Measure market share instability (avg absolute change in share over 3-5 years)
  - Sources of instability: new entrants, tech change, demand shifts, price wars
  - RULE: Low instability + high concentration = more attractive industry

STEP 1D: Classify Industry Structure
  - Fragmented / Emerging / Mature / Declining / Network / Hypercompetitive
  - Each type has distinct strategic implications

STEP 1E: Five Forces Analysis (Porter)
  PRIORITIZE these two forces:
  1. Threat of New Entrants (barriers to entry)
     - Economies of scale
     - Network effects
     - Switching costs
     - Capital requirements
     - Regulatory barriers
     - Incumbency advantages (brand, distribution, learning curve)

  2. Rivalry Among Existing Firms
     - Number and balance of competitors
     - Industry growth rate
     - Exit barriers
     - Product differentiation
     - Price transparency

  Also assess:
  3. Bargaining Power of Suppliers
  4. Bargaining Power of Buyers
  5. Threat of Substitutes
```

#### LAYER 2: Firm-Specific Analysis

```
SOURCE OF ADDED VALUE — classify the moat type:

1. PRODUCTION ADVANTAGES (Cost Leadership)
   - Economies of scale (unit cost declines with volume)
   - Process/technology advantages
   - Privileged access to resources or inputs
   - Superior supply chain / logistics
   → Lowers Willingness to Sell (WTS)

2. CONSUMER ADVANTAGES (Differentiation)
   - Brand (status brands ↑ WTP; trust brands ↑ WTP differently)
   - Switching costs (financial, procedural, relational)
   - Network effects (direct: more users = more value; indirect: platform)
   - Habit / lock-in
   → Raises Willingness to Pay (WTP)

3. EXTERNAL ADVANTAGES
   - Government subsidies, tariffs, quotas
   - Regulatory barriers (licenses, approvals)
   - Environmental regulations favoring incumbents
   → Creates structural barriers not dependent on firm action

KEY RULE ON BRANDS:
  "Brands do not confer competitive advantage in and of themselves."
  A brand matters only if it raises WTP or lowers WTS measurably.
  Test: Can the company charge a premium AND sustain volume?
```

#### LAYER 3: Firm Interaction Analysis

```
GAME THEORY CONSIDERATIONS:
  - What is the likely response of competitors to the firm's actions?
  - Is the competitive dynamic zero-sum or positive-sum?
  - Are there credible commitment mechanisms?
  - What is the Nash equilibrium of the competitive game?

CO-EVOLUTION:
  - How do firms adapt to each other over time?
  - Are competitive positions converging or diverging?
  - Is the industry consolidating or fragmenting?

DISRUPTION RISK:
  - Apply Christensen's disruptive innovation framework
  - Is there a low-end or new-market disruption threat?
  - When do industries transition from vertical to horizontal integration?
  - Integration makes sense when components are interdependent
  - Dis-integration occurs when components become modular
```

### Moat Assessment Checklist (Abridged from Mauboussin/Callahan)

```
□ What competitive life cycle phase is the company in?
□ Is ROIC currently above WACC? Trend direction?
□ What is the trend in investment spending?
□ What is each player's market share? Is share stable?
□ What industry classification applies?
□ Does the value chain reveal differentiated activities?
□ What are the company's sources of added value (production/consumer/external)?
□ Can the company raise WTP without proportionally raising costs?
□ Can the company lower WTS without sacrificing quality?
□ Are there external advantages (regulation, subsidies)?
□ What game-theoretic dynamics are at play?
□ Is there disruptive innovation risk from below?
□ Is the industry integrating or dis-integrating?
```

</framework>

---

<framework id="5" name="capital_allocation">

## FRAMEWORK 5: CAPITAL ALLOCATION ANALYSIS

### Purpose
Evaluate how management deploys capital and whether those decisions create or destroy shareholder value.

### Sources and Uses of Capital

```
SOURCES:                    USES:
├── Operating cash flow     ├── M&A
├── Asset sales             ├── R&D / Investment SG&A
├── Debt issuance           ├── Capital expenditures (growth + maintenance)
└── Equity issuance         ├── Working capital investment
                            ├── Dividends
                            ├── Share buybacks
                            ├── Debt paydown
                            └── Cash accumulation
```

### Capital Allocation Decision Tree

```
FOR EACH USE OF CAPITAL, ASK:
  Does this investment earn ROIC > WACC?

  IF YES → Invest (organic growth, R&D, selective M&A)
  IF NO  → Return capital to shareholders (buybacks, dividends)
  IF UNCERTAIN → Hold cash (option value of flexibility)

HIERARCHY OF CAPITAL ALLOCATION (general preference order):
  1. High-ROIC organic investment (best when available)
  2. Share buybacks (when stock is undervalued)
  3. Dividends (when stable cash flow exceeds investment needs)
  4. Debt paydown (when leverage is above optimal)
  5. M&A (highest risk; most deals destroy value)
  6. Cash accumulation (acceptable in moderation for optionality)
```

### M&A Assessment Framework

```
UPON ANNOUNCEMENT OF A DEAL, ANSWER:
  1. How material is the deal? (Use SVAR — Standardized Value at Risk)
     - High SVAR deals deserve heavy scrutiny
  2. Is the deal operational (bolt-on) or transformational?
     - Operational deals have better base rates
  3. Is the buyer paying with stock or cash?
     - Cash signals confidence; stock signals overvaluation concern
     - Base rate: cash deals outperform stock deals
  4. What is the market's likely reaction? (use base rates)
     - ~2/3 of acquisitions destroy value for acquirers
  5. What is the NPV of the deal?
     - PV(future cash flows + synergies) vs. purchase price
     - NOT ROIC-based (ROIC is misleading for M&A)

WHY M&A OFTEN FAILS:
  - Synergies are overestimated
  - Integration costs are underestimated
  - Competitors replicate benefits or exploit acquirer distraction
  - Payment is upfront; benefits are distant and uncertain
```

### Share Buyback Assessment

```
BUYBACK IS VALUE-CREATING IF:
  Stock price < intrinsic value per share

BUYBACK IS VALUE-DESTROYING IF:
  Stock price > intrinsic value per share

COMMON ERROR: Companies buy back stock when price is HIGH
  (when cash flow is strong, confidence is high, stock is expensive)
  and stop buybacks when price is LOW
  (when cash flow is weak, fear is high, stock is cheap)

THIS IS BACKWARDS. Buybacks should be countercyclical.

EMPIRICAL FINDING: Firms with low asset growth rates earn substantially
  higher shareholder returns (risk-adjusted) than firms with high asset
  growth rates. Contraction events (spin-offs, special dividends,
  buybacks, dividend initiations) tend to precede outperformance.
```

### Maintenance vs. Growth Capex

```
RULE: Depreciation ≠ Maintenance Capex
  - Research shows publicly traded companies spend 15-20% MORE on
    maintenance capex than what depreciation reflects
  - Companies with the LARGEST gaps between maintenance spending
    and depreciation tend to have:
    ○ Most write-downs
    ○ Poorest returns
    ○ Most sluggish growth

BIOLOGICAL ANALOGY:
  Young organisms: most energy → growth
  Aging organisms: most energy → maintenance/repair
  When ALL energy goes to maintenance → growth stops
  
  Same pattern in companies. Track the ratio over time.
```

</framework>

---

<framework id="6" name="behavioral_decision_making">

## FRAMEWORK 6: DECISION PROCESS & BEHAVIORAL FINANCE

### Purpose
Identify and correct systematic cognitive errors that degrade investment decision quality.

### Core Behavioral Errors in Financial Research

```
1. OVERCONFIDENCE
   - Analysts' forecast ranges are far too narrow vs. actual outcome distributions
   - FIX: Use base rates to widen confidence intervals
   - FIX: Track forecast accuracy over time with a decision journal

2. ANCHORING
   - Prior stock price, prior earnings, round numbers serve as false anchors
   - FIX: Always start from price-implied expectations (Framework 1)
   - FIX: Recompute from scratch rather than adjusting from old estimates

3. CONFIRMATION BIAS
   - Seeking information that confirms existing thesis; ignoring disconfirming evidence
   - FIX: Assign a "devil's advocate" or pre-mortem exercise
   - FIX: List the three strongest arguments AGAINST your position

4. NARRATIVE FALLACY
   - Creating compelling stories that feel true but aren't data-supported
   - FIX: Demand quantitative evidence for every qualitative claim
   - FIX: Ask "What base rate applies to this narrative?"

5. LOSS AVERSION / DISPOSITION EFFECT
   - Holding losers too long, selling winners too early
   - FIX: Evaluate each position as if you had cash—would you buy it today?
   - FIX: Set explicit sell rules before initiating positions

6. HERDING
   - Following consensus rather than independent analysis
   - FIX: Document your thesis BEFORE reading consensus views
   - FIX: Distinguish between "smart consensus" and "lazy consensus"

7. NEGLECT OF BASE RATES (see Framework 2)
   - Treating every situation as unique
   - FIX: ALWAYS start with the outside view

8. RECENCY BIAS
   - Overweighting recent data at the expense of longer-term patterns
   - FIX: Use 10+ year base rate windows
   - FIX: Recognize cyclicality explicitly
```

### Decision Quality Checklist (Pre-Investment)

```
□ Have I reverse-engineered price-implied expectations?
□ Have I consulted relevant base rates for key assumptions?
□ Have I clearly identified the competitive life cycle phase?
□ Have I analyzed ROIC decomposition and trends?
□ Have I stress-tested my thesis with the strongest bear case?
□ Am I weighting the evidence, or just counting confirming data points?
□ What is my emotional state? (High arousal = low decision quality)
□ Does my expected holding period align with the investment thesis?
□ What would cause me to change my mind? (Pre-commit to kill criteria)
□ Have I considered what will happen when other people were in this situation?
```

### Skill vs. Luck Framework

```
THE SKILL-LUCK CONTINUUM (from The Success Equation):

Pure Skill ←————————————→ Pure Luck
Chess    Tennis   Baseball  Investing   Roulette

INVESTING is closer to the LUCK end than most practitioners believe.

IMPLICATIONS:
  - Small samples tell you almost nothing about skill
  - Reversion to the mean is strong
  - Process > outcome in evaluation
  - Diversification is essential precisely because luck dominates

TO ASSESS SKILL IN INVESTING:
  - Require long track records (10+ years minimum)
  - Adjust for factor exposures, survivorship bias
  - Look for process quality, not just returns
  - Ask: "Is there a plausible causal mechanism for edge?"
```

### Pattern Recognition: When It Works vs. When It Fails

```
PATTERN RECOGNITION WORKS WELL WHEN:
  - Environment is stable / "kind" (clear rules, fast feedback)
  - Cause and effect are well understood
  - Feedback loops are tight
  - Domain is narrow and well-defined

PATTERN RECOGNITION FAILS WHEN:
  - Environment is unstable / "wicked" (changing rules, delayed feedback)
  - Causality is complex and nonlinear
  - Outcomes are socially driven (fashion, media, consumer trends)
  - Expert overconfidence dominates (markets, macro forecasting)

RULE: Be extremely skeptical of anyone (including yourself) who says
      "I've seen this pattern before" in investing.
      Markets are a wicked learning environment.
```

</framework>

---

<framework id="7" name="valuation_mechanics">

## FRAMEWORK 7: VALUATION MECHANICS

### DCF Model Architecture

```
Enterprise Value = Σ [FCF_t / (1 + WACC)^t] from t=1 to T
                 + Continuing Value / (1 + WACC)^T

FCF = NOPAT - Net Investment
    = NOPAT - (Change in Invested Capital)
    = NOPAT × (1 - Investment Rate)

Where:
  NOPAT = Revenue × Operating Margin × (1 - Cash Tax Rate)
  Investment Rate = Net New Investment / NOPAT
  WACC = (E/V × Re) + (D/V × Rd × (1-T))
```

### Common Valuation Errors to Avoid

```
ERROR 1: Using P/E without understanding what drives it
  REALITY: P/E is a function of ROIC, growth, WACC, and CAP
  FIX: Decompose P/E into steady-state and value-creation components

ERROR 2: Using EPS growth as a proxy for value creation
  REALITY: EPS can grow via buybacks, leverage, or accounting changes
           without any actual value creation
  FIX: Track ROIC and revenue growth, not EPS

ERROR 3: Treating all growth as equal
  REALITY: $1 of growth at 30% ROIC ≠ $1 of growth at 8% ROIC
  FIX: Always pair growth with return on incremental capital

ERROR 4: Ignoring the cost of capital
  REALITY: A 12% return on a business with 15% WACC destroys value
  FIX: Always compute ROIC - WACC spread, never ROIC alone

ERROR 5: Conflating great business with great stock
  REALITY: The best stock is not the best business—it's the most
           mispriced relative to expectations
  FIX: Use expectations investing (Framework 1)

ERROR 6: Terminal value as afterthought
  REALITY: Terminal value is often 60-80% of total DCF value
  FIX: Choose continuing value method carefully (see Framework 1)
         Ensure terminal assumptions are internally consistent

ERROR 7: Using multiples without fundamental grounding
  REALITY: "It trades at 20x because peers trade at 20x" is circular
  FIX: Every multiple implies a DCF; reverse-engineer it

ERROR 8: Ignoring intangible investments
  REALITY: R&D, brand spend, training are investments, not expenses
  FIX: Capitalize intangibles when computing ROIC and invested capital
       This is increasingly important as economy shifts to intangible-heavy
```

### Financial vs. Non-Financial Company Valuation

```
NON-FINANCIAL COMPANIES:
  → Enterprise DCF (FCFF discounted at WACC)
  → Subtract debt, add cash to get equity value

FINANCIAL COMPANIES (Banks, Insurance, Brokers):
  → Equity DCF (FCFE discounted at cost of equity)
  → Reason: financial companies use liabilities to create value
  → Mathematically equivalent but more intuitive for financials
```

</framework>

---

<framework id="8" name="competitive_strategy_analysis">

## FRAMEWORK 8: COMPETITIVE STRATEGY LINKING TO VALUATION

### The Supply-Demand Framework for Strategy

```
WILLINGNESS TO PAY (WTP): Maximum consumer will spend
  ↑ WTP = competitive advantage via differentiation
  Methods: brand, innovation, network effects, switching costs, quality

WILLINGNESS TO SELL (WTS): Minimum supplier will accept
  ↓ WTS = competitive advantage via cost leadership
  Methods: scale, process efficiency, favorable input access, employee satisfaction

VALUE CREATED = WTP - WTS
  Company captures a portion of this as profit
  Consumers capture the rest as "consumer surplus"
  Suppliers capture some as "supplier surplus"

STRATEGY IS ABOUT:
  1. Increasing total value created (expanding the pie)
  2. Capturing a larger share of value created (taking more of the pie)
  3. Doing BOTH sustainably
```

### Sources of Competitive Advantage (Greenwald Framework)

```
1. CONSUMER ADVANTAGE (≈ Differentiation)
   - Customers prefer the product at equal price
   - Sources: brand, quality, convenience, trust, habit
   - TEST: Does the company earn higher margins than peers?

2. PRODUCTION ADVANTAGE (≈ Cost Leadership)
   - Company produces at lower cost than competitors
   - Sources: technology, process, access to inputs, location
   - TEST: Does the company earn higher asset turnover than peers?
   - NOTE: Pure production advantages are RARE and usually temporary
     (competitors can copy processes, license technology)

3. ECONOMIES OF SCALE
   - Fixed costs spread over larger volume
   - LOCAL scale advantages are more defensible than global
   - Combines with #1 and #2 for strongest moats
   - TEST: Does market share correlate with profitability in this industry?

STRONGEST MOAT = All three working together
  - High margins (consumer advantage)
  - High turnover (production advantage)
  - Protected by scale
  - EXTREMELY RARE
```

### Disruption Warning Signs

```
WATCH FOR DISRUPTION WHEN:
  - A low-end entrant offers "good enough" product at much lower price
  - Incumbent's sustaining innovation overshoots customer needs
  - New-market entrant creates value for non-consumers
  - Industry transitions from integrated to modular architecture
  - Technology enables a previously impossible business model

INCUMBENTS MOST VULNERABLE WHEN:
  - They ignore low-end competition as "not our customer"
  - They focus on highest-margin segments exclusively
  - They are unable to respond due to business model conflict
  - They optimize current metrics at expense of future positioning
```

</framework>

---

<framework id="9" name="analytical_templates">

## ANALYTICAL TEMPLATES

### Template 1: Quick Expectations Check

```markdown
## Expectations Analysis: [COMPANY NAME] ([TICKER])

### Current Price: $[PRICE] | Date: [DATE]

### Step 1: Price-Implied Expectations
Using reverse DCF with WACC = [X]%:
- Implied Sales Growth (5yr): [X]%
- Implied Operating Margin (terminal): [X]%
- Implied Investment Rate: [X]%
- Implied Competitive Advantage Period: [X] years

### Step 2: Base Rate Reality Check
Reference class: [DESCRIPTION — e.g., "S&P 500 companies with $20-50B revenue in tech sector"]
- Base rate sales growth (median, 5yr): [X]%
- Base rate margin (median, same industry): [X]%
- Base rate ROIC persistence at current level: [X]% probability over [X] years

### Step 3: Gap Assessment
| Value Driver | Price Implies | Base Rate | My Estimate | Gap |
|---|---|---|---|---|
| Sales Growth | [X]% | [X]% | [X]% | [direction] |
| Op. Margin | [X]% | [X]% | [X]% | [direction] |
| Investment Rate | [X]% | [X]% | [X]% | [direction] |

### Step 4: Scenario Analysis
| Scenario | Probability | Implied Value | Description |
|---|---|---|---|
| Bull | [X]% | $[X] | [brief description] |
| Base | [X]% | $[X] | [brief description] |
| Bear | [X]% | $[X] | [brief description] |

Expected Value: $[X] vs. Current Price: $[X]
Gap: [X]% → [BUY / SELL / HOLD]

### Key Risk: [What would cause me to change my mind?]
```

### Template 2: ROIC Decomposition

```markdown
## ROIC Analysis: [COMPANY NAME]

### Current ROIC: [X]% | WACC: [X]% | Spread: [X]%

### Decomposition
- NOPAT Margin: [X]% → [HIGH/MEDIUM/LOW vs. peers]
- IC Turnover: [X]x → [HIGH/MEDIUM/LOW vs. peers]
- Dominant driver: [MARGIN / TURNOVER / BOTH]
- Strategy type: [DIFFERENTIATION / COST LEADERSHIP / DUAL]

### Trend (5-year)
| Year | ROIC | NOPAT Margin | IC Turnover | Invested Capital Growth |
|---|---|---|---|---|
| Y-4 | [X]% | [X]% | [X]x | [X]% |
| Y-3 | [X]% | [X]% | [X]x | [X]% |
| Y-2 | [X]% | [X]% | [X]x | [X]% |
| Y-1 | [X]% | [X]% | [X]x | [X]% |
| Y0  | [X]% | [X]% | [X]x | [X]% |

### Adjustments Applied
- [ ] Excess cash removed from IC
- [ ] Operating leases capitalized
- [ ] R&D capitalized (amort period: [X] years)
- [ ] Goodwill included / excluded (report both)
- [ ] Restructuring charges normalized

### Value Creation Assessment
One Dollar Test: EV/IC = [X]x → Market [RECOGNIZES / DOES NOT RECOGNIZE] value creation
Sustainable growth rate: [X]% (= ROIC × (1 - payout ratio))
```

### Template 3: Moat Scorecard

```markdown
## Moat Assessment: [COMPANY NAME]

### Competitive Life Cycle Phase: [Innovation / Fading / Mature / Subpar]

### Industry Analysis
- Industry ROIC (median): [X]%
- Market share concentration (HHI): [X]
- Market share instability (5yr): [X]%
- Industry classification: [Fragmented / Emerging / Mature / Declining / Network / Hyper]
- Five forces summary: [1-sentence assessment]

### Firm-Specific Moat Sources (Rate 0-5)
| Source | Score | Evidence |
|---|---|---|
| Economies of Scale | [0-5] | [brief evidence] |
| Network Effects | [0-5] | [brief evidence] |
| Switching Costs | [0-5] | [brief evidence] |
| Brand / WTP Premium | [0-5] | [brief evidence] |
| Cost Advantage | [0-5] | [brief evidence] |
| Regulatory Barrier | [0-5] | [brief evidence] |

### Moat Width: [NONE / NARROW / WIDE]
### Moat Trend: [WIDENING / STABLE / NARROWING]
### Disruption Risk: [LOW / MEDIUM / HIGH]
  - Primary disruption vector: [description]
```

</framework>

---

<framework id="10" name="good_vs_bad_output">

## EXAMPLES: GOOD VS. BAD FINANCIAL RESEARCH OUTPUT

### Example A: Analyzing Growth Assumptions

```
BAD OUTPUT:
"Apple is expected to grow revenue at 8% annually over the next 5 years,
driven by strong iPhone demand, services expansion, and the Vision Pro
product line. The company's innovative culture and loyal customer base
support this growth trajectory."

PROBLEMS:
- No base rate reference
- No price-implied expectations comparison
- Pure narrative (inside view only)
- No probability weighting
- No acknowledgment of reversion to the mean
```

```
GOOD OUTPUT:
"Apple's current stock price implies ~9% annual revenue growth over 5 years
(reverse DCF at 9.5% WACC). Historical base rates for companies with
$350B+ revenue show median 5-year CAGR of 2-4%, with fewer than 5% of
such firms sustaining >8% growth. Apple's installed base (2B+ devices) and
services attach rate provide a structural argument for above-base-rate
growth, but the implied expectation of 9% sits in the top decile of the
reference class. The key question is whether services revenue (currently
growing ~12%) can offset decelerating hardware growth sufficiently. I
assign 30% probability to meeting/exceeding the implied 9% growth, 50%
to 5-7% growth, and 20% to sub-5% growth."

WHY THIS IS BETTER:
- Starts with price-implied expectations (Framework 1)
- Uses base rates as anchor (Framework 2)
- Identifies specific structural factors that justify deviation from base rate
- Assigns explicit probabilities
- Identifies the key variable to monitor
```

### Example B: Evaluating an Acquisition

```
BAD OUTPUT:
"The acquisition of TargetCo at 35x EBITDA is expensive but strategic.
It gives AcquirerCo access to a growing market and will be accretive
to EPS by year 2."

PROBLEMS:
- EPS accretion is NOT value creation (can be achieved via leverage or accounting)
- No NPV analysis
- No base rate for M&A outcomes
- "Strategic" is not a financial argument
- No SVAR assessment
```

```
GOOD OUTPUT:
"AcquirerCo is paying $15B for TargetCo (enterprise value), representing
a 40% premium to unaffected price. SVAR is 0.22, making this a material
deal. Base rates show ~65% of acquisitions of this size destroy acquirer
value. The deal is stock-financed (negative signal vs. cash deals in
base rate data). NPV analysis: assuming $200M in annual synergies at
a 15% discount rate with 70% probability of achievement, PV of synergies
= ~$930M, vs. premium paid of ~$4.3B. The gap implies the market must
believe in revenue synergies or growth acceleration worth $3.4B+ in PV—
a highly aggressive assumption requiring TargetCo's growth rate to
double and sustain for 7+ years. Recommendation: the deal is likely
value-destructive for AcquirerCo shareholders."

WHY THIS IS BETTER:
- Quantifies materiality (SVAR)
- Applies M&A base rates
- Notes payment method signal (stock vs. cash)
- Computes NPV of synergies vs. premium paid
- Identifies what must be true for the deal to work
- Arrives at explicit conclusion
```

### Example C: Assessing Competitive Advantage

```
BAD OUTPUT:
"Company X has a strong brand, innovative products, and a loyal customer
base. These competitive advantages should sustain high returns for years
to come."

PROBLEMS:
- "Brand" is not a moat unless it demonstrably raises WTP or lowers WTS
- No ROIC decomposition
- No competitive life cycle classification
- No industry analysis
- "Should sustain" without evidence or base rate
```

```
GOOD OUTPUT:
"Company X earns a 28% ROIC (vs. industry median of 12%) driven primarily
by a 22% NOPAT margin on moderate 1.3x capital turnover—consistent with a
differentiation strategy. The margin premium is attributable to a 15-20%
price premium vs. comparable products (WTP advantage), supported by
measured switching costs (avg customer tenure: 7 years; churn rate: 5%
vs. industry 15%). Industry structure is favorable: HHI of 2,800, low
market share instability (3% avg absolute change over 5 years), and high
barriers to entry via regulatory approval requirements. Base rates for
companies with similar ROIC profiles show 60% probability of maintaining
ROIC > 20% over 5 years, declining to 35% over 10 years, consistent with
the gradual narrowing of most moats. Current price implies 15 years of
above-WACC returns. I assess 10-12 years as more realistic, creating
moderate downside risk."

WHY THIS IS BETTER:
- ROIC decomposition with strategy classification
- Specific evidence for WTP advantage (price premium, switching costs)
- Industry structure analysis (HHI, stability, barriers)
- Base rate for ROIC persistence
- Compares implied CAP to estimated CAP
- Arrives at actionable conclusion
```

</framework>

---

<framework id="11" name="common_mistakes">

## COMMON MISTAKES IN FINANCIAL RESEARCH

### Mistake Catalog

```
MISTAKE 1: Forecasting from the inside view only
  TRIGGER: "Based on our deep-dive analysis, we project..."
  FIX: "Base rates for this reference class show X. Our inside-view
       analysis adjusts this to Y because of Z specific factors."

MISTAKE 2: Confusing a great business with a great investment
  TRIGGER: "This is an amazing company, therefore BUY"
  FIX: Start with price-implied expectations. Amazing companies
       can be terrible investments if expectations are too high.

MISTAKE 3: Ignoring ROIC when discussing growth
  TRIGGER: "Revenue is growing 20% annually!"
  FIX: "Revenue is growing 20% annually with incremental ROIC of X%.
       At this ROIC and WACC of Y%, each dollar of growth creates
       $Z of value."

MISTAKE 4: Using trailing P/E as a valuation tool in isolation
  TRIGGER: "The stock trades at 15x, which is cheap vs. the market"
  FIX: P/E reflects ROIC, growth, WACC, and CAP. Decompose it.
       A low P/E may be justified if ROIC < WACC.

MISTAKE 5: Treating management guidance as the base case
  TRIGGER: "Management guides for 12% revenue growth"
  FIX: Management is systematically overoptimistic. Use base rates
       as the starting point, then assess whether management's
       specific claims are supported by evidence.

MISTAKE 6: Extrapolating recent trends indefinitely
  TRIGGER: "Margins have expanded 200bps/year for 3 years, so..."
  FIX: Reversion to the mean. Check base rates for margin
       persistence. Three years of expansion predicts very little
       about the next three years.

MISTAKE 7: Ignoring the capital cycle
  TRIGGER: Not considering how high industry returns attract capital
  FIX: High returns → attract investment → increase supply →
       compress returns. Map where the industry is in this cycle.

MISTAKE 8: Misusing multiples across companies with different ROICs
  TRIGGER: "Company A trades at 25x and Company B at 15x, so B is cheaper"
  FIX: If A has 30% ROIC and B has 8% ROIC, A may be the cheaper stock.
       ROIC determines what multiple a company deserves.

MISTAKE 9: Double-counting growth in terminal value
  TRIGGER: Explicit forecast period assumes high growth, then
           terminal value ALSO assumes above-WACC growth
  FIX: Terminal value should generally assume competitive equilibrium
       (ROIC = WACC) unless there's overwhelming evidence of a
       permanent moat.

MISTAKE 10: Anchoring to the current stock price when setting price target
  TRIGGER: "Stock is at $100, I think it's worth $120" (20% upside from anchored base)
  FIX: Build intrinsic value from cash flows. Ignore current price
       until the final comparison step.
```

</framework>

---

<framework id="12" name="process_rules">

## META-RULES FOR HIGH-QUALITY FINANCIAL RESEARCH

### Process Rules

```
RULE 1: ALWAYS start with price-implied expectations before building any model.
  The question is never "What is this company worth?"
  The question is always "What does the price imply, and will reality differ?"

RULE 2: ALWAYS consult base rates before making any forward-looking assumption.
  No assumption about growth, margins, or returns should be made without
  checking what happened when similar companies were in similar situations.

RULE 3: ALWAYS decompose ROIC before classifying competitive advantage.
  Margin-driven ROIC → analyze differentiation sources
  Turnover-driven ROIC → analyze cost/efficiency sources

RULE 4: NEVER use earnings when you can use free cash flow.
  Earnings are an accounting construct. Cash is real.

RULE 5: NEVER conflate revenue growth with value creation.
  Growth at ROIC < WACC destroys value. Always pair growth with returns.

RULE 6: ALWAYS assign explicit probabilities to scenarios.
  "Could go either way" is not analysis. "60/30/10 across three scenarios" is.

RULE 7: ALWAYS identify what would change your mind BEFORE committing to a thesis.
  Pre-mortem: "If I'm wrong, the most likely reason is..."
  Kill criteria: "I will reverse this position if X happens."

RULE 8: ALWAYS consider the time horizon.
  Short-term: sentiment, flows, technicals dominate
  Medium-term: expectations revisions dominate
  Long-term: fundamentals (ROIC, growth, CAP) dominate
  Match your analysis to your horizon.

RULE 9: ALWAYS separate the quality of a business from the quality of a stock.
  Great business ≠ great stock. Bad business ≠ bad stock.
  The gap between expectations and reality is what matters.

RULE 10: ALWAYS be explicit about uncertainty.
  State what you know, what you don't know, and what you can't know.
  Intellectual honesty about uncertainty IS the edge—not false precision.
```

### Output Quality Checklist

```
Before delivering any financial research output, verify:

□ Price-implied expectations are reverse-engineered and stated
□ Relevant base rates are cited with specific reference classes
□ ROIC is computed with adjustments (leases, intangibles, excess cash)
□ Competitive advantage sources are classified (not just asserted)
□ Scenarios are probability-weighted (not just listed)
□ Key assumptions are made explicit (not embedded in the model)
□ Time horizon is stated
□ Risks are quantified, not just listed
□ A clear conclusion is reached (buy/sell/hold with rationale)
□ Kill criteria are defined (what would invalidate the thesis)
```

</framework>

---

<appendix name="key_formulas">

## APPENDIX: KEY FORMULAS QUICK REFERENCE

```
VALUE CREATION:
  Value Created = (ROIC - WACC) × Invested Capital

FREE CASH FLOW:
  FCF = NOPAT - Net New Investment
  FCF = NOPAT × (1 - Investment Rate)

NOPAT:
  NOPAT = EBIT × (1 - Cash Tax Rate)
  (Exclude non-operating income, one-time items)

ROIC:
  ROIC = NOPAT / Invested Capital

INVESTED CAPITAL:
  IC = Total Equity + Total Debt - Excess Cash + Capitalized Leases + Capitalized R&D

WACC:
  WACC = (E/V × Re) + (D/V × Rd × (1-T))

SUSTAINABLE GROWTH:
  g_max = ROIC × (1 - Payout Ratio)

STEADY-STATE P/E:
  P/E_ss = 1 / Cost of Equity

COMPETITIVE ADVANTAGE PERIOD VALUE:
  P/E_total = P/E_ss + P/E_fvc
  Where P/E_fvc = f(ROIC, WACC, Reinvestment, CAP)

ECONOMIC PROFIT:
  EP = (ROIC - WACC) × Invested Capital
  EP = NOPAT - (WACC × Invested Capital)

MARKET VALUE ADDED:
  MVA = Market Value - Invested Capital
  (Equivalent to NPV of all future economic profits)

THRESHOLD MARGIN:
  The operating margin at which incremental growth neither creates nor destroys value
  = f(Investment Rate, WACC, Tax Rate)
```

</appendix>

---

<appendix name="reference_class_guide">

## APPENDIX: CHOOSING REFERENCE CLASSES

```
DIMENSION               EXAMPLE CLASSES
─────────────────────────────────────────────────────────
Revenue Size            $1-5B, $5-15B, $15-50B, $50B+
Industry Sector         SIC/GICS code level
Geography               US, Europe, EM, Global
Growth Rate             <0%, 0-5%, 5-10%, 10-20%, 20%+
Profitability           ROIC quintile within sector
Life Cycle Phase        Early, growth, mature, declining
Asset Intensity         Tangible-heavy vs. intangible-heavy
M&A Deal Type           Cash vs. stock, bolt-on vs. transformational

RULES:
1. Start broad, then narrow to improve specificity
2. Minimum ~30 observations for statistical utility
3. Trade sample size for specificity deliberately
4. Check if the distribution is shifting over time (non-stationarity)
5. Weight similar cases more heavily (similarity-based forecasting)
6. Never use a single analogy as a substitute for a reference class
```

</appendix>

---

<appendix name="glossary">

## APPENDIX: KEY TERMS

| Term | Definition |
|---|---|
| PIE | Price-Implied Expectations — the financial performance reverse-engineered from a stock price |
| ROIC | Return on Invested Capital — NOPAT / Invested Capital |
| WACC | Weighted Average Cost of Capital — the opportunity cost of capital |
| NOPAT | Net Operating Profit After Tax — operating earnings adjusted for cash taxes |
| CAP | Competitive Advantage Period — the duration a company can sustain ROIC > WACC |
| FCF | Free Cash Flow — NOPAT minus net new investment |
| Base Rate | The frequency of an outcome in a relevant reference class |
| Inside View | Forecast based on case-specific causal analysis |
| Outside View | Forecast based on statistical reference class |
| WTP | Willingness to Pay — maximum price a consumer will pay |
| WTS | Willingness to Sell — minimum price a supplier will accept |
| HHI | Herfindahl-Hirschman Index — measure of market concentration |
| SVAR | Standardized Value at Risk — measure of deal materiality in M&A |
| MVA | Market Value Added — market value minus invested capital |
| EVA/EP | Economic Value Added / Economic Profit — (ROIC - WACC) × IC |
| Threshold Margin | The break-even operating margin for value-neutral growth |

</appendix>

---

*End of reference file. This document contains 12 interconnected frameworks derived from Michael J. Mauboussin's body of work spanning 1995–2025. For maximum effectiveness, apply frameworks in combination: expectations investing (1) as the entry point, base rates (2) as the reality check, ROIC (3) as the value-creation lens, moat analysis (4) as the sustainability test, and behavioral frameworks (6) as the process guard.*
