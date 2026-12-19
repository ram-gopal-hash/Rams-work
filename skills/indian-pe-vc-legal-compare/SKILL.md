---
name: indian-pe-vc-legal-compare
description: "Use when the user wants to compare two or more versions of any Indian legal document — SHA, MoU, EPC contract, PDA, OMA, NDA, SSA, or any agreement. Triggers on: 'compare these two SHAs', 'compare the two PDAs', 'what changed between the old and new contract', 'show me the differences', 'the new SHA is different from the old one', 'payment terms are different across these documents', 'what did the EPC contractor change', 'flag the differences between MoU and SHA', or any request to diff/redline/version-compare legal documents. Also use when the user provides multiple documents for the same transaction and asks what is inconsistent, or when comparing a prior-deal template to a new-deal document. Outputs a professional colour-coded landscape-format comparison DOCX ready to take into a negotiation."
---

# Indian PE & VC Legal — Document Comparison Skill
### Version 1.1 — Updated with PDA/EPC comparison patterns (Apr 2026)

## Overview

This skill produces negotiation-ready comparison documents for Indian legal transactions. It covers any scenario where two or more versions of a document must be compared — a signed vs. proposed agreement, an MoU vs. a definitive agreement, or a prior deal's terms vs. the current deal's terms.

**Companion skills — load these together when relevant:**
- `Indian PE VC Legal Core` — for drafting/reviewing the substantive terms you're comparing
- `Indian PE VC Legal NDA` — if the documents being compared include NDAs
- `Indian PE VC Legal ODI` — if the transaction has a cross-border leg

---

## When to Create What

### Primary Comparison (always produce this)
A clause-by-clause comparison table across all major sections of the two documents. Colour-coded by risk/difference level.

### Payment Terms Addendum (produce this when)
- Payment obligations differ materially between documents
- Three or more documents must be reconciled (e.g., MoU + old SHA + new SHA)
- The MoU and the definitive agreement record the same transaction at different amounts
- There are milestone-based payments or tranche structures to map

### Negotiation Summary (produce this when asked, or always append)
A brief narrative (1-2 pages) summarising: (a) what changed, (b) what G2G lost or gained, (c) the critical items to push back on, and (d) items that are acceptable as-is.

---

## Step 1: Extract Text from Source Documents

### DOCX Files
```python
from docx import Document

def extract_docx(path):
    doc = Document(path)
    full_text = []
    for para in doc.paragraphs:
        if para.text.strip():
            full_text.append(para.text.strip())
    # Also extract from tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    full_text.append(cell.text.strip())
    return '\n'.join(full_text)
```

Run: `pip install python-docx --break-system-packages`

### PDF Files
Read page by page using the Read tool — do not try to read all pages at once for documents longer than 15 pages. Read in batches of 10-15 pages.

```
# Read pages 1-15 first
Read(file_path, pages="1-15")
# Then 16-30, etc.
```

Key challenge: PDFs often have headers/footers and numbering that break clause flow. Extract clause numbers and headings first, then fill in content.

### If the User Provides Images of Pages
Accept them and read each page image directly. This is faster than PDF page extraction for short documents.

---

## Step 2: Build the Comparison Framework

### Map Clauses Across Documents

Before writing any comparison, create a mental map:

| Section | Doc A Clause | Doc B Clause | Same? |
|---------|-------------|-------------|-------|
| Parties | Cl. 1 | Cl. 1 | Check names, CIN, roles |
| Share capital | Cl. 3 | Cl. 2 | Check amounts and percentages |
| Consideration | Cl. 4 | Cl. 3 | Check Rs. amounts |
| Board composition | Cl. 5 | Cl. 4 | Check seats and quorum |
| Reserved matters | Cl. 7 | Cl. 6 | Check who has veto |
| Transfer restrictions | Cl. 8 | Cl. 7 | Check lock-in, ROFR |
| Pledge | Cl. 9 | Cl. 8 | Check pledgor and %, duration |
| Dispute resolution | Cl. 15 | Cl. 14 | Check jurisdiction and seat |

**If comparing an MoU to a definitive agreement:** Map the MoU's commercial terms (payment, price, milestone) against the corresponding clauses in the SHA/EPC/OMA. Identify what the MoU committed to that the definitive agreement doesn't reflect.

---

## Step 3: Generate the Comparison DOCX

Use Node.js with the `docx` npm library. Install locally (not globally) to avoid permission issues:

```bash
npm install docx
```

### Document Setup (use these exact settings for G2G documents)

**Page orientation:** Use **landscape** when the comparison involves milestone tables with 6+ columns (e.g., milestone #, description, old %, old amount, new %, new amount, delta, flag). Portrait works for 3-column comparisons. Switch to landscape for PDA/EPC comparisons.

```javascript
const { Document, Packer, Paragraph, Table, TableRow, TableCell, TextRun,
        WidthType, AlignmentType, HeadingLevel, BorderStyle } = require('docx');
const fs = require('fs');

// Portrait — for 3-column clause comparisons (SHA, NDA, OMA)
const docPortrait = new Document({
  sections: [{
    properties: {
      page: {
        size: { width: 12240, height: 15840 },  // US Letter portrait DXA
        margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 }
      }
    },
    children: [ /* content */ ]
  }]
});

// Landscape — for PDA/EPC comparisons with milestone tables
// IMPORTANT: pass portrait dimensions; docx-js swaps internally
const docLandscape = new Document({
  sections: [{
    properties: {
      page: {
        size: {
          width: 12240,   // short edge (docx-js swaps to height)
          height: 15840,  // long edge (docx-js swaps to width)
          orientation: 'landscape'
        },
        margin: { top: 1080, right: 900, bottom: 1080, left: 900 }
      }
    },
    children: [ /* content */ ]
  }]
});
// In landscape, usable content width = 15840 - 900 - 900 = 14040 DXA
```

### Colour Coding Standard

| Colour | Hex | Meaning | Use for |
|--------|-----|---------|---------|
| RED | `FF0000` | HIGH RISK | G2G loses a right; critical discrepancy; unfavourable change |
| AMBER | `FFA500` | DIFFERENCE | Changed but not immediately harmful; needs review |
| GREEN | `00B050` | SAME / ACCEPTABLE | Identical or immaterially different |
| BLUE | `0070C0` | MISSING IN NEW | Clause present in old doc, absent in new |

Apply colour to the entire table row background using `shading`:

```javascript
function coloredCell(text, bgHex, widthDXA) {
  return new TableCell({
    width: { size: widthDXA, type: WidthType.DXA },
    shading: { fill: bgHex, type: 'clear' },
    children: [new Paragraph({
      children: [new TextRun({ text, size: 18, font: 'Calibri' })]
    })]
  });
}
```

### Primary Comparison Table Structure

3-column table for two-document comparisons:

```javascript
// Column widths in DXA (total = 9360 for 1-inch margins on US Letter)
const COL_WIDTHS = [2160, 3600, 3600]; // Parameter | Doc A | Doc B

function comparisonRow(param, docA, docB, bgHex) {
  return new TableRow({
    children: [
      coloredCell(param, bgHex, COL_WIDTHS[0]),
      coloredCell(docA, bgHex, COL_WIDTHS[1]),
      coloredCell(docB, bgHex, COL_WIDTHS[2]),
    ]
  });
}
```

For three-document comparisons (e.g., MoU + Old SHA + New SHA), add a fourth column:

```javascript
const COL_WIDTHS_4 = [1800, 2320, 2640, 2600]; // total = 9360
```

### Header Row Style

```javascript
function headerRow(labels, widths) {
  return new TableRow({
    tableHeader: true,
    children: labels.map((label, i) => new TableCell({
      width: { size: widths[i], type: WidthType.DXA },
      shading: { fill: '1F4E79', type: 'clear' },
      children: [new Paragraph({
        alignment: AlignmentType.CENTER,
        children: [new TextRun({
          text: label, color: 'FFFFFF', bold: true, size: 20, font: 'Calibri'
        })]
      })]
    }))
  });
}
```

---

## Step 4: Sections to Always Include

### Section 1: Transaction Overview
One table with deal-level facts — parties, project name, KUSUM scheme reference, tariff, plant capacity, CIN numbers.

### Section 2: Share Capital and Consideration
Compare: total shares, G2G's acquisition %, price paid (both in Rs. and per share), existing shareholders, transfer mechanics.

**CRITICAL CHECK for KUSUM projects:** Verify 51% promoter shareholding is maintained after G2G's acquisition. KUSUM mandates the original bidder/promoter hold ≥51% throughout the lock-in period.

### Section 3: Board and Governance
Compare: number of seats per party, quorum requirements, chairman/casting vote, meeting frequency, committee structure.

### Section 4: Reserved Matters / Veto Rights
This is the highest-sensitivity section. Map each reserved matter category and note:
- Who holds the veto (G2G vs. promoter)
- Whether it's been moved from one party to the other
- Whether it's been added, removed, or weakened

**Common weakening patterns to flag:**
- "Investor consent required" → "Board approval required" (removes G2G veto)
- "Written consent of Investor" → "Majority shareholders" (promoter can outvote G2G at 51%)
- Consent threshold raised (e.g., Simple majority → Special resolution)

### Section 5: Transfer Restrictions and Pledge
Compare: lock-in period, ROFR/ROFO mechanics, drag-along, tag-along, pledge percentage and duration, pledge enforcement rights.

### Section 6: Exit Provisions
Compare: put option trigger events and pricing, call option terms, IPO provisions, deemed liquidation events.

### Section 7: Representations, Warranties, and Indemnities
Note scope differences — particularly any caps, baskets, or survival periods that changed.

### Section 8: Dispute Resolution
Note: jurisdiction, governing law, arbitration seat, number of arbitrators. Flag if jurisdiction changed between MoU and definitive agreement (e.g., Mumbai → Delhi).

### Section 9: Risk Summary Table
Always end with a standalone risk summary:

| Risk Item | Level | Detail | Recommended Action |
|-----------|-------|--------|-------------------|
| ... | HIGH | ... | ... |

Use colours: RED = HIGH, AMBER = MEDIUM, no fill = LOW.

---

## Step 5: Payment Terms Addendum

Produce this as a **separate DOCX** when:
- The MoU has commercial payment obligations not reflected in the SHA
- Three or more documents must be reconciled for payment terms
- The same transaction is priced differently across documents

### Structure

```
Title: Payment Terms Comparison — [Project Name]
Subtitle: Addendum to SHA Comparison — [Date]

Section 1: Payment Obligations Table (4-column)
  Parameter | MoU (signed [date]) | Old SHA | New SHA

Section 2: Total Outlay Summary
  G2G total commitment under each document

Section 3: Critical Discrepancies
  Specific items where documents are inconsistent
```

### Cross-Document Consistency Checklist

Always verify:
- [ ] SPV equity consideration — same amount in MoU and SHA?
- [ ] EPC price per MW — stated in both? Which document governs?
- [ ] Land lease — rates, escalation, advance payment period
- [ ] O&M — rate, escalation %, duration (should be 25 years for KUSUM)
- [ ] Finance charges — fixed fee or percentage?
- [ ] Other charges cap — defined and capped or open-ended?
- [ ] Governing law — consistent across MoU and all definitive documents?

**The most common critical finding:** MoU states a commercial consideration (e.g., Rs. 35 lakhs for SPV transfer) that the SHA records as a nominal amount (Rs. 49,000). Both documents are signed but they contradict each other. Flag this as CRITICAL — it creates ambiguity about the binding price.

---

## Step 6: Negotiation Summary

Append or produce separately as the third output. Structure:

```
1. WHAT CHANGED (compared to prior deal or prior version)
   - List changes that are material to G2G
   
2. WHAT G2G LOST
   - Rights or protections removed or weakened
   
3. WHAT G2G GAINED (if anything)
   - Any improvements vs. the prior version
   
4. CRITICAL ITEMS — PUSH BACK ON THESE
   - Items that must be fixed before signing
   - Proposed language for each
   
5. ACCEPTABLE AS-IS
   - Items that differ but are not material
```

---

## Delivery Format

Always produce:
1. `[ProjectName]_SHA_Comparison_[Date].docx` — primary clause-by-clause comparison
2. `[ProjectName]_Payment_Addendum_[Date].docx` — if payment terms need separate treatment
3. Copy both to the user's working folder

Name files clearly with the project name and date. Do not use generic names like `comparison.docx`.

---

## Key Risk Patterns (Indian Solar / KUSUM Transactions)

### SHA / Equity Investment Patterns

| Pattern | What to Check | Why it Matters |
|---------|--------------|----------------|
| KUSUM lock-in compliance | Promoter holds ≥51% throughout; G2G holds ≤49% | KUSUM regulations mandate promoter majority; violation risks DISCOM contract cancellation |
| Veto right migration | Reserved matters held by G2G vs. promoter | G2G's only lever over a 49% stake is contractual veto rights; loss of veto = loss of control |
| Pledge enforcement | Who holds the pledge? What triggers enforcement? | Pledge on 51% promoter shares is G2G's primary security; weakened pledge = weakened position |
| MoU vs. SHA pricing gap | Same transaction priced differently | Creates legal ambiguity; one party will argue the lower figure; resolve before signing |
| Jurisdiction consistency | Same city/court in MoU and SHA | Mixed jurisdiction creates forum-shopping risk in disputes |
| O&M term alignment | MoU: 25-year O&M; EPC: separate contract | Ensure O&M obligation is binding on same entity that runs the project |
| Deep Gupta / minority shareholder | 1% holder not bound by voting covenants | A single rogue shareholder can disrupt quorum or reserved matter voting |
| Capital change consent | Who consents to new share issuance | If promoter holds this right, G2G can be diluted without consent |

### PDA / EPC Comparison Patterns (added Apr 2026)

These patterns emerged from comparing the Project Alpha PDA (Dec 2025, original) against the Project Beta PDA (Apr 2026, proposed for a new SPV by the same contractor).

| Pattern | What to Check | Why it Matters |
|---------|--------------|----------------|
| Annexure 3 vs Clause body inconsistency | Sum all Annexure 3 milestone amounts; compare to Clause 5.1.1 stated price | Copy-paste errors from prior deal leave Clause body at old price while Annexure reflects new structure; creates ambiguity on the binding price |
| Milestone front-loading creep | % paid before module dispatch vs after | Developer loses completion leverage if >70–75% is paid before commissioning; 85% in Project Beta vs 70% in Project Alpha |
| Solar module dispatch jump | Module dispatch % in new doc vs original | 30% → 45% in one deal cycle; largest single payment milestone after the jump; contractor incentive to over-prioritise module delivery over installation quality |
| Back-end milestone gutting | BOS + Civil + Commissioning combined % | Project Alpha: 35% retained post-dispatch. Project Beta: 15%. Each completion milestone halved from 10% to 5% |
| Annexure 4 absorption | Is each prior Annexure 4 charge traceable to new doc? | Contractor may absorb some items (land aggregation, finance fee) at higher amounts into EPC milestones and quietly drop others (land lease) |
| LOA holder identity | Is LOA held by contractor or third-party promoter? | If contractor holds LOA and is also SPV incorporator, conflict of interest arises in disputes; SHA protections may need strengthening |
| "Post PDI" module dispatch trigger | Does new doc add "post PDI" qualifier to module dispatch? | Post-PDI is tighter (requires Dispatch Inspection); ensure PDI process is defined and who conducts it |
| Payment withholding right | Is Developer's right to withhold for defective work explicit in Payment clause? | Sometimes stated in general provisions but omitted from specific payment clause; risk of contractor arguing clause-specific regime governs |
| Signing trigger timeline | If signing milestone splits 50% on PDA and 50% on share certificates — is there a deadline for share certificates? | Without a deadline, 50% of signing milestone can be held hostage to delayed share issuance |
| Drafting errors carried forward | Any known errors in original doc repeated in new? | Review each flagged error from original (e.g., "Developer law board" typo in dispute resolution) — check whether it was corrected or blindly copied |

---

## EPC / PDA Milestone Comparison Table — Setup

When comparing milestone schedules across two documents, use a **landscape format** with 8 columns. Do not try to fit a milestone comparison into portrait format — it becomes unreadable.

```javascript
// 8-column milestone table for landscape (14040 DXA usable width)
// Columns: #, Description, Old %, Old INR, New %, New INR, Delta, Flag
const MILESTONE_COL_WIDTHS = [320, 2600, 720, 1080, 720, 1080, 660, 780];
// Sum = 7960 DXA — leaves room for borders and margins

function milestoneHeaderRow() {
  const headers = ["#", "Milestone Description", "Old %", "Old (INR)", "New %", "New (INR)", "Delta %", "Flag"];
  return new TableRow({
    tableHeader: true,
    children: headers.map((h, i) => new TableCell({
      width: { size: MILESTONE_COL_WIDTHS[i], type: WidthType.DXA },
      shading: { fill: '1F4E79', type: 'clear' },
      margins: { top: 60, bottom: 60, left: 80, right: 80 },
      children: [new Paragraph({
        children: [new TextRun({ text: h, bold: true, size: 16, color: 'FFFFFF', font: 'Arial' })]
      })]
    }))
  });
}

// Row colour by change severity:
// RED   (FADBD8) — major change adverse to G2G (e.g., back-end gutted)
// AMBER (FDEBD0) — changed but not immediately harmful
// GREEN (D5F5E3) — same or acceptable
// BLUE  (EBF5FB) — new milestone added

function milestoneDataRow(num, desc, oldPct, oldAmt, newPct, newAmt, fillHex) {
  const delta = oldPct !== null && newPct !== null
    ? ((newPct - oldPct) >= 0 ? '+' : '') + (newPct - oldPct).toFixed(2) + '%'
    : 'NEW';
  const flag = fillHex === 'FADBD8' ? '⚠ Risk' : fillHex === 'FDEBD0' ? '↑ Changed' : fillHex === 'EBF5FB' ? '✦ New' : '✓';
  const values = [num, desc, oldPct !== null ? oldPct + '%' : '—', oldAmt || '—',
                  newPct !== null ? newPct + '%' : '—', newAmt || '—', delta, flag];
  return new TableRow({
    children: values.map((v, i) => new TableCell({
      width: { size: MILESTONE_COL_WIDTHS[i], type: WidthType.DXA },
      shading: { fill: fillHex || 'FFFFFF', type: 'clear' },
      margins: { top: 50, bottom: 50, left: 80, right: 80 },
      children: [new Paragraph({ children: [new TextRun({ text: v, size: 16, font: 'Arial' })] })]
    }))
  });
}
```

### PDA Comparison — Section Sequence (recommended)

```
Section 1: Title block + critical alerts (internal inconsistencies as alert paragraphs)
Section 2: Parties, Project & Context (3-column table)
Section 3: Contract Price & Financials (3-column table)
           — always include Annexure 3 total vs Clause body as a separate row
Section 4: Milestone Payment Schedule (8-column landscape table)
           — include front-loading analysis notes below table
Section 5: New Milestones — Assessment (if any added)
Section 6: Key Clause Comparison (LD, Termination, Dispute Resolution, Force Majeure)
Section 7: Open Issues & Negotiation Points (priority table: CRITICAL / HIGH / MEDIUM / LOW)
```

---

## Output Quality Checklist

Before delivering any comparison document:
- [ ] All amounts verified against source documents (no typographical errors)
- [ ] Colour coding consistent — RED only for genuine G2G loss of rights
- [ ] Risk summary table present with recommended actions
- [ ] File named with project name and date — not generic names like `comparison.docx`
- [ ] Payment addendum produced if commercial terms differ across docs
- [ ] No generic filler text — every cell should reference specific clause numbers or actual document language
- [ ] Governing law and jurisdiction checked for consistency
- [ ] KUSUM compliance flagged if applicable
- [ ] **PDA/EPC specific:** Annexure 3 total cross-checked against Clause 5.1.1 — result noted
- [ ] **PDA/EPC specific:** Milestone front-loading analysis included (cumulative % at key stages)
- [ ] **PDA/EPC specific:** Annexure 4 charge-by-charge reconciliation done
- [ ] Document uses landscape orientation if milestone table is present
- [ ] Alert paragraphs (red/amber) placed at top for critical findings — not buried in section tables

---

## Disclaimer

All comparison outputs are for discussion and negotiation purposes only. They do not constitute legal advice. Ram should review outputs with qualified Indian legal counsel before finalising or executing any document.
