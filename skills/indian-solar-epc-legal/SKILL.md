---
name: indian-solar-epc-legal
description: "Use when reviewing, comparing, or drafting construction, development, and operations contracts for Indian solar projects — EPC agreements, Project Development Agreements (PDA), ground-mount O&M Agreements, and amendments. Covers PDA-vs-EPC gap analysis, Entire Agreement clause strategy, amendment drafting, warranty taxonomy (design-intent vs equipment vs workmanship/DLP), PPA-alignment, JDVVNL/DISCOM commissioning, insurance requirements, and PDA-version comparison. Also covers O&M agreement redlining: PR guarantee/PLD mechanics, tiered SLAs, ground-mount site security, DGR cleaning schedules, liability-cap carve-outs, and fee/escalation drafting. Use whenever the user wants to review, redline, or negotiate an O&M agreement — including a tracked-changes (.docx) redline — even without mentioning EPC or PDA. Jurisdiction: India (Companies Act 2013, Arbitration Act 1996, Employees' Compensation Act 2010, IRDAI). Scheme: PM-KUSUM Component-A, JDVVNL/Rajasthan tenders, ground-mount RESCO/IPP portfolios."
---

# Indian Solar EPC Legal
### Version 1.2 — Drawn from Project Alpha 2.4 MWp Project (TENDER-A, Dec 2025), Project Beta 2.0 MW Project (TENDER-B, Apr 2026), and the Developer Rajasthan ground-mount O&M Agreement redline (Jun 2026)

## Overview

This skill covers construction and development contract review, gap analysis, and amendment drafting for Indian solar projects — specifically the RESCO/OPEX model where Green2Green (Developer) owns the asset, an EPC contractor builds it, and the SPV sells power to a DISCOM under a 25-year PPA.

It is based on live work on two JDVVNL PM-KUSUM projects:
- **Project 1 (Project Alpha):** PDA signed 16 December 2025 — SPV Alpha Pvt Ltd SPV, the EPC contractor, JDVVNL TENDER-A, LOA holder: Anchor (third-party promoter). 11-milestone structure, INR 6.48 Cr EPC.
- **Project 2 (Project Beta):** PDA dated 1 April 2026 — SPV Beta Pvt Ltd SPV, the EPC contractor (LOA holder), JDVVNL TENDER-B, 14-milestone structure, INR 6.90 Cr (Annexure 3) / INR 6.48 Cr (Clause 5.1.1 — internal inconsistency).

**Companion skills — load together when relevant:**
- `Indian PE VC Legal Core` — for SPV SHA, investment documents, ICL
- `Indian PE VC Legal NDA` — for pre-investment NDAs with EPC contractors or investors
- `Indian PE VC Legal ODI` — if the EPC or investor is cross-border
- `Indian PE VC Legal Compare` — when comparing two versions of a PDA or any other legal document
- `docx` — for producing a tracked-changes (.docx) redline of an O&M, EPC, or PDA document (see `references/om_agreement_playbook.md` Section 8 for the workflow)

---

## Quick Reference — Contract Types

| Document | Purpose | Key Gaps to Check |
|---|---|---|
| Project Development Agreement (PDA) | Tripartite: Developer + SPV + Contractor. Covers EPC scope, milestones, payment. | CUF warranty, DLP, insurance specifics, commissioning gate |
| EPC Agreement | Bilateral: Developer/SPV + Contractor. More standard international form. | Entire Agreement clause conflict if PDA already signed |
| O&M Agreement | Operation and maintenance post-COD. | DLP/workmanship costs (Contractor's cost, not O&M fee); PR guarantee/PLD; SLA tiers; site security; cleaning methodology — see `references/om_agreement_playbook.md` |
| First Amendment to PDA | Supplements signed PDA without replacing it. | Numbering, cross-references, Entire Agreement clause interaction |
| PPA | SPV ↔ DISCOM. Upstream obligations flow down to EPC through PDA. | CUF liability, commissioning process, PBG, insurance |

---

## O&M Agreement Review and Redlining

For ground-mount O&M agreements specifically (multi-project portfolios,
RESCO/IPP ownership, post-COD operations), read
**`references/om_agreement_playbook.md`** before drafting any redline.
It covers the seven categories that come up in almost every O&M review:

1. PR Guarantee and Performance LDs (PLD) — compensation percentage,
   exclusions, tie to PPA tariff
2. Tiered Corrective Maintenance SLA (Major/Minor, response vs.
   rectification windows, spares carve-out)
3. Ground-mount Site Security (watch & ward, CCTV, fencing inspections)
4. Module Cleaning Methodology (DGR-driven, soiling-loss cap)
5. Liability Cap Carve-Outs (PLDs excluded from the general cap)
6. Fee and Escalation drafting mechanics (basis, GST treatment,
   compounding — commercial figures always come from the user, never
   assumed)
7. Drafting Fixes and Internal Consistency (numeral/word mismatches,
   defined-term usage, schedule cross-references, placeholder flagging)

**Default posture is Company (asset owner) side** — tightening
Contractor obligations. If the user is representing the Contractor,
the playbook's negotiation-posture table shows how to flip each topic.

The playbook also documents the docx tracked-changes workflow
(Section 8) for producing the actual redline file, including a known
pitfall around stale file views in the bash sandbox when editing large
XML files incrementally.

---

## Decision 1: Separate EPC vs Amendment to PDA

**When the contractor resists a separate EPC after a PDA is already signed:**

```
RISK OF SEPARATE EPC AFTER PDA IS SIGNED:

PDA Clause 14.2 (Entire Agreement): "This Agreement constitutes the entire
agreement between the Parties with respect to the subject matter hereof and
supersedes all prior negotiations, representations, warranties..."

→ A new EPC executed after PDA creates ambiguity: which document governs?
→ If there is any inconsistency, litigation risk is high.
→ Courts may treat the later-executed EPC as superseding the PDA.
→ Or treat them as separate co-existing agreements → paralysis in disputes.

RECOMMENDATION: If PDA already signed and covers EPC scope, use a
FIRST AMENDMENT TO PDA — not a new EPC. This:
→ Explicitly preserves the PDA and supplements it
→ Avoids the Entire Agreement ambiguity
→ Can be structured to only address gaps (not re-draft the whole agreement)
→ Is harder for the contractor to resist on principle
```

**When to use a standalone EPC instead:**
- PDA has not yet been signed, or
- PDA covers only development/land activities (not construction), or
- PDA explicitly contemplates a separate EPC as a downstream document

---

## Decision 2: Gap Analysis Scorecard

Before drafting any amendment, run a structured gap analysis against five categories. Produce a colour-coded scorecard table (Red / Amber / Green) for use in negotiations.

```
FIVE-CATEGORY GAP ANALYSIS FRAMEWORK:

Category 1 — SCOPE AND SPECIFICATIONS
  □ Is the EPC scope unambiguously defined (MWp, MWac, BOQ)?
  □ Are technical standards referenced (IS/IEC, MNRE, tender specs)?
  □ Is there a clear Annexure for BOQ and project schedule (CPM format)?
  □ Is the Annexure actually populated (or left blank)?

Category 2 — PERFORMANCE AND WARRANTY
  □ CUF warranty (design-intent) — in the document?
  □ P50 Yield Report obligation before construction?
  □ Baseline performance test at COD?
  □ DLP / workmanship warranty period defined (5 years standard)?
  □ Equipment manufacturer warranty pass-through at COD?

Category 3 — PAYMENT AND SECURITY
  □ Milestone schedule (Annexure) populated with amounts and dates?
  □ Performance Bank Guarantee from EPC contractor?
  □ Retention mechanism (if applicable)?
  □ Final commissioning milestone tied to formal commissioning certificate?
  □ Internal consistency: does Annexure 3 total = Clause 5.1.1 stated price?

Category 4 — COMMISSIONING AND HANDOVER
  □ Commissioning certificate process defined?
  □ Aligned with PPA's actual commissioning process (see PPA Section below)?
  □ Owner's Engineer role defined?
  □ PCCC (pre-commissioning compliance certificate) required?
  □ SEDM/RMS integration required as commissioning condition?

Category 5 — INSURANCE AND LIABILITY
  □ Workmen's Compensation — statutory minimum?
  □ CAR insurance — at 100% of contract price?
  □ Public Liability — minimum INR 1 Cr?
  □ Professional Indemnity?
  □ Developer and SPV named as co-insured + Loss Payee on CAR?
  □ Non-cancellation notice (30 days minimum)?

Score each item:
🔴 RED = completely absent, critical gap
🟡 AMBER = present but vague / incomplete / no amounts
🟢 GREEN = adequately covered
```

---

## Warranty Taxonomy — Solar EPC

The three warranty types are legally distinct. Do not conflate them.

```
WARRANTY TYPE 1: DESIGN-INTENT WARRANTY (Clause 15 pattern)
─────────────────────────────────────────────────────────────
What it covers:  The plant was DESIGNED correctly — layout, equipment
                 selection, sizing, system configuration — to achieve target CUF.
What it does NOT cover:
  → Manufacturing defects in equipment
  → Equipment failure during operation
  → Operational generation shortfall post-COD

Remedies:        Rectification of design deficiencies only.
Verification:    P50 Yield Report by Independent Energy Assessor
                 (before civil works begin — this is the key trigger).
Exclusions (must align with PPA):
  → Grid non-availability (PPA Art. 4.3.2 — explicitly excused)
  → Force Majeure (PPA Art. 4.3.4 — explicitly excused)
  → P90 irradiance deficit — add ONLY with proviso that P50 Yield
    Report was prepared using approved data sources (IMD/NASA/Solargis)
    → Without the proviso, Contractor can use inflated irradiance assumptions
      to shelter behind P90 even when the design was poor.

Survival:        Until O&M Agreement executed, capped at 180 days from COD.

WARRANTY TYPE 2: EQUIPMENT WARRANTY (Clause 15A pattern)
─────────────────────────────────────────────────────────────
What it covers:  Manufacturer defects in the installed equipment.
What it does NOT cover:  Design adequacy (that's Warranty Type 1).

Minimum standards:
  → Modules:     10-year product warranty + 25-year linear power output
                 (degradation ≤ 0.6% p.a. or manufacturer standard)
  → Inverters:   5-year performance warranty from COD
  → Transformers: 2-year warranty from COD
  → MMS:         10-year structural warranty from COD

Obligations:
  (a) Warranty maintenance during construction — no voiding acts.
  (b) Warranty Assignment Schedule within 15 days of COD:
        - List of all equipment with serial numbers and warranty terms
        - Executed assignment letters from manufacturers to Developer/SPV
        - Or tripartite recognition agreements
  (c) ALMM compliance for modules and inverters (MNRE approved list).

KEY LESSON: Without Clause 15A, a manufacturing defect leaves you with
a direct claim only against the manufacturer — if the warranty is even
registered in your name. Most contractors register warranties in their
own name. You find out at Year 3 when a batch of modules fails.

WARRANTY TYPE 3: WORKMANSHIP / DLP (Clause 17 / O&M pattern)
─────────────────────────────────────────────────────────────
What it covers:  Defects in installation and workmanship (bad wiring,
                 poor earthing, incorrect mounting, water ingress from
                 poor sealing) discovered post-COD.
Standard period: 5 years from COD.

Deferral to O&M is acceptable IF:
  → The O&M Agreement explicitly states that workmanship defects
    during the first 5 years are at the CONTRACTOR's sole cost.
  → The language is: "Contractor shall rectify at its own cost all
    defects attributable to EPC workmanship" — NOT billed as O&M fees.
  → Confirm this in writing (even in the PDA Amendment) before the
    O&M Agreement is drafted. If it's not locked in now, it will
    disappear in the O&M negotiation.
```

---

## PPA Alignment Methodology

Before finalising any EPC/PDA clause, cross-check it against the PPA. The EPC contractor's obligations should mirror the SPV's obligations to the DISCOM — otherwise you bear the gap.

```
ALIGNMENT CHECKLIST — READ THESE PPA ARTICLES FIRST:

Article 1.1 — "Guaranteed / Minimum CUF" definition
  → Fixed at 17% for JDVVNL TENDER-A. No deration permitted.
  → Annual calculation: 1 April to 31 March.
  → Verify EPC CUF warranty uses identical definition and calculation.

Article 4.3.2 — Generation shortfall liability
  → SPV liable only for shortfall "on account of reasons solely
    attributable to the SPG."
  → Grid non-availability explicitly excused (but interpretive).
  → P90 irradiance NOT explicitly excused in PPA — gap risk: PPA
    may hold SPV liable for poor irradiance year, but EPC Clause 15.1(iii)
    excuses the contractor. Always add the approved data source proviso.

Article 4.3.4 — Compensation calculation
  → Minimum 25% of shortfall value at PPA tariff.
  → Force Majeure explicitly excused.

Article 4.6 — Acceptance/Performance Test
  → Must be certified by JDVVNL's designated official before synchronisation.
  → NOT a third-party QCC. JDVVNL uses its own engineers.

Articles 5.1.5–5.1.6 — Commissioning process
  → See Commissioning section below.

Article 8 — Insurance
  → SPV's insurance obligations to JDVVNL (operational period).
  → These are SEPARATE from EPC contractor's construction-period insurance.
  → the EPC contractor/contractor will conflate these. Push back clearly.

Article 4.5 / 2.5 — PBG
  → SPV's PBG obligation to JDVVNL.
  → Whether to flow down to EPC contractor is a separate commercial decision.
```

---

## Commissioning Certification — JDVVNL / Rajasthan DISCOM Process

This is the most commonly misunderstood clause in PM-KUSUM EPC documents.

```
COMMON DRAFTING ERROR (DO NOT USE):
  "Final payment conditional on receipt of Quality Compliance
   Certificate (QCC) from JDVVNL Authorised Inspector."

WHY IT IS WRONG:
  JDVVNL does not appoint a separate 'Authorised Inspector' for QCC.
  This concept does not exist in the PPA or in TENDER-A.
  If you write this, the final payment condition can never be triggered,
  or the condition will be waived (losing your protection).

CORRECT STRUCTURE — TWO-STAGE GATE:

Stage 1: Pre-Commissioning Compliance Certificate (PCCC)
  → Issued by: Owner's Engineer appointed by Developer
  → Confirms: Plant installed per TENDER-A + PDA specs, ready for sync
  → Timing: Before Contractor notifies JDVVNL for synchronisation
  → Process:
      (a) 15-day notice to OE of readiness
      (b) All tests (DC/AC insulation, earthing, functional, RMS) done
          in OE's presence with signed test reports
      (c) Non-conformances rectified within 15 days
      (d) OE issues PCCC within 5 business days of satisfactory completion

Stage 2: JDVVNL Commissioning Certificate
  → Issued by: Synchronisation and commissioning committee
              (XEN/AE M&P + XEN/AE O&M from JDVVNL + SPG representative)
  → Basis: PPA Articles 4.6 and 5.1.5–5.1.6
  → Required documents (LoA Annexures):
      - Installation Report (LoA Annexure-II) — signed by JDVVNL
      - Connectivity Report (LoA Annexure-III)
      - Synchronisation Certificate (LoA Annexure-IV)
      - Commissioning Certificate (LoA Annexure-V)
  → Notice requirements: 30-day preliminary + 15-day final to JDVVNL

PAYMENT GATE: Both Stage 1 AND Stage 2 required. Neither alone sufficient.
RESPONSIBILITY: Contractor is primary contact with JDVVNL committee and
                owns all document preparation and submission.
```

---

## Insurance — Minimum EPC Construction Period Requirements

These are separate from (and in addition to) SPV's PPA insurance obligations (PPA Article 8).

```
REQUIRED POLICIES (EPC contractor to maintain):

1. Workmen's Compensation and Employer's Liability
   → Statutory minimum per Employees' Compensation Act 2010
   → All workmen, labourers, supervisors, sub-contractor personnel
   → Covers occupational disease

2. Public Liability (Third Party)
   → Minimum: INR 1,00,00,000 (₹1 Crore) per occurrence
   → Bodily injury, death, third-party property damage

3. Contractor's All-Risk (CAR)
   → Minimum: 100% of Contract Price
   → All materials, equipment, works — transport through installation
   → Developer AND SPV named as CO-INSURED and LOSS PAYEE

4. Professional Indemnity
   → Minimum: INR 50,00,000 (₹50 Lakh) per claim
   → Design defects, professional errors/omissions

5. Motor Vehicle
   → All on-site and access-road vehicles
   → Third-party liability per Motor Vehicles Act 1988

ADDITIONAL CONDITIONS (non-negotiable):
  → Non-cancellation notice: 30 days minimum to Developer and SPV
  → All insurers: IRDAI-licensed
  → Documents due: 15 days from Amendment/PDA effective date
  → Renewal certificates: 10 days before expiry

CONTRACTOR'S DEFLECTION TO WATCH FOR:
  "Insurance is already in the PDA."
  → Check the actual PDA clause. If it says "obtain all applicable
    insurance policies" without amounts, without co-insured requirement,
    without non-cancellation clause — it is NOT adequate.
  → Frame enhanced clause as "we are just specifying what 'applicable' means."
```

---

## Amendment Drafting Structure

When drafting a First Amendment to an existing PDA/EPC, use this section structure:

```
SECTION 1:  Preamble — parties, CINs, Amendment Effective Date
SECTION 2:  Negotiation Record — table documenting each clause
            disposition (accepted / revised / dropped) with colour coding.
            This is your evidence trail if there is a dispute later.
SECTION 3:  Recitals — reference the PPA, original PDA, and what
            this Amendment is designed to address.
SECTION 4:  Definitions — add only new definitions; carry forward
            PDA defs by reference.
SECTION 5+: Substantive clauses (one section per new/amended clause).
            Each section should open with an info box explaining what
            the clause replaces and why.
FINAL:      General Provisions (governing law, entire agreement,
            counterparts, stamp duty, costs).
EXECUTION:  Three-party signature blocks with witness lines.
FOOTER:     "Initials: _______ (Developer) | _______ (Contractor) |
             _______ (SPV)" — on every page.
DISCLAIMER: "For discussion purposes only. Not legal advice. Seek
            independent counsel before execution."
```

**Negotiation Record table columns:**
`Clause | the EPC contractor/Counterparty Position | Our Position | Outcome (colour)`

Colour coding: 🟢 Revised/retained | 🔵 New addition | 🟡 Deferred | ⬜ Dropped

---

## P50 Yield Report — Pre-Construction Obligation

Critical protection that is almost always absent in Indian EPC/PDA documents.

```
WHAT IT IS:
  An energy yield assessment by an Independent Energy Assessor,
  demonstrating the designed plant will achieve minimum P50 generation
  (i.e., 50% probability of exceedance — median expected output).

WHY IT IS ESSENTIAL:
  Without it, the EPC contractor can claim "design was correct" based
  on their own calculations using unverified irradiance data. You have
  no independent verification before INR 5+ Crore is spent on civil works.

MINIMUM REQUIREMENTS FOR THE REPORT:
  → Prepared by: MNRE/CERC empanelled agency or Developer-approved assessor
  → Data source: Site-specific TMY data from IMD, NASA POWER, or Solargis
                 (NOT generic Rajasthan irradiance data)
  → Accounts for: Specific module, inverter, MMS, layout as per BOQ
  → Submitted: ≥ 15 days before civil works commence
  → Timeline: Developer has 10 business days to approve; silence = deemed accepted

REMEDIATION TIMELINE (if report shows shortfall):
  → Contractor has 21 business days to resubmit revised report
  → 10-day extension if delay is attributable to assessor availability
    (with 5-day written notice before original deadline expires)
  → Cost of design revision only — procurement re-cost excluded unless
    BOQ changes exceed 5% of total equipment value

KEY LESSON: The irradiance data source must be specified, not left to
the contractor. Without this, a contractor can use inflated irradiance
assumptions (common in Rajasthan) to justify their design while
protecting themselves from P90 exclusion. The P50 Yield Report
obligation is your contractual audit of their design assumptions.
```

---

## Payment Milestones — Two Live Deal Structures

### Structure A: Project Alpha Project (TENDER-A, Dec 2025) — 11 Milestones, INR 6.48 Cr

Third-party LOA holder (Anchor) involved. Annexure 4 has separate Developer consultancy charges (INR 31.72 L total). Tighter back-end retention.

```
Milestone  Description                                              %      Amount (INR)
─────────────────────────────────────────────────────────────────────────────────────
1          Mobilisation Advance                                     5%     32,40,000
2          Soil Investigation + Contractor Mobilisation at site     2.5%   16,20,000
           + Pre-Engineering
3          Fencing, Area development, Piling / Foundations          2.5%   16,20,000
4          Delivery of MMS Materials at site                        10%    64,80,000
5          Delivery of Inverters at site                            5%     32,40,000
6          Delivery of Cables and Connectors at site                5%     32,40,000
7          Delivery of Transformers and Panels at site              5%     32,40,000
8          Against dispatch of Solar Module                         30%  1,94,40,000
9          Receipt of BOS at site + completion of 80% work          15%    97,20,000
10         Civil & Infra development and erection works             10%    64,80,000
11         Plant Commissioning                                       10%    64,80,000
           TOTAL                                                   100%  6,48,00,000
```

Separate Annexure 4 charges (paid by Developer to Contractor outside the EPC sum):
- INR 10,00,000 on PDA/SHA/POA signing
- INR 10,00,000 on issuance of SH-1 & SH-4
- INR 3,52,000 land lease (6.4 acres × INR 27,500)
- INR 3,20,000 land aggregation (6.4 acres × INR 50,000)
- INR 5,00,000 bank finance charges (on sanction letter)
- **Annexure 4 Total: INR 31,72,000**

### Structure B: Project Beta Project (TENDER-B, Apr 2026) — 14 Milestones

the EPC contractor holds LOA directly (no third-party promoter). Annexure 4 marked "NA" — charges absorbed into EPC milestone stream.

```
Milestone  Description                                              %      Amount (INR)
─────────────────────────────────────────────────────────────────────────────────────
1 *NEW*    On Signing of PDA, Pledge, SHA and POA (50%) +          5%     34,50,000
           On issuance of SH-1 & SH-4 (50%)
2 *NEW*    Land Aggregation Charges                                 0.75%   5,17,500
3 *NEW*    Project Finance Approval — 50% on sanction letter,      0.75%   5,17,500
           50% on first disbursement
4          Mobilisation Advance                                     4%     27,60,000
5          Soil Investigation + Contractor Mobilisation at site     3%     20,70,000
           + Pre-Engineering
6          Fencing, Area development, Piling / Foundations          2.5%   17,25,000
7          Delivery of MMS Materials at site                        9%     62,10,000
8          Delivery of Inverters at site                            5%     34,50,000
9          Delivery of Cables and Connectors at site                5%     34,50,000
10         Delivery of Transformers and Panels at site              5%     34,50,000
11         Against dispatch POST PDI of Solar Module               45%  3,10,50,000
12         Receipt of BOS at site + completion of 80% site work     5%     34,50,000
13         Civil & Infra development and erection works             5%     34,50,000
14         Plant Commissioning                                       5%     34,50,000
           TOTAL (per Annexure 3)                                  100%  6,90,00,000
           *** INCONSISTENCY: Clause 5.1.1 states INR 6,48,00,000 ***
```

### Key Differences Between Structure A and B

| Element | Structure A (Project Alpha) | Structure B (Project Beta) | Risk / Note |
|---|---|---|---|
| Solar module dispatch | 30% | 45% (+15pp) | Major front-loading; 85% paid by module dispatch |
| BOS + 80% work | 15% | 5% (−10pp) | Completion leverage severely reduced |
| Civil & Infra | 10% | 5% (−5pp) | Completion leverage reduced |
| Commissioning | 10% | 5% (−5pp) | Final gate payment halved |
| Consultancy/Signing | Annexure 4 separate | Milestone 1 (5%) | Absorbed into EPC; amount effectively higher |
| Land aggregation | Annexure 4: INR 3.20L (per acre) | 0.75% = INR 5.17L | INR 1.97L higher in B; verify justification |
| Finance fee | Annexure 4: INR 5.00L fixed | 0.75% = INR 5.17L | Marginally higher in B; tied to actual sanction |
| Land lease charge | Annexure 4: INR 3.52L | ABSENT | Must confirm whether applicable and how covered |
| Module trigger | "Dispatch" | "Dispatch post PDI" | Post-PDI is tighter; clarify PDI process |
| Back-end retained (post-module) | 35% | 15% | Critical difference in completion leverage |

### Payment Front-Loading Risk Assessment

```
CUMULATIVE PAYMENTS BY STAGE (Structure B vs A):

Before any site work (signing + land + finance + mobilisation):
  A: 5%  (mobilisation only)
  B: 10.5%  (signing 5% + land 0.75% + finance 0.75% + mobilisation 4%)

At module dispatch (cumulative):
  A: 70%  (milestones 1–8)
  B: 85%  (milestones 1–11)

Remaining after module dispatch (completion leverage):
  A: 30%  (INR 1.94 Cr)
  B: 15%  (INR 1.03 Cr)

CONCLUSION: If the EPC contractor slows down after module dispatch in Structure B,
the Developer's financial leverage is half of what it was in Structure A.
Negotiate to bring module dispatch back to 35–38% and reinstate
BOS/Civil/Commissioning to 8–10% each.
```

### Internal Consistency Check — ALWAYS DO THIS

Before finalising any PDA or amendment, run this cross-check:

```
1. Add up all Annexure 3 milestone amounts.
2. Compare to stated Contract Price in Clause 5.1.1 (or equivalent).
3. If different → STOP. Resolve before execution.

Structure B (Project Beta) had this exact error:
  Clause 5.1.1 says: INR 6,48,00,000 (copied from Project Alpha document)
  Annexure 3 sums to: INR 6,90,00,000 (new milestone amounts)
  Discrepancy: INR 42,00,000 (42 lakhs)
```

### Payment Gate Controls (recommended)

```
MILESTONE 3 (or any pre-construction milestone):
  Withheld until P50 Yield Report accepted

MILESTONE (BOS / completion):
  Withheld until PCCC from Owner's Engineer

FINAL COMMISSIONING MILESTONE:
  Withheld until BOTH:
  (a) PCCC from Owner's Engineer (Stage 1), AND
  (b) JDVVNL Commissioning Certificate (Stage 2)
  Any unrectified defects, outstanding LD, or amounts due from
  Contractor may be offset against final milestone
```

---

## Successive SPV / Second-Project Patterns

When the EPC contractor (or any contractor-promoter) creates a second project SPV from the same LOA portfolio, watch for these patterns:

```
PATTERN 1: COPY-PASTE CLAUSE ERRORS
  The second PDA is drafted by copying the first and changing party names,
  project details, and milestone amounts — but the clause body text (e.g.,
  contract price, capacity, rate) is not updated to match the new milestone table.
  RESULT: Internal inconsistency between clause body and Annexure.
  CHECK: Always cross-check Annexure 3 total against Clause 5.1.1.

PATTERN 2: ANNEXURE 4 DISAPPEARS
  The first PDA has a detailed Annexure 4 for developer charges (consultancy,
  land lease, bank finance). In the second PDA, Annexure 4 is marked "NA"
  and some charges are absorbed into the EPC milestone stream (at higher
  absolute amounts) while others (land lease) quietly disappear.
  CHECK: Verify whether each Annexure 4 charge from the first deal is either:
  (a) explicitly covered in the second deal (with amount), or
  (b) confirmed not applicable with a reason.

PATTERN 3: LOA HOLDER CHANGE
  First deal: third-party promoter (Anchor) holds LOA.
  Second deal: contractor (the EPC contractor) holds LOA directly.
  IMPLICATION: The contractor now controls both the LOA and the construction
  contract. In a dispute, they can more easily argue force majeure or
  regulatory grounds and may have conflicting interest in the SPV.
  CHECK: Review SHA protections — do they adequately cover a scenario
  where the LOA holder and contractor are the same entity?

PATTERN 4: MILESTONE FRONT-LOADING CREEP
  Each successive deal, the contractor pushes for a larger module dispatch
  payment and smaller back-end retention. The first deal was already
  relatively front-loaded at 30% for module dispatch. The second pushed it
  to 45%. Watch for this trend in third/fourth deals.
  CHECK: Benchmark against initial deal structure. Require justification
  for any increase beyond 30–35% at module dispatch stage.
```

---

## Common Contractor Deflections and How to Handle Them

```
DEFLECTION 1: "Generation warranty is already in the PDA."
RESPONSE: "The PDA incorporates PPA compliance as a construction standard —
that is not the same as a design CUF warranty with a verification mechanism.
We want a P50 Yield Report before civil works begin. That is a design-stage
check, not an operational one. It costs you nothing if your design is correct."

DEFLECTION 2: "JDVVNL won't appoint a third-party QCC inspector."
RESPONSE: "Agreed. We have reviewed the PPA (Articles 4.6 and 5.1.5–5.1.6)
and replaced the QCC reference with a two-stage gate: (a) our Owner's Engineer's
PCCC, and (b) the JDVVNL commissioning committee certificate. This is aligned
with how JDVVNL actually operates. It is more workable for you, not less."

DEFLECTION 3: "Insurance is already in the PDA."
RESPONSE: "The existing clause says 'obtain all applicable insurance policies.'
We are specifying what 'applicable' means — amounts, co-insured status,
non-cancellation terms. There is no additional cost to you if you are already
doing this correctly. If you are not, we need to know now."

DEFLECTION 4: "DLP should go in the O&M agreement."
RESPONSE: "Acceptable, provided the O&M Agreement explicitly states that
workmanship defects during the first 5 years are at your cost and not billed
as O&M fees. We will include this agreed position as a note in the PDA
Amendment so there is no ambiguity when the O&M is negotiated."

DEFLECTION 5: "Equipment warranty assignment is not standard practice."
RESPONSE: "ALMM-compliant modules and inverters from reputable manufacturers
all permit warranty registration in the project owner's name. This is standard
in project-financed solar. We are asking for registration and assignment —
not a renegotiation of the manufacturer's warranty terms."

DEFLECTION 6: "The milestone structure has changed because this is a different project."
RESPONSE: "We understand the project is different. Our concern is that the
module dispatch milestone has increased from 30% to 45% — a 15 percentage
point jump — while commissioning, civil, and BOS milestones have each been
halved. We need to understand the commercial rationale. Our preference is
to preserve a minimum of 8–10% for each of BOS, civil/erection, and
commissioning to ensure adequate completion leverage."

DEFLECTION 7: "The contract price in Clause 5.1.1 was a drafting oversight."
RESPONSE: "We understand. Before execution we need either: (a) Clause 5.1.1
updated to INR 6,90,00,000, or (b) Annexure 3 amounts proportionately reduced
to sum to INR 6,48,00,000. The decision on which number is correct is a
commercial one for both parties — we cannot execute a document with a
42-lakh internal inconsistency."
```

---

## Document Review Checklist — Before Signing Any PDA or Amendment

```
PRE-EXECUTION CHECKLIST:

□ Clause 14.2 (Entire Agreement) in original PDA — read it precisely.
  Does this Amendment supersede it correctly?

□ All new clause numbers checked against PDA numbering — no duplicates?

□ Blank fields completed: dates, places, CINs, Annexure references?

□ Annexure 3 total cross-checked against Clause 5.1.1 stated price?
  They MUST match. Flag as critical if they don't.

□ Annexure 4 — either populated or confirmed "NA" with reason for each
  item (consultancy, land lease, bank finance)?

□ Annexure 5 (Project Schedule) — populated or obligation to populate
  confirmed? (Both Project Alpha and Project Beta PDAs left this blank — do not repeat.)

□ P50 Yield Report — who is the IEA, and is the data source specified?

□ Insurance — has the contractor committed to provide policy schedules
  within 15 days of PDA/Amendment Effective Date?

□ DLP — is the agreed position (Contractor's cost in O&M) documented?

□ Equipment warranty assignment — has the Warranty Assignment Schedule
  deadline (15 days from COD) been confirmed?

□ COD trigger — does the document correctly identify JDVVNL Commissioning
  Certificate (not PCCC, not some other date) as COD trigger?

□ PPA commissioning deadline — 9 months from LOA. Is the EPC programme
  (Annexure 5 / CPM) consistent with this?

□ Payment withholding right — explicitly stated? (Developer may withhold
  payment for defective/incomplete work or as security against potential
  claims — must appear in Payment clause, not just general provisions.)

□ Stamp duty — who pays, and is the quantum reasonable?

□ All three parties signed? (Developer + SPV + Contractor)

□ Witnesses? (12-year limitation period vs 6-year — use witnesses)

□ Footer initials on every page?

□ Legal review confirmed in writing before execution?
```

---

## Key Lessons — Live Project Experience

```
LESSON 1: ENTIRE AGREEMENT CLAUSE IS THE DEAL-SHAPER (Project Alpha, Dec 2025)
The presence of PDA Clause 14.2 (Entire Agreement) made a separate EPC
the wrong approach. This one clause analysis changed the entire strategy
from a 40-page EPC to a targeted First Amendment. Always read the entire
agreement clause before deciding document structure.

LESSON 2: P90 IRRADIANCE EXCLUSION NEEDS A DATA SOURCE PROVISO
Without specifying that the P50 Yield Report must use IMD/NASA/Solargis
irradiance data, a contractor can inflate the P50 baseline, then claim
any underperformance is "below P90" and therefore excused. The exclusion
creates a trap if the underlying data is uncontrolled.

LESSON 3: JDVVNL DOESN'T ISSUE A QCC
The "QCC from JDVVNL Authorised Inspector" concept that appears in many
Indian solar EPC templates does not exist in the actual JDVVNL tender or
PPA process. Using it creates a payment gate that can never be triggered.
The correct process is PPA Articles 4.6 and 5.1.5–5.1.6: JDVVNL's own
engineering committee (XEN/AE M&P + XEN/AE O&M) certifies commissioning.

LESSON 4: DESIGN WARRANTY ≠ EQUIPMENT WARRANTY
A design-intent warranty capped at "rectification of design deficiencies"
leaves a full gap for manufacturing defects. Clause 15A (Equipment
Warranties) is a separate and distinct obligation. Without it, module
batch failures or inverter defects in Year 2-3 leave you with no
contractual recourse against the EPC contractor.

LESSON 5: DLP DEFERRAL MUST BE LOCKED IN NOW
If you agree to defer DLP to the O&M Agreement without capturing the
agreed position in writing, the O&M negotiation will reopen the question.
Lock in "Contractor's cost, not O&M fee" in the PDA Amendment. This is
your anchor for the O&M drafting.

LESSON 6: O&M AGREEMENT SHOULD NOT BE DRAFTED AFTER COD
The O&M Agreement should be executed before or concurrently with
commissioning. By COD, the leverage shifts entirely to the contractor.
Start O&M negotiation as soon as the PDA Amendment is signed.

LESSON 7: SECOND-DEAL PDAs ARE OFTEN COPY-PASTE WITH ERRORS (Project Beta, Apr 2026)
When a contractor reuses a PDA from a prior deal for a new SPV, the
clause body text (contract price, capacity) may not be updated to match
the new milestone amounts. Always reconcile Annexure 3 total against
Clause 5.1.1 — do not assume they match. In the Project Beta PDA,
Clause 5.1.1 stated INR 6.48 Cr while Annexure 3 summed to INR 6.90 Cr
(a 42-lakh discrepancy from the Project Alpha rates being carried over unchanged).

LESSON 8: MILESTONE FRONT-LOADING IS A PROGRESSIVE RISK
Each successive deal, the EPC contractor pushed for: more at module dispatch,
less at back-end completion milestones. Project Alpha was 30/35 (dispatch/post-
dispatch). Project Beta became 45/15. The direction of travel is clear.
Establish your floor — minimum 30% retained after module dispatch,
minimum 10% at commissioning — and hold it across all future deals.

LESSON 9: ANNEXURE 4 ABSORPTION IS NOT NEUTRAL
When a contractor moves Annexure 4 charges (consultancy, land, bank fee)
into the EPC milestone stream and marks Annexure 4 "NA", the amounts
often increase (e.g., land aggregation went from INR 3.20L per-acre to
INR 5.17L as a percentage). And items that don't fit easily (land lease)
quietly disappear. Always reconcile charge-by-charge, not just totals.
```

---

**DISCLAIMER:** This skill provides guidance and templates drawn from live project experience and does not constitute legal advice. Engage qualified Indian legal counsel before executing any construction, development, or operations contract. Regulatory requirements under MNRE, CERC, and state DISCOM tenders are subject to amendment — verify current provisions before relying on this skill.
