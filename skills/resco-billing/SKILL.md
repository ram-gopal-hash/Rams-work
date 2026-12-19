---
name: resco-billing
description: Generate G2G Kaamyabi's monthly energy bill to a RESCO/PPA solar client from inverter or meter generation data. Output is a Bill of Supply for GST-exempt electricity, or a Tax Invoice if a contract is taxable, in Word and PDF, with a daily-generation annexure and reconciliation. Use whenever Ram uploads inverter monthly reports, generation exports or meter readings and wants to bill, invoice or raise a bill on a client for units generated. Also use for casual phrasing such as "bill the demo client for November", "make the invoice for this month's generation", "raise the PPA bill", "units generated, need a bill". Covers R R Hospital (a Mumbai suburb) and any new RESCO client. Not for reviewing vendor quotes (solar-quote-review), EPC disbursement letters (disbursement-letter), or pricing a deal (solar-model).
---

# RESCO energy billing

This skill turns raw generation data into a client-ready bill: page 1 is the bill, page 2 onward is Annexure A, which shows daily generation per inverter and reconciles it to the bill.

The scripts handle all arithmetic, using whole numbers internally so totals never drift. Your job is to get the inputs right, run the scripts, look at the output, and report.

The bill goes straight to a paying client, and every figure on it must trace to a source file. Bill numbers and dates must be legally correct.

## Files in this skill

- `assets/g2g_seller.json`: G2G's fixed details. These are the legal name, address, GSTIN, PAN, CIN, bank details and signatory.
- `assets/clients/<CODE>.json`: one file per client, holding the client's billing particulars. It covers address, contact, GSTIN, contract, tariff, GST mode, billing start date, payment days, metering basis, inverter ids, and a log of bills issued.
- `scripts/parse_inverter.py`: reads inverter exports (.xlsx or .csv, one file per inverter per month) and outputs `daily.json`.
  - It works out each inverter's id from the filename.
  - It filters readings to the billing window and lists any energy recorded outside the window.
  - It stops on duplicate readings or missing days, and checks its totals two ways.
- `scripts/build_bill.js`: builds the .docx from a small config file and prints a JSON summary.
  - It checks its totals against the parser.
  - Annexure A shows months side by side when the table fits; otherwise it switches to one row per date.
- `references/gst_and_contract.md`: why electricity is billed as an exempt Bill of Supply, and when a taxable service structure makes sense.
  - Read it before changing any client's GST mode, or when Ram asks about structuring a contract as a "solar power service".

## Workflow

### 1. Identify the client and load its file
Match the client to `assets/clients/<CODE>.json`. If the client is new, collect every field in that file from Ram in one message.
- Never guess a GSTIN, PAN, address or contract date. If the client has no GSTIN, write "Unregistered".
- Write the new client file in the working directory.
- Tell Ram to add it to the skill master so it's there next time.

### 2. Settle the per-bill inputs (ask once, only for what's missing)

| Input | Default and source |
|---|---|
| Billing period | The previous calendar month. The first bill starts on the client's `billing_start` (COD). The period must start the day after the previous bill's period ended; check the client file's `bills_issued`, memory, and past chats. Never re-bill a day. |
| Bill number | `G2G/<CODE>/<FY>/<NNN>`, where the FY runs April–March (for example 2026-27). Take the next number after the last one issued; ask Ram if you can't confirm it. GST requires numbers to run consecutively within the FY. |
| Bill date | Today. |
| Due date | Bill date plus the client's `payment_days`. If `payment_days_source` says "Assumed", list it in the Assumed block. |
| Metering basis | The client's `meter_basis`. If the PPA bills on a meter and only inverter data exists, bill on the inverter data only if Ram says so, and say so on the bill. |
| GST mode | The client's `gst_mode`, normally `exempt`. |

### 3. Parse and sanity-check the data
```bash
python3 <skill>/scripts/parse_inverter.py --start YYYY-MM-DD --end YYYY-MM-DD --out /home/claude/bill/daily.json /mnt/user-data/uploads/*.xlsx
```
Use `--inv-map "regex=ID"` if filenames don't carry an inverter number. Then check the following before building:
- **Inverter count.** The number of inverters must match the client file. If an inverter is missing, ask for its data. Never bill without it silently.
- **Gaps.** The parser stops on missing days. Get the data, or rerun with `--allow-gaps`; the bill then discloses the gaps automatically.
- **Yield.** Specific yield is kWh ÷ (kWp × days). For Indian rooftop plants it typically runs about 3.0–5.0 kWh/kWp/day. That band is a rule of thumb, not a contractual test.
  - Flag anything outside 2.5–5.5, or a run of zero days, to Ram. Don't correct the data yourself.
  - R R Hospital, for reference: Sep 2026 ran at 3.00 and Oct 2026 at 3.24 kWh/kWp/day.
- **Excluded energy.** Energy recorded outside the window is normal: it is either pre-COD test energy or another bill's period. Make sure none of it falls inside the window.

### 4. Build the bill
Write `/home/claude/bill/bill.json`:
```json
{
  "seller": "<skill>/assets/g2g_seller.json",
  "client": "<skill>/assets/clients/DEMO.json",
  "daily_json": "/home/claude/bill/daily.json",
  "doc": {"number": "SELLER/DEMO/2026-27/002", "date": "2026-12-02", "due_date": "2026-12-17"},
  "gst": {"mode": "exempt"},
  "first_bill": false,
  "out_docx": "/home/claude/bill/DemoClient_BillOfSupply_Nov2026_v1.0.docx"
}
```
- Set `first_bill: true` only on a client's first bill after COD. It adds a note that pre-COD test energy is not billed.
- `overrides` changes any client field for this bill only, for example a tariff escalation.
- `extra_notes` adds lines to the declaration box.

Then run:
```bash
node <skill>/scripts/build_bill.js /home/claude/bill/bill.json
```

### 5. Convert to PDF and look at it
```bash
cd /home/claude/bill && python /mnt/skills/public/docx/scripts/office/soffice.py --headless --convert-to pdf <name>.docx
pdftoppm -jpeg -r 80 <name>.pdf page
```
(Outside claude.ai, use `soffice --headless --convert-to pdf`.)

View every page and check the following:
- Page 1 fits on one page.
- No column wraps badly.
- The annexure totals equal the bill's line items.
- The amount in words matches the amount payable.

### 6. Pre-send checks
- Payable = value + tax ± round-off. Amount in words matches.
- kWh per month × rate = line amount. Recompute one month by hand.
- The billing period doesn't overlap the previous bill, and the bill number is the next in its series.
- GSTIN, the title (Bill of Supply or Tax Invoice) and the GST notes are consistent with each other.
- Bank details: the IFSC in `g2g_seller.json` (BANK0000000) came from public IFSC directories. Until Ram confirms it against a cheque leaf, remind him once to check it.

### 7. Deliver
- Copy both files to `/mnt/user-data/outputs/` and present them, PDF first.
- Name files `<file_tag>_BillOfSupply_<Mon><YYYY>_v1.0`. Use `TaxInvoice` instead of `BillOfSupply` when the bill is taxable. For a period spanning several months, use `<Mon>-<Mon><YYYY>`.
- Never overwrite an earlier version; raise the version number instead.

The chat reply follows Ram's standing format:
- **Line 1:** the amount payable, total kWh, rate and period.
- **Reconciliation table:** month × inverter kWh, plus amounts.
- **Flags:** any data issues, assumptions to confirm, and anything to check before sending.
- **Assumed block:** every default you used, such as the due date or bill number.
- **Ledger line:** remind Ram to record the bill (number, period, kWh, amount) in the client file's `bills_issued`, so the next period and number follow on.

## Rules
- Never infer a GSTIN, PAN, IFSC, contract date or tariff. Ask, or use what's on file.
- Multiply unrounded kWh by the rate per line, then round each line to the paisa. Round only the final payable, to the rupee, and show the round-off.
- Keep GST notes, HSN and title consistent with the client's `gst_mode`. Never add a GST line to an exempt bill.
- If the data contradicts the client file (a different number of inverters, a different capacity, a period earlier than COD), stop and ask before billing.
