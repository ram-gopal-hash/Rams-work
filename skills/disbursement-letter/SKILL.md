---
name: "disbursement-letter"
description: "Draft bank disbursement application letters against the EPC contractor EPC invoices for Project Alpha (SPV Alpha) or Project Beta (SPV Beta) to Lender A, with invoice computation and balance-tracking tables."
---

# Disbursement Application Letter (Lender A)

Use this whenever Ram asks for a disbursement application / disbursement request letter against an the EPC contractor EPC invoice for the Project Alpha or Project Beta solar project. Output is a submission-ready .docx the bank will act on directly — treat every figure as load-bearing.

## Reference data (confirm against source docs if anything looks off — these can change)

**Borrower / SPV entities:** keep one line per SPV, each giving the borrower's
legal name, CIN, registered office, the bank's sanction letter reference and the
site. Fill these from the sanction letter itself, never from memory.

- Project Alpha → Borrower: SPV ALPHA PRIVATE LIMITED, CIN `<CIN>`. Registered Office: `<address>`. Sanction Letter Ref: `<ref>`. Site: `<village, tehsil, district, state>`.
- Project Beta → Borrower: SPV BETA PRIVATE LIMITED, CIN `<CIN>`. Registered Office: `<address>`. Sanction Letter Ref: `<ref>`. Site: `<village, tehsil, district, state>`.

**Bank addressee:** The Branch Manager, `<lender, branch>`.

**EPC contractor / disbursement beneficiary:** `<contractor legal name>`, `<bank>`,
A/c `<account number>`, IFSC `<ifsc>`, Branch `<branch>`. Where the beneficiary
account has changed, record the superseded one too and check which applies to the
invoice in hand — paying into a closed account is the one error in this document
that cannot be corrected by a later letter.

**Signatory:** `<authorised signatory>`, Director — signs for whichever SPV is the borrower.

## Before drafting — gather and verify

1. The tax invoice (number, date, milestone description, amount) — read the actual PDF/doc, never take a verbally-quoted figure as the invoice amount.
2. Whether this is (a) a fresh invoice sought in full, or (b) a further draw against a previously-deferred balance. If (b), locate the prior disbursement letter for that invoice and pull its exact "disbursed" and "deferred" figures — do not re-derive them from scratch or round them differently than the original letter did.
3. If Ram gives a round verbal figure (e.g. "37.5L") that is meant to approximate a computed share (e.g. "50% of the balance"), compute the precise figure from source documents and flag any gap between his round number and the computed one — do not silently use his round number if he has asked for the computed one, and do not silently substitute the computed one if he hasn't said to. Ask if ambiguous.
4. Never reference the private inter-party Action Plan / Addendum documents (clawback, forfeiture, milestone penalty clauses) inside a bank-facing letter — the bank sees invoice + milestone completion language only.

## Computation pattern

**Full disbursement (single invoice, nothing previously claimed):**
```
Total Invoiced = invoice amount
Disbursal Sought Now = Total Invoiced (same figure; no netting rows)
```
Note line: "No part-payment has been made by the Promoter against this invoice as of the date of this application; the full invoice amount is accordingly sought from the Bank."

**Partial / staged disbursement (first 50% draw against a new invoice):**
```
Total Invoiced = invoice amount
less: 50% deferred until project handover / milestone completion = (half, rounded DOWN)
Disbursal Sought Now = other half, rounded UP
```
The odd rupee from an exact-half split goes to the amount SOUGHT, not the deferred remainder — this is the house convention (see INV/26-27/0047: ₹1,41,38,531 → sought ₹70,69,266 / deferred ₹70,69,265).

**Further draw against an already-deferred balance (second+ tranche on the same invoice):**
```
Total Invoiced = invoice amount
less: already disbursed (prior letter's "sought" figure) = (exact figure from that letter)
Balance after first tranche = remainder (must equal that letter's "deferred" figure exactly)
less: 50% of THIS balance, deferred further = (half, rounded DOWN)
Disbursal Sought Now = other half, rounded UP
```
Always show the full chain (total → prior draw → balance → this draw → new remainder) as rows in the invoice table, not just the final number, so the bank can trace it back to the original invoice.

**Verification (always run, per numbers-integrity discipline):** check by two independent routes — (1) subtraction chain nets to zero/matches the documented balance, (2) sought + newly-deferred sums back to the balance being split. State the rounding assumption explicitly in the reply if an odd-rupee split occurred.

## Letter structure (fixed order)

1. Letterhead — SPV name (bold, centered), registered office (2 lines, centered), CIN (centered).
2. Date, "To," / "The Branch Manager," / "Lender A," / "Mumbai Branch."
3. Title: "Disbursement Application Letter" (bold) then "Basis of Disbursement: Invoice and Payment Computation" (bold).
4. "Amount in words: ..." line (label bold, value normal) — the amount sought, spelled out, Indian numbering (Lakh/Crore).
5. Borrower table (2 cols): Name of the Borrower / Sanction Loan Amount ("As per sanction letter") / Sanction Letter Number / Disbursement Amount Applied / Purpose.
6. "Disbursement application details as below:" then the invoice/computation table (4 cols: Invoice/Ref No. | Date | Description | Amount), with a merged section header row "(A) Tax Invoice from the EPC contractor Pvt Ltd (EPC Contract)", the invoice line, then the Total/netting/Sought rows per the computation pattern above.
7. Note lines: dual-financing disclaimer always; part-payment or deferred-balance note as applicable.
8. Disbursement-favouring table (7 cols): Disbursement favouring | Amount | Bank Name | Account No. | IFSC Code | Payment Mode (RTGS) | If DD payable at (NA), plus a Total row.
9. Signature block: "Regards," / "For the Borrower" / "Signed and Delivered by the above-mentioned Borrower / Authorized Signatory" / Name / "Signature:" / "Director" / "On behalf of the within named Borrower".
10. Enclosures list — the tax invoice (number, date, amount) and, for a further draw, the prior disbursement letter being carried forward.

## House style (python-docx)

Arial throughout; A4 page (210mm x 297mm); margins 0.75in left/right, 0.7in top/bottom; body text 10pt, section/title headers 12pt bold, all table cells manually bordered black (OxmlElement, not a built-in table style). Reuse this helper block:

```python
from docx import Document
from docx.shared import Pt, Mm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Arial"

def set_cell_border_black(cell):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    borders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4')
        el.set(qn('w:space'), '0'); el.set(qn('w:color'), '000000')
        borders.append(el)
    tcPr.append(borders)

def style_table(t):
    for row in t.rows:
        for cell in row.cells:
            set_cell_border_black(cell)
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.name = FONT; r.font.size = Pt(10)

def add_para(doc, text="", bold=False, size=10, align=None, space_after=6):
    p = doc.add_paragraph()
    if align is not None: p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    if text:
        r = p.add_run(text); r.font.name = FONT; r.font.size = Pt(size); r.bold = bold
    return p

def add_mixed_para(doc, segments, space_after=6):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(space_after)
    for text, bold in segments:
        r = p.add_run(text); r.font.name = FONT; r.font.size = Pt(10); r.bold = bold
    return p

# page setup
section = doc.sections[0]
section.page_width = Mm(210); section.page_height = Mm(297)
section.left_margin = Inches(0.75); section.right_margin = Inches(0.75)
section.top_margin = Inches(0.7); section.bottom_margin = Inches(0.7)
```

## Output and delivery

- File name pattern: `Disbursement_Application_Letter_<SPVname>_<InvoiceRef or descriptor>_v<X.Y>.docx` (e.g. `..._INV0047_Balance50pct_v1.0.docx`) — increment the version, never overwrite an existing letter.
- Save to `/mnt/user-data/outputs/`, then SendUserFile, then commit to the matching project subfolder on the user's device (Project Alpha letters → `western Rajasthan\Loan Sanction Docs\Disbursement the EPC contractor\`; Project Beta letters → `western Rajasthan\Payments\Project Beta\`) via the device bridge — check `get_device_info` for the live connected-folder roots since they can change.
- In the reply: state the amount sought (not just "see attached"), show the verification chain inline, flag any rounding assumption, and confirm the file's destination folder in plain language.