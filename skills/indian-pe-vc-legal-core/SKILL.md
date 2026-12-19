---
name: indian-pe-vc-legal-core
description: "Use for Indian PE or VC investment legal work: drafting or reviewing SHA, SSA, ICL, TFA, OMA, or any investment agreement under Indian company law. Covers transaction structures, board composition, reserved matters, liquidation preference, non-compete, CCPS, milestone tranches, distribution waterfalls, inter-corporate loan compliance (Sections 185 and 186), tax structuring, stamp duty, Group Conflict protections, promoter guarantees, due diligence checklists, and standard definitions. Jurisdiction: India (Companies Act 2013, Income Tax Act 1961, FEMA 1999). For comparing two versions of any legal document or reconciling MoU vs SHA terms, use companion skill: Indian PE VC Legal Compare."
---

# Indian PE & VC Legal — Core Skill
### Version 3.0

## Overview

This skill provides comprehensive guidance for drafting, reviewing, and negotiating legal documentation for private equity and venture capital transactions in India. It synthesizes best practices from two live transactions: a **CBG Plant investment** (complex SPV within a Promoter Group) and a **Terrasols ERW Project investment** (integrated equity + inter-corporate loan structure for a climate project).

**Jurisdiction:** India (Companies Act 2013; Income Tax Act 1961; Indian Stamp Acts; FEMA 1999)

**Companion skills — load these together when relevant:**
- `Indian PE VC Legal NDA` — for pre-investment NDA and intermediary protection agreements
- `Indian PE VC Legal ODI` — for cross-border outbound investments by Indian companies under FEMA/ODI Rules 2022

---

## Quick Reference

| Document Type | Primary Use | Key Statutes |
|---------------|-------------|--------------|
| Shareholders Agreement (SHA) | Governs rights between shareholders | Companies Act 2013, Contract Act 1872 |
| Inter-Corporate Loan Agreement (ICL) | Company-to-company lending | Sections 185, 186 Companies Act 2013 |
| Transaction Framework Agreement (TFA) | Links multiple transaction documents | Contract Act 1872 |
| Share Subscription Agreement (SSA) | Governs share issuance and allotment | Companies Act 2013 |
| Operations Management Agreement (OMA) | Governs operator's role in SPV | Contract Act 1872 |
| Investment Memo | Board approval document | Internal governance |
| Tax Structure Analysis | Entity selection, tax optimization | Income Tax Act 1961 |

---

## Transaction Structure Patterns

### Pattern 1: Simple Equity Investment (Minority Investor)
```
INVESTOR
  │
  └── [X]% Equity in TARGET COMPANY
      Board Seats + Reserved Matters
```

### Pattern 2: Integrated Equity + Loan (Terrasols/ERW Pattern)
```
INVESTOR (G2G)
  │
  ├── 15% Equity in OPERATOR COMPANY (Terrasols)
  │
  ├── 90% Equity in PROJECT SPV
  │
  └── Inter-Corporate Loan → SPV (₹1.8 Cr @ 12.5% p.a.)

SPV operates via OMA with Operator Company
Profit Share: Investor 70% | Operator 20% | Community Fund 10%
```

### Pattern 3: SPV Within Promoter Group (CBG Pattern — High Complexity)
```
PROMOTER GROUP (multiple CBG entities)
  │
  ├── COMPANY (Target SPV) — 17.5% Investor Stake
  │   │
  │   ├── INVESTOR → 17.5% CCPS/Equity (₹5 Cr)
  │   └── Milestone-based tranches (3 tranches)
  │
  └── OTHER GROUP ENTITIES (CBG plants, shared services)
      ← Conflict risk: feedstock, OMC, management, capital
```

**KEY LESSON:** Pattern 3 requires 50+ Group Conflict protective provisions that are ABSENT in Patterns 1 and 2. Always classify the transaction type before starting to draft.

---

## Document Hierarchy

### Simple Transaction
```
SHA
└── Schedules: Cap Table, Reserved Matters, Deed of Adherence
```

### Complex / Multi-Entity Transaction (Terrasols Model)
```
Transaction Framework Agreement (TFA)
    │
    ├── Shareholders Agreement — Operator Company
    │       └── Schedules: Cap Table, Reserved Matters, Deed of Adherence
    │
    ├── Shareholders Agreement — SPV
    │       └── Schedules: Cap Table, Distribution Waterfall
    │
    ├── Inter-Corporate Loan Agreement
    │       └── Schedules: Drawdown Request, Compliance Certificate,
    │                       Board Resolution (Sec 186), Special Resolution (Sec 185)
    │
    ├── Operations Management Agreement (OMA)
    │
    └── Ancillary Documents
            ├── Board Resolutions (all entities)
            ├── Special Resolutions (Section 185 if triggered)
            ├── Legal Opinions
            └── Stamp Duty Certificates
```

### Group SPV Transaction (CBG Model) — Additional Layers
```
SHA + SSA + Amended AoA + Promoter Undertakings + Personal Guarantees
    │
    ├── Article 3A: Operational Independence & Group Ringfencing
    ├── Article 13A: Group-Specific Default Events
    ├── Mandatory Related Party Committee
    ├── Schedule K-1 through K-8: Group Disclosure Schedules
    └── Personal Asset Pledge Deed
```

---

## Shareholders Agreement (SHA) — Drafting Guide

### Standard Article Structure

| Article | Title | Key Contents |
|---------|-------|--------------|
| 1 | Definitions | All defined terms; cross-references to other documents |
| 2 | Share Capital | Authorized/issued capital; investment amount; closing mechanics |
| 3 | Board Composition | Investor/Promoter directors; quorum; meetings; committees |
| 4 | Reserved Matters | Investor consent items; voting thresholds; deemed consent |
| 5 | Shareholder Meetings | AGM/EGM; voting; proxies; resolutions |
| 6 | Information Rights | Financials; MIS; inspection; audit rights |
| 7 | Business Plan | Annual plan; budget approval; deviations |
| 8 | Accounts & Audit | Accounting standards; auditor appointment |
| 9 | Dividend & Distribution Policy | Distribution waterfall; conditions precedent; CFO certificate |
| 10 | Transfer Restrictions | Lock-in; ROFR; ROFO; Tag-Along; Drag-Along |
| 11 | Anti-Dilution | Weighted average; full ratchet; pay-to-play |
| 12 | Liquidation Preference | Participating/Non-participating; multiple; crossover |
| 13 | Non-Compete & Exclusivity | Scope; duration; carve-outs; consequences |
| 14 | Representations & Warranties | Company; Promoter; Investor |
| 15 | Confidentiality | Scope; exceptions; survival |
| 16 | Indemnification | Indemnifying parties; caps; baskets; survival |
| 17 | Default Events | Material and non-material; cure periods |
| 18 | Exit Rights | Put Option; Call Option; IPO; Strategic Sale |
| 19 | Dispute Resolution | Negotiation; Mediation; Arbitration |
| 20 | Term & Termination | Duration; termination events; survival |
| 21 | General Provisions | Notices; amendments; assignment; severability |

**For Group SPV transactions, add:**

| Article | Title | Key Contents |
|---------|-------|--------------|
| 3A | Operational Independence | Separation from Group; ringfencing; no dual roles |
| 13A | Group Default Events | Group conflict triggers; enhanced remedies; step-in rights |

---

## Board Composition — Lessons from Practice

### The "Disproportionate Control" Pushback
Promoters often challenge multiple board seats for a minority investor (e.g., 15% holding, 2 seats). **Counter-arguments that work:**

1. **Early-stage governance need:** Board seats are needed for deal execution, not operational control. The company is pre-revenue; governance IS the product at this stage.
2. **Operator-cum-investor model:** Investor contributes expertise, not just capital. Two seats are the platform for that contribution. One seat + observer = "consultancy without skin in the game."
3. **Incentives alignment:** Unless both seats are occupied and the investor has meaningful governance power, the oversight becomes purely advisory with no real accountability.
4. **Future-proofing:** When new investors come in, all parties will renegotiate. Two seats now is not unusual for lead investors even at minority stakes.
5. **Quorum protection:** One investor director can be prevented from attending, neutralizing the investor entirely. Two directors provide redundancy.

**Effective framing:** *"Board seats are based on need, not shareholding percentages. At this stage, deal execution and governance IS the work. Our contribution is governance—we cannot deliver that with one person."*

### Board Seat Quorum Protection
```
QUORUM REQUIREMENT (Standard Drafting):
- Minimum [X] Directors present
- At least ONE Investor Director MUST be present
- If quorum fails due to absent Investor Director:
  → Meeting adjourned to [5] Business Days later
  → Adjourned meeting proceeds with quorum regardless
  → EXCEPT: No Reserved Matter can be transacted at adjourned meeting
             without Investor Director present or written consent
```

---

## Reserved Matters Framework

### Tier 1: Unanimous Investor Consent
- Constitutional amendments (MOA/AOA)
- Change of control / merger / amalgamation
- Winding up or dissolution
- Related party transactions above threshold
- New class of shares with rights superior to Investor shares
- Changes to authorized capital

### Tier 2: Majority Investor Consent
- Annual business plan and budget (variance > [15]%)
- Capital expenditure above ₹[X] lakhs per transaction
- Borrowings above ₹[X] crores / creating encumbrances
- Material contracts above ₹[X] lakhs
- Appointment/removal of CEO, CFO, COO, auditors
- Dividend declaration below Minimum Dividend Policy
- New business lines or pivot

### Tier 3: Board Approval with Investor Director Present
- Hiring above ₹[X] CTC
- Contracts with Related Parties (below threshold)
- Operational decisions per approved budget

### Expedited Consent Mechanism (Learned from Terrasols)
For time-sensitive matters, a dual-track process prevents bottlenecks:
```
STANDARD RESERVED MATTERS:
- 15 Business Days notice
- Written consent required
- Silence ≠ Consent

EXPEDITED RESERVED MATTERS (2-3 specific items only):
1. Senior Management (KMP) appointments
2. Working capital borrowings up to ₹[X] Lakhs
3. Emergency capex under ₹[X] Lakhs

EXPEDITED PROCESS:
- 3 Business Days response window
- Deemed Consent if no response within window
- Deemed Consent vitiated by material misrepresentation in notice
```

---

## Liquidation Preference Structures

### Non-Participating Preferred (Simple)
```
Step 1: Investor receives [X]× Investment Amount
Step 2: Balance to all shareholders pro-rata
        (Investor does NOT participate in Step 2)
```

### Participating Preferred — Dual-Trigger Formula (Recommended)
```
LIQUIDATION PREFERENCE AMOUNT = HIGHER OF:

(A) [X]× Investment Amount (floor multiple)

          OR

(B) Investment Amount + [Y]% p.a. compounded [monthly] from Closing

CROSSOVER CALCULATION (2× or 15% compound on ₹1.8 Cr):
  Year 1:  Max(₹3.60 Cr, ₹2.07 Cr) = ₹3.60 Cr  → 2× applies
  Year 3:  Max(₹3.60 Cr, ₹2.81 Cr) = ₹3.60 Cr  → 2× applies
  Year 5:  Max(₹3.60 Cr, ₹3.70 Cr) = ₹3.70 Cr  → compound applies
  Crossover: ~4.7 years

THEN: Investor ALSO participates in remaining distribution
      per their shareholding percentage

RATIONALE:
- 2× floor protects downside if exit is early
- Compound formula rewards patience in long-duration projects
- Participating structure maintains aligned incentives throughout
```

---

## Non-Compete & Exclusivity — Best Practice Structure

**Rename from "Non-Compete" to "Dedication, Exclusivity, and Non-Solicitation"** — reduces psychological resistance while achieving same protection.

```
ARTICLE [X]: DEDICATION, EXCLUSIVITY AND NON-SOLICITATION

[X].1 Purpose: All [Business Type] opportunities to flow through Company.

[X].2 Dedication: Substantially all professional time to Company.

[X].3 Opportunity Channeling:
      → All opportunities in [Business Type] belong to Company
      → Must be disclosed within [10] days of learning about it
      → Pursued only through Company
      → If Company declines, STILL needs Investor consent to pursue

[X].4 Geographic Scope:
      CORE BUSINESS ([ERW / CBG / specific technology]):  GLOBAL
      ADJACENT BUSINESS ([other CDR / renewable energy]): INDIA
      Extension: Adjacent scope becomes global if directly competes with
                 any Contemplated Activity of Company

[X].5 Permitted Activities (carve-outs):
      → Passive investments ≤5% (no board or management role)
      → Academic, speaking, policy engagements ≤20 days/year
      → Industry associations (if disclosed to Board)

[X].6 Restricted Period:
      → During Investor's shareholding, PLUS
      → 2 years after LATER OF:
         (i)  Investor ceasing to hold any Shares; OR
         (ii) Promoter ceasing employment/engagement with Company

[X].7 Consequences of Breach:
      → Constructive trust on all profits from breach
      → Put Option triggered at FMV EXCLUDING value attributable to breach
      → Restricted Period automatically extended by breach duration
      → Specific performance and injunction available (no bond required)
      → Liquidated damages: [3]× monthly compensation for each month of breach
```

---

## Investment Instruments — CCPS vs. Equity Shares

### When to Use CCPS (CBG Pattern)
- Pre-revenue / pre-construction stage companies
- Investor wants dividend priority during construction phase
- Protects investor while company is not yet cash-generative
- Converts to equity at a pre-agreed trigger (e.g., COD — Commercial Operations Date)

```
CCPS STRUCTURE:
- Dividend rate during pre-conversion: [12-15]% p.a. on investment
- Conversion trigger: COD or [X] months after Closing
- Conversion ratio: Fixed at time of investment
- Anti-dilution: Full ratchet or weighted average (pre-agreed)
- Voting: Usually limited until conversion (check AoA)
```

### When to Use Direct Equity
- Company already operational
- Investor wants immediate full economic and voting rights
- Simpler structures (no conversion mechanics needed)

### Milestone-Based Tranche Investment (CBG Model)
```
TRANCHE STRUCTURE (for early-stage / construction-phase investments):

Tranche 1 (~40%): At Closing → Conditions Precedent satisfied
Tranche 2 (~30%): 6-9 months → Land, SPCB Consent, Feedstock LOI
Tranche 3 (~30%): 12-18 months → EPC progress, Equipment, OMC LOI

MILESTONE VERIFICATION PROCESS:
1. Company notifies Investor of milestone achievement
2. Independent certifier (agreed upfront) verifies within [15] days
3. If verified → Investor funds tranche within [10] Business Days
4. If not verified → Company has [30] days to cure
5. Repeated failure → Default Event

ANTI-DILUTION ON DELAY:
If Tranche 2 or 3 delayed beyond [180] days due to Company's failure
(not Force Majeure or Investor delay):
→ Investor receives additional shares at nominal value
→ Protects against dilution if alternative funding raised during delay
```

---

## Distribution Waterfall — SPV / Project Investment

```
DISTRIBUTION ORDER (from distributable profits):

STEP 1:  INTEREST on Inter-Corporate Loan (if any)
         → Paid to Lender (e.g., Investor) monthly/quarterly

STEP 2:  DEBT SERVICE on external borrowings

STEP 3:  STATUTORY RESERVES (as required by law)

STEP 4:  COMMUNITY / IMPACT FUND ALLOCATION
         → [10]% to FCDF / designated fund
         → Pay before profit sharing to ensure non-negotiable

STEP 5:  PROFIT SHARING per agreed ratios
         → Investor [70]% : Operator [20]% : [Balance 10%]

STEP 6:  RETAINED EARNINGS for working capital / capex
         → Subject to Board approval and Investor consent if > ₹[X] Cr

CFO COMPLIANCE CERTIFICATE required before each distribution
confirming no defaults, covenant compliance, and correct calculation.
```

---

## Dividend Policy — Investor Protection

### Mandatory Minimum Dividend Policy
```
MINIMUM DISTRIBUTION OBLIGATION:
→ Company shall distribute at least [75]% of Free Cash Flow each [Quarter/Year]
→ Free Cash Flow = Net Profit after tax, debt service, capex reserve

INVESTOR VETO ON PROFIT RETENTION:
Following matters are Reserved Matters:
- Retaining profits beyond Mandatory Distribution formula
- Declaring dividend below Minimum Dividend Policy
- Amending Minimum Dividend Policy

CFO CERTIFICATE MECHANISM:
- Before each distribution: CFO certifies compliance
- False certification = Material Default; personal liability
- Annual audit review of distribution mechanics

SUPERMAJORITY PROTECTION:
If Investor holds >[25]% voting rights, resolution to deviate from
dividend policy requires [75]% supermajority → Investor has blocking power
```

---

## Inter-Corporate Loan Agreement

### Section 185 vs Section 186 Decision Tree
```
Is Lender a Company?
    │
    ├── NO → Neither section applies
    │
    └── YES → Is any Director of Lender also Director of Borrower?
                │
                ├── NO → Only Section 186 applies
                │         (Board Resolution sufficient)
                │
                └── YES → BOTH 185 AND 186 apply
                          (Special Resolution required)
```

### Section 185 Compliance Checklist
| Requirement | Action | Timing |
|-------------|--------|--------|
| Special Resolution | Pass in General Meeting | BEFORE disbursement |
| Utilization Restriction | Loan ONLY for principal business activities | Ongoing |
| Prohibited Uses | NO lending to others; NO acquiring securities | Ongoing |
| Annual Disclosure | Full particulars in Board's Report | Each financial year |
| No Default Confirmation | Lender must not have defaulted on deposits | At closing + ongoing |

### Section 186 Compliance Checklist
| Requirement | Action |
|-------------|--------|
| Board Resolution | Pass before disbursement (special format required) |
| Interest Rate | Not lower than Government Securities yield (currently ~7.1-7.3%) |
| Disclosure | In Board's Report and financial statements |
| Statutory Limit | Check 60% of (paid-up capital + free reserves + securities premium) OR 100% of free reserves — whichever is MORE |

### Key Loan Terms — Market Standards
| Parameter | Market Standard | Terrasols Deal | Notes |
|-----------|-----------------|----------------|-------|
| Interest Rate | 10-15% p.a. | 12.5% p.a. simple | Must exceed G-Sec yield |
| Tenure | 3-7 years | 5 years | Match project cash flows |
| Security | Usually unsecured (related party) | Unsecured | Section 185 loan |
| Repayment | Back-ended / bullet | Back-ended (Y3-Y5) | Allow project ramp-up |
| Default Interest | Base + 4-6% | Base + 4% | Penalty rate |
| Prepayment | Permitted without penalty | Yes | Standard for related party |

### Back-Ended Repayment (Terrasols Model)
| Year | Amount | % of Principal | Notes |
|------|--------|----------------|-------|
| Year 1-2 | NIL | 0% | Interest only period |
| Year 3 | ₹36 Lakhs | 20% | Project should be operational |
| Year 4 | ₹54 Lakhs | 30% | Revenue ramp-up |
| Year 5 | ₹90 Lakhs | 50% | Maturity / bulk repayment |

---

## Tax Structuring Framework

### Entity Selection: Private Limited vs LLP

| Factor | Private Limited | LLP | Winner |
|--------|-----------------|-----|--------|
| Tax Rate (Entity) | 25.17% (New Regime) | 34.944% | Pvt Ltd |
| Profit Distribution Tax | Taxed in shareholder hands | EXEMPT (Sec 10(2A)) | LLP |
| Interest Deductibility | No statutory cap | Capped at 12% (Sec 40(b)) | Context-dependent |
| Deemed Dividend Risk | Sec 2(22)(e) applies | N/A | LLP |
| Governance Framework | Established; investor-friendly | Less precedent | Pvt Ltd |
| Documentation Effort | Ready to use | Full redraft needed | Pvt Ltd |

**When Pvt Ltd is clearly better:**
- Interest rate needed > 12% (LLP's Section 40(b) cap kills deductibility)
- All documents already drafted for Pvt Ltd structure
- Investor protection and governance precedent matters

**On Deemed Dividend Section 2(22)(e):**
```
TRIGGERED when: Company LENDS to Shareholder
NOT TRIGGERED when: Shareholder LENDS to Company (← our ICL structure)

Risk mitigation:
✗ NEVER have SPV lend to G2G/Investor
✗ NEVER structure excessive fees as disguised loan repayments
✓ ALWAYS keep fees at arm's length with documentation
✓ ALWAYS document transfer pricing rationale
```

---

## Stamp Duty Strategy

### Mumbai (Maharashtra) vs Project State Execution

| Location | Rate | Amount on ₹1.8 Cr | Recommendation |
|----------|------|--------------------|----------------|
| Maharashtra | 0.25%, max ₹25L | ~₹45,000 | ✓ PREFERRED |
| Madhya Pradesh | 0.5% | ~₹90,000 | |
| Karnataka | 0.1%, max ₹10L | ~₹10,000 | If available |

**KEY PRINCIPLE:** Stamping location = Place of EXECUTION (not jurisdiction clause, not project location).

**Mumbai execution advantages:**
- Lower stamp duty
- Consistent with Mumbai courts jurisdiction
- SHCIL e-stamping infrastructure
- Professional legal ecosystem

---

## Group Conflict Protections (Critical for Group SPV Investments)

### When to Apply — Trigger Checklist
Apply these provisions when ANY of the following is true:
- [ ] Company is an SPV within a larger Promoter Group
- [ ] Promoters control or are associated with other entities in same sector
- [ ] Potential competition for feedstock, customers, management, or capital
- [ ] Any shared services, management, or resources between Company and Group
- [ ] Promoters have personal stakes in other companies in similar business

### Core Protection Framework

**1. Operational Independence**
```
MANDATORY SEPARATION:
- Separate dedicated management (no dual roles with Group)
- Separate bank accounts; no co-mingling of funds
- Separate books, records, and accounting
- No shared core operational functions (BD, procurement, operations)
- Administrative functions (IT, HR back-office) may be shared AT ARM'S LENGTH only
```

**2. Universal RPT Approval (No Threshold Exception)**
```
ALL transactions with ANY Group entity require prior Investor approval
regardless of value. This is a Reserved Matter with NO de minimis threshold.

Categories covered (non-exhaustive):
- Purchase/sale of goods or services
- Leasing or licensing arrangements
- Loans, advances, or guarantees
- Asset transfers or disposals
- Management or technical services
- Brand licensing or IP usage
- Shared infrastructure or facilities
- Transfer pricing arrangements
```

**3. Geographic Protected Territory**
```
PROTECTED TERRITORY: [50 km] radius from Plant location

Within Protected Territory:
→ No other Group CBG plant may be established
→ No Group entity may compete for same feedstock suppliers
→ No Group entity may compete for same OMC relationships

Remedy for breach: Enhanced Put Option at [2×] Investment Amount
```

**4. Performance Benchmarking**
```
QUARTERLY INDEPENDENT BENCHMARKING:
- Compare Company metrics vs. other Group CBG entities
- Parameters: Feedstock cost, CBG yield, OMC pricing, operating costs
- Automatic investigation triggers if Company underperforms by [15]%+
- Investigator: Independent technical consultant appointed by Investor
- Company bears cost of investigation
```

**5. Group Transparency Requirements**
```
ONGOING DISCLOSURE:
Monthly: Financial and operational data on all Group CBG entities
Quarterly: Fairness Certificate (10-point checklist signed by CFO)
Annually: Independent benchmarking report; full Group structure update

INITIAL DISCLOSURE (Schedule K):
K-1: Promoter Group org chart
K-2: All Group CBG entities (detailed)
K-3: Protected Territory map
K-4: RPT register
K-5: Fairness Certificate template
K-6: Independent benchmarking methodology
K-7: Promoter personal asset pledge schedule
K-8: Shared services arrangements
```

**6. Personal Liability and Asset Pledge**
```
PROMOTER PERSONAL GUARANTEES:
- Joint and several liability for Group conflict breaches
- Personal assets pledged: minimum [50]% of Investment Amount
- First charge on designated real estate/securities/FDs
- Pledge enforceable on: Group Default Event, failure to honor buyout
- Annual valuation; top-up obligation if value falls below minimum
```

**7. Group-Specific Default Events**
```
ARTICLE 13A: GROUP DEFAULT EVENTS (immediate Put Option triggers):

(a) Company suffers material harm due to Group conflict
(b) Promoter establishes competing entity in violation of non-compete
(c) Any RPT without Investor consent (regardless of value)
(d) Company provides guarantee or collateral for Group obligations
(e) Capital allocation by Promoter disadvantaging Company vs. Group
(f) Company loses OMC contract due to Group competition
(g) Failure to disclose Group entity or material conflict within 30 days

REMEDIES upon Group Default Event:
→ Enhanced Put Option at 2× Investment Amount (not FMV)
→ Operational step-in rights for Investor
→ Appointment of Investor-nominated CEO
→ Constructive trust on profits diverted to Group
→ Personal liability of Promoters for all losses
```

---

## Promoter Personal Guarantee Framework

### When to Require
- Group SPV investments (mandatory)
- Early-stage pre-revenue companies
- Where promoter track record is limited
- Any investment where Group conflict risk exists

### Standard Guarantee Terms
```
PROMOTER GUARANTEE:
Scope: All Promoter obligations under SHA
       All Group conflict protections (Articles 3A, 13A)
       Buyout obligations (Put Option mechanics)

Joint and Several: Both/all Promoters liable for full amount

Pledge of Personal Assets:
- Minimum value: [50]% of Investment Amount
- Asset types: Real estate, listed securities, FDs
- Charge: First charge in favor of Investor
- Valuation: Annual update; 30-day top-up obligation if below minimum

Personal Guarantee triggers:
1. Group-Related Default Event
2. Failure to honor buyout obligations
3. Non-payment of liquidated damages
4. Fraud or willful misrepresentation
```

---

## Due Diligence — Checklist Templates

### Standard Legal DD
**Corporate:**
- [ ] Certificate of Incorporation, MOA, AOA (all amendments)
- [ ] Share capital history and current cap table
- [ ] Board and shareholder meeting minutes (3 years)
- [ ] Director and KMP appointments, DIN details
- [ ] Statutory registers (members, charges, contracts)
- [ ] ROC filing history; MGT-7 annual returns

**Contracts:**
- [ ] Material contracts (>₹[X] lakhs)
- [ ] Customer contracts (top 10 by value)
- [ ] Supplier/vendor contracts (top 10)
- [ ] Employment contracts (all KMPs)
- [ ] Lease and license agreements
- [ ] IP assignments and licenses

**Litigation & Compliance:**
- [ ] Pending and threatened litigation
- [ ] Regulatory proceedings and notices
- [ ] Tax filings, assessments, and demands
- [ ] Labor law compliance certificates
- [ ] Environmental approvals and renewals

### Group-Specific DD (Additional for Group SPV)
- [ ] Complete Promoter Group org chart with all entities
- [ ] All Group entities in same/adjacent sector (including planned)
- [ ] Locations of all Group plants vs. Protected Territory
- [ ] Management overlap: who serves which Group entities
- [ ] Financial flows between Company and any Group entity (3 years)
- [ ] Existing or contemplated RPTs between Company and Group
- [ ] Shared services: what, with whom, at what cost
- [ ] Group debt structures; cross-guarantees or cross-collateral
- [ ] Promoter personal financial statement and asset schedule
- [ ] Any OMC relationships shared or competed for within Group
- [ ] Feedstock supply situation and Group competition for same sources

### Financial DD
- [ ] Audited financial statements (3 years; or projections if pre-revenue)
- [ ] Management accounts (latest 12 months)
- [ ] Tax returns and assessments (3 years)
- [ ] Bank statements (12 months)
- [ ] Debtors and creditors aging analysis
- [ ] Fixed asset register
- [ ] Related party transaction disclosures

---

## Document Assembly Workflow

### Step 1: Structure Assessment
```
Classify transaction type:
□ Simple equity minority → Standard SHA + SSA
□ Integrated equity + loan → TFA + SHA + ICL + OMA
□ Group SPV → All of above + Group Conflict provisions + Personal Guarantees
```

### Step 2: Term Sheet
```
Negotiate binding and non-binding provisions:
Binding: Exclusivity (60-90 days), Confidentiality, Break-up fee, Governing law
Non-binding: Valuation, shareholding, governance terms (subject to DD)

Group SPV: Add "Special Note: Group Structure Protections" section prominently
```

### Step 3: Due Diligence
```
Standard: Legal, Financial, Tax, Commercial, Technical
Group SPV: Add Group-Specific DD workstream
Output: DD Report with findings, risk matrix, open items
```

### Step 4: Definitive Agreements
```
Draft order:
1. Transaction Framework Agreement (if multi-doc)
2. Shareholders Agreement(s)
3. Share Subscription Agreement
4. Inter-Corporate Loan Agreement (if applicable)
5. Operations Management Agreement (if applicable)
6. Ancillary: Personal Guarantees, Asset Pledges, Employment Deeds
```

### Step 5: Corporate Approvals
```
Obtain BEFORE execution:
□ Board Resolutions (all entities)
□ Shareholder Resolutions (if required for specific items)
□ Special Resolutions (Section 185 — if common director on borrower board)
□ Related Party Transaction approvals (Companies Act)
□ AoA amendment approval (if changing share capital or rights)
```

### Step 6: Stamp Duty and Execution
```
□ Determine applicable stamp duty (consult local counsel)
□ Execute ALL documents at SAME location (stamp duty optimization)
□ Recommended: Execute in Mumbai (Maharashtra) for most transactions
□ Use SHCIL e-stamping for Maharashtra documents
□ Retain originals; circulate copies to all parties
```

### Step 7: Closing and Post-Closing
```
At Closing:
□ Fund transfer confirmation
□ Share allotment and certificates
□ Statutory registers updated
□ Board constitution updated

Within 30 days:
□ Form PAS-3 filed with ROC (allotment return)
□ Form MGT-14 filed (special resolutions)
□ FC-GPR filed (if foreign investor — FEMA)
□ Quarterly reporting cadence established
□ Compliance certificate process activated
```

---

## Standard Definitions Library

```
"Affiliate" means, with respect to any Person, any other Person that
directly or indirectly Controls, is Controlled by, or is under common
Control with such Person. [Note for Group SPV: Group entities are Affiliates
of Promoters but NOT of the Company for permitted transaction purposes.]

"Annual Business Plan" means the annual operating plan approved by
the Board detailing projected revenues, expenditures, capital requirements,
production targets, and KPIs.

"Business Day" means any day other than Saturday, Sunday, or a public
holiday in India.

"Change of Control" means (a) acquisition by any Person of more than 50%
of voting securities; (b) merger where existing shareholders hold <50%
post-transaction; or (c) sale of all or substantially all assets.

"Closing Date" means the date on which the Investment is completed per
the terms of the Share Subscription Agreement.

"Commercial Operations Date" or "COD" means the date on which the
[Plant/Project] commences commercial production/operations, certified by
an independent technical expert acceptable to the Investor.

"Control" means possession, directly or indirectly, of the power to direct
or cause the direction of management or policies of a Person, whether through
voting securities, contract, or otherwise.

"Encumbrance" means any mortgage, charge, pledge, lien, hypothecation,
assignment by way of security, security interest, title retention, preferential
right, trust arrangement, or other encumbrance of any kind.

"Fair Market Value" or "FMV" means the fair market value as determined by
an independent SEBI-registered merchant banker or Category I CA using industry-
standard DCF methodology or comparable transaction analysis, appointed by mutual
consent (or failing agreement, by [ICAI/specified institution]).

"Free Cash Flow" means net profit after tax, less debt service payments,
less mandatory capex, less statutory reserves, as per audited accounts.

"Fully Diluted Basis" means the total number of Shares assuming (a) conversion
of all convertible securities; (b) exercise of all options, warrants, and rights;
and (c) vesting of all ESOP grants.

"Group" or "Promoter Group" means collectively: (i) the Promoters; (ii) any
holding company, subsidiary, or associate company of the Promoters; (iii) any
entity in which any Promoter holds directly or indirectly more than 10% equity
or voting rights; (iv) any entity controlled by or under common control with any
Promoter; (v) any entity in the same or adjacent business sector in which any
Promoter has any direct or indirect interest; and (vi) relatives of Promoters
(as defined under Companies Act 2013) with business interests.

"Group Conflict" means any situation where interests of the Company and any
other Group entity are materially divergent, including competition for customers,
feedstock, resources, management, capital allocation, technology, or business
opportunities.

"Liquidation Preference Amount" means the amount payable to Investor on a
Liquidation Event, being the higher of: (a) [X]× Investment Amount; or
(b) Investment Amount + [Y]% per annum compounded [monthly] from Closing Date.

"Material Adverse Effect" means any event, occurrence, or condition materially
and adversely affecting the business, assets, liabilities, financial condition,
operations, or prospects of the Company, or the ability of any Party to perform
its material obligations under this Agreement.

"Related Party" has the meaning in Section 2(76) of the Companies Act, 2013,
and Ind AS 24. All Group entities shall be deemed Related Parties.

"Related Party Transaction" means any transaction, arrangement, or dealing
between the Company and any Related Party, including any transfer of value,
regardless of commercial characterization or quantum.

"Restricted Period" means the period commencing on the date of this Agreement
and ending [2] years after the LATER of: (i) the date on which the Investor
ceases to hold any Shares; or (ii) the date on which any Promoter ceases
employment or engagement with the Company.

"Transaction Documents" means this Agreement, the Share Subscription Agreement,
the [Inter-Corporate Loan Agreement], [TFA], and all other agreements executed
in connection with the transactions contemplated hereby.
```

---

## Boilerplate Clauses

### Governing Law and Jurisdiction
```
This Agreement shall be governed by and construed in accordance with the
laws of India. Subject to the Arbitration clause, the courts at Mumbai
shall have exclusive jurisdiction over all disputes arising hereunder.
```

### Arbitration (Domestic)
```
Any dispute arising out of or in connection with this Agreement shall be
finally resolved by arbitration under the Arbitration and Conciliation Act,
1996:
- Seat: Mumbai, India
- Arbitrators: [1 / 3] arbitrator(s) [for 3: each party appoints 1, third mutually]
- Language: English
- Venue: Mumbai
- Interim Relief: May be sought from competent courts notwithstanding arbitration
```

### Notices
```
All notices shall be in writing and delivered: (a) personally; (b) by
registered post or reputable courier; or (c) by email with delivery
confirmation. Effective upon: (a) delivery if personal; (b) [5] Business
Days after posting; (c) upon confirmed receipt if by email.
```

### Amendment
```
No amendment or modification shall be effective unless in writing and signed
by all Parties (or, for Reserved Matter amendments, by Parties holding the
requisite consent thresholds specified in this Agreement).
```

### Counterparts and Electronic Signatures
```
This Agreement may be executed in counterparts, each an original, all
together constituting one agreement. Electronic signatures shall be valid
and binding. PDF counterparts shall be treated as originals for all purposes.
```

---

## Investment Negotiation Principles — Learned from Practice

### G2G / Operator-Cum-Investor Philosophy
*"We are not institutional investors who sit back and collect returns. We are operator-cum-investors who roll up our sleeves, help make decisions, and share accountability. Unless our neck is also on the line, everything becomes consultancy — and we don't want that."*

**Implications for deal terms:**
- Board seats justified by contribution, not just shareholding
- Reserved matters reflect active oversight, not passive approval-seeking
- Non-compete provisions protect the shared work, not just the investment
- Personal guarantees align incentives ("neck on the line")
- Expedited consent protects operational agility without surrendering control

### Positional Negotiation — Key Principle
- Board seats: Start with 2; never accept less than 1 full board seat + meaningful observer rights
- Reserved matters: Start comprehensive; trade less-critical items if needed
- Non-compete scope: Lead with Global for core; accept India for adjacencies
- Liquidation preference: Participating preferred with dual-trigger formula is standard
- Group protections: Non-negotiable in Group SPV structures; offer to fund faster in exchange

---

## Compliance Reference

### ROC Forms Quick Reference
| Event | Form | Deadline |
|-------|------|----------|
| Share allotment | PAS-3 | 30 days |
| Special resolution filing | MGT-14 | 30 days |
| Director appointment | DIR-12 | 30 days |
| Charge creation | CHG-1 | 30 days |
| Annual Return | MGT-7 | 60 days from AGM |
| Financial Statements | AOC-4 | 30 days from AGM |
| Foreign investment | FC-GPR | 30 days of allotment |

### Statutory Limits — Inter-Corporate Loans (Section 186)
```
Maximum Loan/Investment by Company = HIGHER OF:
(A) 60% × (Paid-up Share Capital + Free Reserves + Securities Premium); OR
(B) 100% × (Free Reserves + Securities Premium)

Amounts exceeding this limit require Special Resolution at General Meeting.
```

---

**DISCLAIMER:** This skill provides guidance and templates but does not constitute legal advice. Engage qualified Indian legal and tax counsel before executing any transaction. Indian company law and tax law are frequently amended — verify current provisions before relying on this skill.
