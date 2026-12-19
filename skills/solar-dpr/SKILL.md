---
name: solar-dpr
description: Generate a bank/regulatory-ready Detailed Project Report (DPR) for PM-KUSUM Component-A grid-connected solar PV projects in India. Use when creating or updating a DPR for solar projects, or when asked to produce a feasibility report, project report, or lender documentation for solar projects under PM-KUSUM, RESCO, or DISCOM/state scheme procurement.
---

# Solar DPR Generator — PM-KUSUM Component-A

## Purpose

Generates a comprehensive, single-file `.docx` DPR covering multi-site PM-KUSUM Component-A ground-mounted solar PV portfolios. The output is bank/DISCOM/MNRE-ready and follows a 16-section structure. This skill captures the full workflow: data extraction from LOAs and project documents, Node.js-based docx generation, validation, and delivery.

---

## When to Use This Skill

Trigger on any of:
- "Generate a DPR for [solar project / KUSUM project]"
- "Create a feasibility report / project report for [solar]"
- "Update the DPR with new data"
- "Produce lender documentation for the solar portfolio"
- "Regenerate the DPR"

---

## Workflow

### Step 1 — Gather Source Documents

Before generating the DPR, collect all available project documents from the working folder:

| Document | What to Extract |
|---|---|
| **Letter of Award (LOA)** — one per DISCOM | Substation name, district, DISCOM division, LOA reference number, LOA date, DISCOM CIN and address, capacity (MW AC and MWp DC), tariff |
| **Tender / NIT Document** | SCOD timeline, performance security quantum, boundary wall spec, dedicated 11 kV line obligation, MNRE technical standards (IEC references), COD milestones, PPA terms |
| **PPA / Synopsis** | Tariff (Rs/kWh), PPA duration (years), off-taker name, bulk purchaser name, payment terms |
| **Financial Model (XLSX)** | Project IRR, Equity IRR, Min DSCR, LCOE, Debt:Equity ratio, loan tenure, interest rate, OPEX schedule, CUF, annual energy (MU), capex (Rs Cr/MWp) |
| **Solar Resource Data** | GHI (kWh/m²/yr) by site — from NASA POWER, SOLARGIS, or NRSC |
| **SPV / Company Details** | SPV name, CIN, registered address, promoter names, authorised capital |

**CRITICAL**: Always read LOA documents directly from PDFs — do not assume site data. Errors in site/district/substation data will require full regeneration.

---

### Step 2 — Site Array Construction

Build the `SITES` array in `generate_dpr.js`. Each site object must contain:

```javascript
{
  no: <integer>,                   // Site number (1–N)
  discom: '<TPNODL|TPSODL|TPWODL|TPCODL>',
  district: '<district name>',
  division: '<DISCOM division, e.g. RED, Rairangpur>',
  substation: '<33/11 kV substation name from LOA>',
  village: '<village name or "Near <substation> SS, <district>">',
  capacity_ac: 2.0,                // MW AC (from LOA)
  capacity_dc: 2.4,                // MWp DC (1.2× overloading ratio)
  ghi_annual: <number>,            // kWh/m²/yr — from solar resource data
  cuf_design: 17.0,                // % — design target
  energy_annual: <number>,         // MWh/yr = capacity_ac × cuf_design/100 × 8760
  loa_ref: '<exact LOA reference string>',
  loa_date: '<DD Month YYYY>'
}
```

**Common pitfalls:**
- Two sites can share the same substation — this is valid per LOA; reflect accurately
- GHI varies by district; use district-specific data, not a portfolio average
- LOA reference strings may contain `&` (e.g., `P&S`) — escape as `P\&S` if inside a single-quoted JS string, or use double quotes
- DC capacity in PPA synopsis may differ from financial model — flag the discrepancy, use LOA/PPA figure for the DPR

---

### Step 3 — DPR Section Structure (16 Sections)

The DPR follows this canonical structure for PM-KUSUM Component-A:

| Section | Title | Key Content |
|---|---|---|
| 1 | Executive Summary | Portfolio overview, 5-site table, scheme context, key financials |
| 2 | Project Background & Scheme Context | PM-KUSUM history, Component-A rules, BOO model, 25-yr PPA |
| 3 | Project Location & Site Details | District-wise geography, site coordinates, land availability |
| 4 | Solar Resource Assessment | GHI by site, P50/P90, seasonal variation, NASA POWER methodology |
| 5 | Technical Design | Module/inverter/BOS specs, MNRE standards, DC overloading ratio |
| 5.5A | Cables & BOS | DC cable (EN50618/TUV 2pfg 1169), AC cable, earthing, LA |
| 5.7 | SCADA & Monitoring | OPC, DNP3/Modbus TCP/IP, Fibre Optic Ethernet Ring, MNRE reporting |
| 6 | Financial Projections | 25-yr P&L, DSCR, IRR, LCOE, NPV, sensitivity analysis |
| 7 | Commercial Structure | BOO model, SPV structure, PPA flow, DISCOM–GRIDCO–MNRE |
| 8 | Grid Connectivity | 11 kV dedicated line (SPG obligation), metering, IS standards |
| 8.2 | Land | Land area, type, acquisition status, boundary wall spec |
| 9 | O&M Plan | O&M scope, AMC structure, spares, performance monitoring |
| 9.3A | MNRE Performance Monitoring | Monthly MNRE reporting, module RFID, weather station, SCADA uptime |
| 10 | Implementation Schedule | Gantt chart, T0–T5 milestones, COD target |
| 11 | Risk Analysis | Grid curtailment, tariff risk, breakeven vs contracted tariff |
| 12 | Environmental & Social | Environmental clearance status, labour, EHS |
| 13 | Regulatory Compliance | MNRE tech standards, DISCOM CINs/addresses, performance security |
| 13.3 | Performance Security | EMD and Performance Security BG table (Rs 5L/MW) |
| 14 | Contractual Framework | LOA terms, PPA key clauses, T0–T5 milestone table from SOW |
| 15 | Conclusion | Summary, investment case, next steps |
| 16 / Annexures | Annexure A | LOA reference table per site |

---

### Step 4 — MNRE Technical Standards Reference

Always include these in Section 5 / Section 13:

**Modules:**
- IEC 61215 (design qualification), IEC 61730 (safety)
- Warranty: ≥90% rated power at Year 10; ≥80% rated power at Year 25

**Inverters:**
- IEC 61683 (efficiency), IEC 60068-2 / IEC 62093 (environmental)
- IEC 61000-6-2 / IEC 61000-6-4 (EMC)
- IEC 62103 / IEC 62109-1&2 (electrical safety)
- IEEE 1547 / IEC 62116 / UL 1741 or EN/BIS (anti-islanding)
- CERC LVRT Compliance; Grid Code conformance

**DC Cables:** EN50618 / TUV 2pfg 1169

**SCADA:** OPC compliant, DNP3/Modbus TCP/IP, Fibre Optic Ethernet Ring, web-based monitoring, monthly MNRE reporting portal upload, module RFID tracking, automatic weather station

---

### Step 5 — Run the Generator Script

```bash
cd /sessions/<session>/dpr_work
node generate_dpr.js
```

Expected output: `Odisha_10MW_PMKUSUM_DPR_DEV.docx` — typically 40–60 KB, ~1,500+ paragraphs.

If the script exits with a `SyntaxError`, the most common cause is an apostrophe inside a single-quoted string. Fix by escaping: `\'` or switching to a template literal.

---

### Step 6 — Validate the Output

Run validation after each generation:

```bash
cd /sessions/<session>/dpr_work
node -e "
const fs = require('fs');
const JSZip = require('jszip');
JSZip.loadAsync(fs.readFileSync('Odisha_10MW_PMKUSUM_DPR_DEV.docx')).then(zip => {
  zip.file('word/document.xml').async('string').then(xml => {
    const checks = [
      ['TPNODL LOA ref', 'TPNODL/LOA/2025-26/KUSUM-A/1000004390/542'],
      ['TPSODL LOA ref', 'TPSODL/2025-26/1000004390/LOA/02'],
      ['TPWODL LOA ref', 'TPWODL/LOA/P&amp;S/2025-26/241'],
      ['Gorumasani', 'Gorumasani'],
      ['Pitamahal', 'Pitamahal'],
      ['Kinijirikela', 'Kinijirikela'],
      ['Agalpur', 'Agalpur'],
      ['Tariff 3.76', '3.76'],
      ['DSCR 1.35', '1.35'],
      ['Project IRR', '11.40'],
      ['MNRE standards IEC 61215', '61215'],
      ['EN50618', 'EN50618'],
      ['Performance Security', 'Performance Security'],
      ['T0+12', 'T0 + 12'],
    ];
    checks.forEach(([name, term]) => {
      console.log((xml.includes(term) ? 'PASS' : 'FAIL') + ': ' + name);
    });
  });
});
"
```

**Note on `&amp;`**: The docx XML standard requires `&` to be encoded as `&amp;` in XML. If a check for `P&S` fails but `P&amp;S` passes, this is correct behaviour — not an error.

---

### Step 7 — Copy to Workspace

```bash
cp /sessions/<session>/dpr_work/Odisha_10MW_PMKUSUM_DPR_DEV.docx \
   "/sessions/<session>/mnt/DPR Generation/Odisha_10MW_PMKUSUM_DPR_DEV.docx"
```

Then use `mcp__cowork__present_files` to deliver the file link to the user.

---

## Key Financial Parameters (Odisha PM-KUSUM, the Developer, 2025)

| Parameter | Value |
|---|---|
| Tariff | Rs. 3.76/kWh (levelized, 25-yr PPA) |
| Project IRR | 11.40% |
| Equity IRR | 14.96% |
| Min DSCR | 1.35x |
| LCOE | Rs. 4.32/kWh |
| Capex | Rs. ~4.5 Cr/MWp (estimate) |
| Debt:Equity | 70:30 |
| CUF Design Target | 17% (min 15%, max 18.7%) |
| DC Overloading | 1.2× (2.4 MWp / 2.0 MW AC per site) |
| Performance Security | Rs. 5 lakhs/MW BG, 12-month validity from LoA |
| SCOD | T0 + 12 months (T0 = LOA date) |

---

## Key Parties (Odisha Portfolio)

| Party | Role | CIN / Reference |
|---|---|---|
| Developer Cleantech Limited | Developer (LOA grantee) | Parent entity |
| SPV Energy Pvt Ltd | SPV (project company) | To be confirmed |
| TPNODL | DISCOM — Site 1 (District 1) | U00000XX0000XXX000003 |
| TPSODL | DISCOM — Site 2 (District 2) | U00000XX0000XXX000004 |
| TPWODL | DISCOM — Sites 3, 4, 5 (District 3 ×2, District 4) | U00000XX0000XXX000005 |
| GRIDCO | Bulk power purchaser | Govn. of Odisha entity |
| MNRE | Scheme authority | Central Govt. |

---

## Site-Specific Data (Confirmed from LOAs)

| Site | DISCOM | District | Division | Substation | LOA Reference | LOA Date |
|---|---|---|---|---|---|---|
| 1 | TPNODL | District 1 | RED, Rairangpur | Gorumasani | TPNODL/LOA/2025-26/KUSUM-A/1000004390/542 | 30 Dec 2025 |
| 2 | TPSODL | District 2 | RED, District 2 | Pitamahal | TPSODL/2025-26/1000004390/LOA/02 | 31 Dec 2025 |
| 3 | TPWODL | District 3 | SED, District 3 | Kinijirikela | TPWODL/LOA/P&S/2025-26/241 | 31 Dec 2025 |
| 4 | TPWODL | District 3 | SED, District 3 | Kinijirikela | TPWODL/LOA/P&S/2025-26/241 | 31 Dec 2025 |
| 5 | TPWODL | District 4 | BED, District 4 | Agalpur | TPWODL/LOA/P&S/2025-26/241 | 31 Dec 2025 |

---

## Script Location

`/sessions/<session>/dpr_work/generate_dpr.js`

This is the master generation script. Do not delete or overwrite it — create versioned copies (e.g., `generate_dpr_v2.js`) if making structural changes.

---

## Common Errors and Fixes

| Error | Cause | Fix |
|---|---|---|
| `SyntaxError: missing ) after argument list` | Apostrophe inside single-quoted JS string | Escape with `\'` or use template literal |
| TPWODL LOA ref validation FAIL | Validator checking literal `&` but XML stores `&amp;` | Correct — check for `&amp;` in validation |
| Wrong district / substation data | LOA documents not read before populating SITES | Always read all LOA PDFs directly before building SITES array |
| Two sites with identical substation | Valid — LOA can assign two sites to same 33/11 kV substation | Reflect accurately; use slightly different coordinates |

---

## Output Specifications

- Format: `.docx` (docx npm library, Node.js)
- Page: A4 (11906 × 16838 DXA), margins 1440 DXA all sides
- Size: ~40–60 KB, ~1,500+ paragraphs for a 5-site portfolio
- Naming convention: `<State>_<TotalMW>MW_PMKUSUM_DPR_<Developer>.docx`
  - e.g., `Odisha_10MW_PMKUSUM_DPR_DEV.docx`
