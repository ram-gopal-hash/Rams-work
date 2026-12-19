# O&M Agreement Playbook — Ground-Mount Solar (India)

### Source: the Developer Rajasthan portfolio O&M Agreement redline, June 2026

## Overview

This playbook covers operations and maintenance (O&M) agreements for
ground-mounted solar PV projects in India — typically a multi-project
portfolio structure where the Company (asset owner/RESCO) owns several
Projects listed in a schedule, and a Contractor provides O&M services
across the portfolio for a fixed term.

It captures the industry-standard protections that are routinely
**missing or under-specified** in Contractor-drafted O&M agreements,
and gives ready-to-use clause language for each. Use this alongside
the main skill's PPA-alignment and warranty-taxonomy sections —
the O&M Agreement is where the PDA/EPC's deferred obligations
(workmanship DLP, generation warranty) actually get enforced.

**When to use this playbook:**
- Reviewing or redlining a draft O&M agreement for a ground-mount portfolio
- Drafting tracked-change ("redline") edits to an O&M agreement in .docx
- Negotiating O&M fee, PR guarantee, SLA, or security terms with a contractor
- Checking an O&M draft for internal consistency before execution

---

## Negotiation Posture

**Default: Company (asset owner) side.** Unless told otherwise, this
playbook tightens the Contractor's obligations — because the Company
bears the revenue risk (RESCO/PPA tariff income depends on the plant
running) while the Contractor's incentive, absent firm SLAs and PLDs,
is to minimise cost and respond to issues at its own pace.

If asked to review or draft from the **Contractor side**, flip the
emphasis on each topic below:

| Topic | Company-side push | Contractor-side push |
|---|---|---|
| PR guarantee / PLD | Tie PLD to 100% of energy-loss value; carve out of liability cap | Cap PLD at a fraction of the O&M fee; keep inside overall liability cap |
| SLA response/rectification | Short, firm windows (hours, not "reasonable time") | Longer windows; broad force-majeure/parts-availability carve-outs |
| Security & site protection | Contractor bears cost of watch & ward, CCTV, fencing checks | Security is Company's responsibility or a pass-through cost |
| Cleaning frequency | DGR-driven, capped soiling loss (e.g., 3%) | Fixed low-frequency schedule regardless of soiling data |
| Liability cap | PLDs and IP/confidentiality breaches excluded from cap | Single all-in cap covering everything, set low |
| Fee escalation | Escalation tied to clear index/percentage, GST treated explicitly | Escalation vague or compounding ambiguously |

When asked to represent the Contractor, present the standard Company-side
position first (so the user knows what they're conceding), then draft the
Contractor-favourable version.

---

## 1. Performance Ratio (PR) Guarantee and Performance LDs (PLD)

### The gap

Many draft O&M agreements include a PR guarantee clause but either:
- Set the PLD at a token percentage (commonly seen: 80% of the
  energy-loss value), leaving the Company to absorb 20% of every
  shortfall even when the Contractor is fully responsible, or
- Define "energy-loss value" loosely without tying it to the PPA tariff.

### The fix

```
PERFORMANCE RATIO GUARANTEE — STANDARD STRUCTURE

1. Define Guaranteed PR (e.g., per Schedule C methodology, adjusted
   for temperature, irradiance, and soiling using an agreed
   measurement protocol — see Section 2 below for soiling).

2. Measurement period: typically each Contract Year, tested against
   actual generation vs. expected generation at Guaranteed PR.

3. PLD formula:
   PLD = (Guaranteed PR – Actual PR) × Plant Capacity × Reference
         Irradiation × PPA Tariff × [Compensation %]

4. Compensation % — THIS IS THE NEGOTIATION POINT.
   - Contractor-favourable drafts often start at 80%.
   - Company-side position: 100% of the energy-loss value. The
     Contractor guaranteed a PR; a shortfall attributable to the
     Contractor's maintenance failure should be made whole, not
     partially absorbed by the Company.
   - Rationale to give the Contractor: "If your maintenance meets
     the guaranteed PR, this clause costs you nothing. If it doesn't,
     the Company shouldn't bear part of the cost of your shortfall."

5. PR shortfall causes to EXCLUDE from PLD (align with PPA):
   - Grid unavailability / DISCOM backdown
   - Force Majeure
   - Irradiance below P90 (if EPC/PDA P50 Yield Report used an
     approved data source — see main skill's P50 Yield Report section)
   - Curtailment instructions from Company/DISCOM
```

### Drafting pattern (tracked-change ready)

When redlining an existing PR/PLD clause that says "...eighty percent
(80%) of the value of such shortfall in generation...", the tracked
change is a straightforward numeric and word substitution:

```
DELETE: "eighty percent (80%)"
INSERT: "one hundred percent (100%)"
```

Also check the clause for **internal consistency** between the
numeral and the spelled-out words — drafts copy-pasted from earlier
templates often have mismatches (e.g., "eighty percent (100%)").
Fix both halves together.

---

## 2. Tiered SLA Matrix for Corrective Maintenance

### The gap

Draft O&M agreements frequently use vague language like "Contractor
shall use reasonable efforts to rectify faults promptly" — which is
unenforceable. There is no way to determine a breach, and therefore
no trigger for the PLD or termination-for-cause clauses.

### The fix — Major/Minor classification with firm windows

```
CORRECTIVE MAINTENANCE SLA MATRIX

Step 1 — Define "Major" vs "Minor" faults:
  MAJOR: A fault that causes (a) shutdown of an inverter, combiner
         box, or transformer, or (b) loss of generation from a
         string/block representing more than [X]% of plant capacity,
         or (c) any fault posing a safety risk.
  MINOR: Any other fault not meeting the Major definition (e.g.,
         single-module issues, monitoring/communication faults,
         minor civil/fencing repairs).

Step 2 — Set response and rectification windows:

  MINOR faults:
    Response time:        24 (twenty-four) hours from notification/detection
    Rectification time:   48 (forty-eight) hours from notification/detection

  MAJOR faults:
    Response time:        48 (forty-eight) hours from notification/detection
    Rectification time:   7 (seven) days from notification/detection

Step 3 — Spare-parts carve-out (the only acceptable extension):
  Where rectification of a Major fault requires Spare Parts to be
  imported from outside India, the 7-day rectification window is
  extended by the documented procurement and shipping lead time —
  PROVIDED the Contractor (a) notifies the Company in writing within
  the 48-hour response window of the need to import, with supporting
  documentation (supplier quote, shipping estimate), and (b) uses
  expedited shipping where the cost differential is reasonable.
```

### Why "response" AND "rectification" — not just one

A single deadline ("Contractor shall fix faults within 48 hours")
conflates two different things: how fast the Contractor acknowledges
and gets someone on site, versus how fast the actual repair is done.
Splitting them gives the Company visibility (did the Contractor even
show up?) and makes partial non-performance measurable.

### Where to place this

If the main O&M body has a brief SLA clause, insert the full matrix
into the relevant Schedule (commonly "Schedule B — Scope of O&M
Services," under the Corrective Maintenance section) so it sits next
to the Preventive Maintenance schedule and spare-parts list. Add a
cross-reference from the main body clause to the Schedule.

---

## 3. Ground-Mount Security and Site Protection

### The gap

Rooftop O&M templates, when reused for ground-mount projects, omit
site-security obligations entirely — rooftop sites are inherently
more secure (located within a client's premises). Ground-mount sites
in rural/semi-urban Rajasthan locations face theft (cable, module,
inverter copper) and require active protection.

### The fix — standard ground-mount security package

```
SITE SECURITY AND PROTECTION OBLIGATIONS (Contractor's scope)

1. Watch & Ward:
   Round-the-clock (24x7) security personnel at each Project site,
   with logged shift handovers.

2. CCTV Surveillance:
   - Coverage of perimeter, inverter/transformer yard, and main gate.
   - Minimum 30 (thirty) days video retention, accessible to Company
     on request.
   - Functional-check obligation: Contractor to confirm camera
     uptime as part of routine preventive maintenance, with faults
     rectified per the Minor-fault SLA.

3. Perimeter Fencing:
   - Weekly visual inspection of perimeter fencing for breaches,
     damage, or vegetation encroachment, logged in the O&M report.
   - Any breach rectified within the Minor-fault SLA window (or
     immediately if it creates a safety/theft risk).

4. Incident Reporting:
   - Any theft, vandalism, or unauthorised access reported to
     Company within 24 hours, with FIR filed where applicable.
   - Loss of equipment due to inadequate security (i.e., Contractor
     failed to meet the above obligations) is NOT chargeable to
     Company under the O&M fee or insurance deductible pass-through.
```

### Drafting note

This is typically inserted as a new clause in the main body (e.g.,
"Section X — Site Security") with a cross-reference to a corresponding
new subsection in Schedule B for the operational detail (CCTV
retention period, inspection frequency). Splitting "obligation" (main
body) from "operational detail" (schedule) mirrors how the SLA matrix
is structured and keeps the main body readable.

---

## 4. Module Cleaning — DGR-Driven Methodology

### The gap

Fixed cleaning schedules ("Contractor shall clean modules once a
month") ignore the fact that soiling rates vary enormously by season
in Rajasthan — dust accumulation in the dry season is far faster than
during monsoon, when rain provides some natural cleaning. A flat
monthly schedule either under-cleans in peak dust season (PR drops,
triggering PLD that the Contractor could have avoided cheaply) or
over-cleans in monsoon (wasted cost, and water-use concerns).

### The fix — Daily Generation Report (DGR)-driven schedule with a soiling cap

```
MODULE CLEANING SCHEDULE

1. Default frequency:
   - Dry season (typically October–June in Rajasthan): every
     15 (fifteen) days
   - Monsoon season (typically July–September): every
     30 (thirty) days

2. Soiling-loss trigger (overrides the default frequency):
   Contractor shall monitor soiling loss using DGR data (comparing
   actual generation against expected generation adjusted for
   irradiance and temperature). If cumulative soiling loss exceeds
   3% (three percent) at any point before the next scheduled
   cleaning, Contractor shall perform an out-of-cycle cleaning
   within [X] days, at no additional cost to the Company.

3. Reporting:
   Each cleaning event (scheduled or out-of-cycle) logged in the
   monthly O&M report with date, modules/blocks cleaned, and
   pre/post-cleaning PR or generation data where available.
```

### Why tie it to DGR rather than just a calendar

A calendar-only clause gives the Contractor no incentive to clean
more often even if the PR guarantee (Section 1 above) is about to be
breached — they'd rather absorb a cleaning cost overage than a PLD,
but only if the agreement actually requires it. The soiling-loss
trigger closes that gap by making excess soiling a Contractor
performance failure with a defined cure, not just a PR number that
shows up at year-end reconciliation.

---

## 5. Liability Cap Carve-Outs

### The gap

A single liability cap ("Contractor's aggregate liability under this
Agreement shall not exceed [X] of the annual O&M fee") that applies
to *everything*, including PLDs, can effectively neutralise the PR
guarantee. If the PLD for a bad year would exceed the cap, the
Contractor's worst-case exposure is capped regardless of how poorly
the plant performed — undermining the incentive the PLD was meant to
create.

### The fix

```
LIABILITY CAP — CARVE-OUT STRUCTURE

General liability cap: [X]% of the [Annual / Contract] O&M Fee,
as currently drafted — retain this for general claims (e.g.,
ordinary breach of contract, property damage not covered by
insurance).

CARVE-OUTS (amounts NOT counted against, or capped separately from,
the general liability cap):
  (a) Performance Liquidated Damages (PLD) under the PR Guarantee
      (Section 1) — these are a pre-agreed compensation mechanism
      for an ascertainable loss (lost PPA revenue), not a damages
      claim, and should not be diluted by an unrelated cap.
  (b) Breach of confidentiality / IP obligations.
  (c) Indemnities for third-party claims arising from Contractor's
      gross negligence or wilful misconduct (standard carve-out,
      check it's present).
  (d) Losses arising from inadequate site security under Section 3
      above (theft/vandalism due to Contractor's failure to meet
      its security obligations).
```

### Drafting pattern

This is usually a new sub-clause appended to the existing liability
section (e.g., "Section 15.12(c)" pattern — check the existing
numbering and insert at the appropriate letter). Keep the existing
cap language intact and ADD the carve-out as a new paragraph rather
than rewriting the whole liability section — minimises the redline
footprint and is easier for the Contractor's counsel to review quickly.

---

## 6. Fee and Escalation — Drafting Patterns

This section deliberately does **not** prescribe specific Rupee
amounts or escalation percentages — those are deal-specific and
should be confirmed with Ram for each agreement. What follows is how
to draft the *mechanics* cleanly once the commercial terms are agreed.

```
O&M FEE CLAUSE — STRUCTURAL CHECKLIST

□ Fee basis stated unambiguously — per kWp of installed capacity per
  year is the most common and auditable basis for ground-mount
  portfolios (vs. per kWh, which requires metering reconciliation
  disputes).

□ GST treatment stated explicitly — "inclusive of applicable GST" or
  "exclusive of GST, which shall be charged additionally" — both are
  used in practice, but the clause must say which. Silence causes
  invoicing disputes from year one.

□ Escalation mechanism:
  - State the escalation percentage AND the frequency ("on each
    anniversary of the Effective Date" / "with effect from each
    Contract Year").
  - State the BASE the escalation applies to — is Year 3's fee
    Year-1-fee × (1+e)^2 (compounding on the original base), or
    Year-2-fee × (1+e) (compounding on the prior year)? These give
    different numbers from Year 3 onward. Most agreements intend
    compounding on the prior year's fee — but say so explicitly.

□ Invoicing and payment terms — frequency (monthly/quarterly),
  due date from invoice date, and any retention/holdback tied to
  SLA or PR performance (if the Company wants a portion of the fee
  contingent on hitting the PR guarantee, that mechanism needs its
  own clause cross-referenced from both the fee clause and the PR
  guarantee clause).

□ Cross-check: does the fee clause's defined term for "Project" or
  "Plant Capacity" match the capacity figures in Schedule A (project
  list) and Schedule F (site details)? Portfolio agreements that add
  or remove projects via amendment often leave the fee clause
  referring to a capacity figure that no longer matches the schedule.
```

---

## 7. Drafting Fixes and Internal Consistency Checklist

Run this before finalising any O&M redline, in addition to the main
skill's general "Internal Consistency Check":

```
□ Numeral/word mismatches — every place a number appears as both a
  numeral and spelled-out word (e.g., "100% (one hundred percent)",
  "7 (seven) days"), confirm both halves agree. Templates copied
  from other agreements are the most common source of mismatches.

□ Defined terms used consistently — "Project," "Plant," "Site,"
  "Facility" are often used interchangeably in drafts but may have
  different defined meanings (single project vs. whole portfolio).
  Check every clause that uses one of these terms against the
  Definitions section.

□ Schedule cross-references — does every Schedule referenced in the
  main body actually exist and contain the referenced content?
  (Schedule A: project list: Schedule B: scope of services;
  Schedule C: PR test methodology; Schedule D: warranties;
  Schedule E: spares/consumables; Schedule F: site details;
  Schedule G: fee schedule — confirm the lettering matches what's
  cited in the body.)

□ Placeholder fields — O&M Period/Term length, Schedule A project
  list, Schedule F site details, Schedule G fee schedule are commonly
  left as placeholders ("[●]" or "TBD") in early drafts. Per standing
  instruction, leave these as-is unless the user has supplied the
  actual figures — do not invent values. Flag them in the cover note
  to the user as open items.

□ Effective Date / Term interplay — if the O&M Term is defined as
  "[X] years from the Effective Date" but COD (commercial operation
  date) for different portfolio projects falls on different dates
  (common in multi-project portfolios), check whether the Term is
  per-project (from each project's COD) or portfolio-wide (from a
  single Effective Date). This affects when the agreement actually
  expires for each site.
```

---

## 8. docx Track-Changes Redlining Workflow

This is the technical workflow for producing a tracked-changes
(`.docx`) redline of an O&M agreement, for the Company to take into
negotiation. Use the `docx` skill's "Editing Existing Documents"
process as the base; the notes below are what's specific to
multi-clause legal redlines.

```
WORKFLOW

1. Unpack the source .docx (docx skill provides the unpack script).

2. For each redline, edit word/document.xml directly:

   INSERTIONS — wrap the new <w:r> run in <w:ins>:
     <w:ins w:id="{N}" w:author="Claude" w:date="{ISO-8601}">
       <w:r><w:rPr>...</w:rPr><w:t>inserted text</w:t></w:r>
     </w:ins>

   DELETIONS — wrap the old <w:r> in <w:del>, and change <w:t> to
   <w:delText>:
     <w:del w:id="{N}" w:author="Claude" w:date="{ISO-8601}">
       <w:r><w:rPr>...</w:rPr><w:delText>deleted text</w:delText></w:r>
     </w:del>

   NEW INSERTED PARAGRAPHS — the paragraph mark itself needs marking
   as inserted, or Word will show a stray paragraph break as
   unmarked:
     <w:pPr>
       <w:rPr><w:ins w:id="{N}" w:author="Claude" w:date="{ISO-8601}"/></w:rPr>
     </w:pPr>

3. Use a single incrementing w:id sequence across the whole document
   (e.g., reserve blocks like 90001–90004, 90011–90022 per redline
   category) — this keeps each tracked change individually
   addressable if the user asks to revert one specific edit later.

4. Validate before packing:
     xmllint --noout word/document.xml
   This catches malformed XML (unclosed tags, attribute errors)
   before the much slower pack-and-open cycle.

5. Pack with the docx skill's pack.py, which validates paragraph
   counts match between source and output. "All validations PASSED!"
   confirms structural integrity — but still open the result with
   python-docx (or in Word) to confirm it actually opens.
```

### Known pitfall: stale bash-mount view of large edited files

If `pack.py` reports an XML error at a line number that looks wrong
(e.g., "Line 18673: AttValue expected" in a file you just edited
successfully), **do not assume the edit was malformed**. On this
platform, the bash sandbox's view of `outputs/` (a virtiofs/FUSE
mount) can lag behind the Read/Edit/Write tools' view of the same
file — especially for large files edited incrementally across many
Edit calls. The bash copy can be silently truncated mid-attribute.

**Diagnosis:**
```bash
wc -l word/document.xml          # compare to expected line count
stat word/document.xml           # check byte size
mount | grep outputs             # confirms fuse/virtiofs mount
```
If the Read tool shows the file as longer/complete but bash shows it
truncated, this is the sync issue, not a content bug.

**Fix:**
1. Use the Read tool to read the missing tail of the file (the
   correct, complete view).
2. Write that tail to a new file via the Write tool (Write-tool
   writes sync correctly and immediately to the bash mount — confirmed
   via test).
3. In bash: `head -n {last_good_line} document.xml > document_fixed.xml
   && cat tail_file.xml >> document_fixed.xml`
4. Validate with `xmllint --noout`, then replace `document.xml` and
   re-run `pack.py`.

This avoids re-doing any of the actual redline edits — the content is
fine; only the bash-side file handle was stale.

---

## Summary — O&M Redline Categories (Company-Side)

When asked to "scout best practices and redline an O&M agreement,"
these are the categories to work through, roughly in order of
material impact:

1. **PR Guarantee / PLD** — compensation percentage, exclusions, tie
   to PPA tariff
2. **Corrective Maintenance SLA** — Major/Minor tiers, response vs.
   rectification windows, spares carve-out
3. **Site Security** — watch & ward, CCTV, fencing inspections
4. **Cleaning Methodology** — DGR-driven frequency with soiling cap
5. **Liability Cap Carve-Outs** — PLDs and security failures excluded
   from the general cap
6. **Fee/Escalation Mechanics** — basis, GST treatment, escalation
   base and compounding (commercial figures from the user)
7. **Drafting Fixes** — numeral/word consistency, defined-term usage,
   schedule cross-references, placeholder flagging

Always produce a categorised summary of redlines for the user
alongside the .docx — they need to walk into the negotiation knowing
which changes are "fix the drafting" (low friction) vs. "renegotiate
the commercial deal" (high friction), so they can sequence the
discussion accordingly.
