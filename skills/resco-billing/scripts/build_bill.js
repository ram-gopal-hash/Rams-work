#!/usr/bin/env node
/*
 Build a RESCO energy bill (.docx): Bill of Supply (GST-exempt electricity) or Tax Invoice.

 Usage: node build_bill.js bill_config.json

 bill_config.json:
 {
   "seller": "<path to seller json>",                 // assets/g2g_seller.json
   "client": "<path to client json>",                 // assets/clients/<CODE>.json
   "daily_json": "<output of parse_inverter.py>",
   "doc": { "number": "G2G/RRH/2026-27/002", "date": "2026-12-03", "due_date": "2026-12-18",
            "copy_label": "ORIGINAL FOR RECIPIENT" },
   "overrides": { ...any client field to override for this bill, e.g. "rate": 6.90 },
   "gst": { "mode": "exempt" }  |  { "mode": "cgst_sgst", "rate": 18, "sac": "..." }  |  { "mode": "igst", "rate": 18, "sac": "..." },
   "extra_notes": ["optional extra declaration lines"],
   "first_bill": true,       // ONLY on the first bill after COD: discloses pre-COD test energy as unbilled
   "out_docx": "/home/claude/out/RRHospital_BillOfSupply_Nov2026_v1.0.docx"
 }
 Requires: npm "docx" (preinstalled in claude.ai). Prints a reconciliation summary as JSON.
*/
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType,
  AlignmentType, BorderStyle, ShadingType, VerticalAlign, Footer, PageNumber, PageBreak,
} = require("docx");

const cfg = JSON.parse(fs.readFileSync(process.argv[2]));
const rel = (p) => (path.isAbsolute(p) ? p : path.join(path.dirname(path.resolve(process.argv[2])), p));
const S = typeof cfg.seller === "string" ? JSON.parse(fs.readFileSync(rel(cfg.seller))) : cfg.seller;
const C0 = typeof cfg.client === "string" ? JSON.parse(fs.readFileSync(rel(cfg.client))) : cfg.client;
const B = Object.assign({}, C0, cfg.overrides || {});
const D = JSON.parse(fs.readFileSync(rel(cfg.daily_json)));
const gst = cfg.gst || { mode: B.gst_mode || "exempt" };
const EXEMPT = gst.mode === "exempt";
const doc = cfg.doc;

// ---------- formatting ----------
const MON = ["January","February","March","April","May","June","July","August","September","October","November","December"];
const MS = MON.map((m) => m.slice(0, 3));
const pd = (s) => { const [y, m, d] = s.split("-").map(Number); return { y, m, d }; };
const longDate = (s) => { const x = pd(s); return `${String(x.d).padStart(2, "0")} ${MON[x.m - 1]} ${x.y}`; };
const shortDate = (s) => { const x = pd(s); return `${String(x.d).padStart(2, "0")} ${MS[x.m - 1]} ${x.y}`; };
function inr(n, dec = 2) {
  const neg = n < 0; n = Math.abs(n);
  let [i, f] = n.toFixed(dec).split(".");
  let last3 = i.slice(-3), rest = i.slice(0, -3);
  if (rest) last3 = "," + last3;
  rest = rest.replace(/\B(?=(\d{2})+(?!\d))/g, ",");
  const s = rest + last3 + (dec ? "." + f : "");
  return neg ? "(" + s + ")" : s;
}
function words(num) {
  const a = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve",
    "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"];
  const b = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"];
  const two = (n) => (n < 20 ? a[n] : b[Math.floor(n / 10)] + (n % 10 ? "-" + a[n % 10] : ""));
  const three = (n) => (n >= 100 ? a[Math.floor(n / 100)] + " Hundred" + (n % 100 ? " " : "") : "") + (n % 100 ? two(n % 100) : "");
  if (num === 0) return "Zero";
  const out = [];
  const cr = Math.floor(num / 1e7); num %= 1e7;
  const lk = Math.floor(num / 1e5); num %= 1e5;
  const th = Math.floor(num / 1e3); num %= 1e3;
  if (cr) out.push((cr >= 100 ? words(cr) : two(cr)) + " Crore");
  if (lk) out.push(two(lk) + " Lakh");
  if (th) out.push(two(th) + " Thousand");
  if (num) out.push(three(num));
  return out.join(" ");
}
// exact integer arithmetic: energy in centi-kWh, money in paise
const cK = (s) => Math.round(parseFloat(s) * 100);
const kwh = (c) => inr(c / 100, 2);
const rs = (p) => inr(p / 100, 2);
const RATE_P = Math.round(Number(B.rate) * 100);

// ---------- aggregate ----------
const invs = D.inverters;
const dates = Object.keys(D.daily).sort();
const monthKeys = [...new Set(dates.map((d) => d.slice(0, 7)))];
const months = monthKeys.map((k) => {
  const ds = dates.filter((d) => d.startsWith(k));
  const per = {}; invs.forEach((i) => (per[i] = ds.reduce((s, d) => s + cK(D.daily[d][i]), 0)));
  const tot = invs.reduce((s, i) => s + per[i], 0);
  const [y, m] = k.split("-").map(Number);
  const first = ds[0] > D.start ? ds[0] : (D.start.slice(0, 7) === k ? D.start : k + "-01");
  const lastDay = new Date(y, m, 0).getDate();
  const last = D.end.slice(0, 7) === k ? D.end : `${k}-${String(lastDay).padStart(2, "0")}`;
  return { k, y, m, lastDay, label: `${MS[m - 1]} ${y}`, period: `${shortDate(first).slice(0, 6)} – ${shortDate(last)}`,
           per, tot, amt: Math.round((tot * RATE_P) / 100) };
});
const totK = months.reduce((s, m) => s + m.tot, 0);
const totInv = {}; invs.forEach((i) => (totInv[i] = months.reduce((s, m) => s + m.per[i], 0)));
const value = months.reduce((s, m) => s + m.amt, 0);
let taxRows = [], tax = 0;
if (!EXEMPT) {
  const r = gst.rate || 18;
  if (gst.mode === "cgst_sgst") {
    const half = Math.round((value * r) / 2 / 100);
    taxRows = [[`CGST @ ${r / 2}%`, half], [`SGST @ ${r / 2}%`, half]]; tax = 2 * half;
  } else {
    const t = Math.round((value * r) / 100); taxRows = [[`IGST @ ${r}%`, t]]; tax = t;
  }
}
const gross = value + tax;
const payable = Math.round(gross / 100) * 100; // whole rupees, in paise
const roundOff = payable - gross;

// reconciliation: second route from parser summary (Decimal-exact)
const parserTot = cK(D.summary.grand_total_kwh);
if (parserTot !== totK) throw new Error(`kWh mismatch: builder ${totK} vs parser ${parserTot}`);
invs.forEach((i) => { if (cK(D.summary.inverter_totals[i]) !== totInv[i]) throw new Error("inverter total mismatch " + i); });
if (Math.abs(Math.round((totK * RATE_P) / 100) - value) > months.length) throw new Error("line rounding drift too large");

// ---------- styling ----------
const GREEN = "1E5631", LIGHT = "E8F1EA", GREY = "F2F2F2", LINE = "A6A6A6", FONT = "Arial";
const W = 10466;
const thin = { style: BorderStyle.SINGLE, size: 4, color: LINE };
const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const ALLB = { top: thin, bottom: thin, left: thin, right: thin };
const NOB = { top: none, bottom: none, left: none, right: none };
const R = AlignmentType.RIGHT, CEN = AlignmentType.CENTER, L = AlignmentType.LEFT;
const run = (text, o = {}) => new TextRun({ text, font: FONT, size: o.size || 17, bold: o.bold, italics: o.italics, color: o.color || "000000" });
function p(text, o = {}) {
  return new Paragraph({ children: Array.isArray(text) ? text : [run(text, o)], alignment: o.align || L,
    spacing: { before: o.before || 0, after: o.after ?? 20 }, border: o.border });
}
function cell(content, width, o = {}) {
  const kids = (Array.isArray(content) ? content : [content]).map((c) => (typeof c === "string" ? p(c, o) : c));
  return new TableCell({ children: kids, width: { size: width, type: WidthType.DXA }, borders: o.borders || ALLB,
    verticalAlign: o.valign || VerticalAlign.CENTER, columnSpan: o.span,
    shading: o.fill ? { fill: o.fill, type: ShadingType.CLEAR, color: "auto" } : undefined,
    margins: { top: o.mt ?? 50, bottom: o.mb ?? 50, left: 90, right: 90 } });
}
const table = (widths, rows) => new Table({ width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths, rows });
const spacer = (h = 80) => new Paragraph({ children: [], spacing: { after: h } });
const kv = (k, v) => p([run(k, { bold: true, size: 16 }), run(v, { size: 16 })]);
const hcell = (t, w, align = L, o = {}) => cell(p(t, { bold: true, size: o.size || 16, color: "FFFFFF", align }), w, { fill: GREEN, span: o.span });

// ---------- page 1 ----------
const title = EXEMPT ? "BILL OF SUPPLY" : "TAX INVOICE";
const subtitle = EXEMPT ? "Supply of exempt goods – Rule 49, CGST Rules 2017" : "Section 31, CGST Act 2017";
const header = table([6300, 4166], [new TableRow({ children: [
  cell([
    p(S.legal_name, { bold: true, size: 26, color: GREEN, after: 30 }),
    p(S.brand_line, { size: 16, color: "595959", italics: true, after: 60 }),
    ...S.address_lines.map((l, i) => p(l, { size: 16, after: i === S.address_lines.length - 1 ? 60 : 20 })),
    p([run("GSTIN: ", { bold: true, size: 16 }), run(S.gstin, { size: 16 }), run("     PAN: ", { bold: true, size: 16 }), run(S.pan, { size: 16 })]),
    p([run("CIN: ", { bold: true, size: 16 }), run(S.cin, { size: 16 }), run("     State: ", { bold: true, size: 16 }), run(`${S.state} (Code ${S.state_code})`, { size: 16 })]),
  ], 6300, { borders: NOB, valign: VerticalAlign.TOP, mt: 0 }),
  cell([
    p(title, { bold: true, size: 32, color: GREEN, align: R, after: 20 }),
    p(subtitle, { size: 14, italics: true, color: "595959", align: R, after: 20 }),
    p(doc.copy_label || "ORIGINAL FOR RECIPIENT", { size: 14, bold: true, color: "595959", align: R }),
  ], 4166, { borders: NOB, valign: VerticalAlign.TOP, mt: 0 }),
] })]);
const rule = new Paragraph({ children: [], spacing: { before: 60, after: 120 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: GREEN, space: 1 } } });

const buyerLines = [
  p(B.name, { bold: true, size: 18, after: 40 }),
  ...B.address_lines.map((l, i) => p(l, { size: 16, after: i === B.address_lines.length - 1 ? 60 : 20 })),
];
if (B.attn) buyerLines.push(kv("Kind Attn: ", B.attn));
buyerLines.push(kv("GSTIN: ", B.gstin || "Unregistered"));
if (B.pan) buyerLines.push(kv("PAN: ", B.pan));
buyerLines.push(kv("Place of Supply: ", `${B.state} (Code ${B.state_code})`));
if (B.site) buyerLines.push(kv("Site: ", B.site));
const docLines = [
  kv(EXEMPT ? "Bill No.: " : "Invoice No.: ", doc.number),
  kv(EXEMPT ? "Bill Date: " : "Invoice Date: ", longDate(doc.date)),
  kv("Billing Period: ", `${longDate(D.start)} – ${longDate(D.end)}`),
  kv("Payment Due Date: ", longDate(doc.due_date)),
  kv("Contract: ", B.contract),
  kv("Tariff: ", `Rs ${Number(B.rate).toFixed(2)} per kWh${B.rate_note ? " (" + B.rate_note + ")" : ""}`),
  kv("Reverse Charge: ", "Not applicable"),
];
const parties = table([5233, 5233], [
  new TableRow({ children: [hcell("BILLED TO (RECIPIENT)", 5233), hcell("DOCUMENT DETAILS", 5233)] }),
  new TableRow({ children: [cell(buyerLines, 5233, { valign: VerticalAlign.TOP }), cell(docLines, 5233, { valign: VerticalAlign.TOP })] }),
]);

const code = EXEMPT ? "2716 00 00" : (gst.sac || gst.hsn || "");
const CW = [450, 3366, 1050, 1900, 1250, 900, 1550];
const itemRows = [new TableRow({ tableHeader: true, children:
  ["#", "Description", EXEMPT ? "HSN" : "HSN/SAC", "Period", "Energy (kWh)", "Rate (Rs/kWh)", "Amount (Rs)"]
    .map((h, i) => hcell(h, CW[i], i >= 4 ? R : i === 0 ? CEN : L)) })];
months.forEach((m, i) => itemRows.push(new TableRow({ children: [
  cell(p(String(i + 1), { align: CEN }), CW[0]),
  cell(p(`${cfg.line_label || "Solar energy supplied"} – ${m.label}`), CW[1]),
  cell(p(code, { size: 16 }), CW[2]),
  cell(p(m.period, { size: 16 }), CW[3]),
  cell(p(kwh(m.tot), { align: R }), CW[4]),
  cell(p(Number(B.rate).toFixed(2), { align: R }), CW[5]),
  cell(p(rs(m.amt), { align: R }), CW[6]),
] })));
itemRows.push(new TableRow({ children: [
  cell(p(EXEMPT ? "Total energy supplied and value of supply" : "Total energy supplied and taxable value", { bold: true }), CW[0] + CW[1] + CW[2] + CW[3], { span: 4, fill: LIGHT }),
  cell(p(kwh(totK), { bold: true, align: R }), CW[4], { fill: LIGHT }),
  cell(p(""), CW[5], { fill: LIGHT }),
  cell(p(rs(value), { bold: true, align: R }), CW[6], { fill: LIGHT }),
] }));

const TW = [6466, 2500, 1500];
const trow = (label, val, o = {}) => new TableRow({ children: [
  cell(p(""), TW[0], { borders: NOB }),
  cell(p(label, { bold: o.bold, size: o.size || 17 }), TW[1], { fill: o.fill }),
  cell(p(val, { bold: o.bold, size: o.size || 17, align: R, color: o.color }), TW[2], { fill: o.fill }),
] });
const totRows = [trow(EXEMPT ? "Value of supply" : "Taxable value", rs(value))];
if (EXEMPT) totRows.push(trow("GST", "Nil – exempt")); else taxRows.forEach(([l, v]) => totRows.push(trow(l, rs(v))));
totRows.push(trow("Round off", rs(roundOff)));
totRows.push(trow("AMOUNT PAYABLE (Rs)", rs(payable), { bold: true, fill: LIGHT, size: 19, color: GREEN }));

const bullet = (t) => p([run("–  ", { size: 15 }), run(t, { size: 15 })], { after: 30 });
const exclKwh = Object.values(D.excluded || {}).reduce((s, r) => s + Object.values(r).reduce((a, v) => a + cK(v), 0), 0);
const notes = [];
if (EXEMPT) notes.push("Supply of electrical energy (HSN 2716 00 00) is exempt from GST under Sl. No. 104 of Notification No. 2/2017 – Central Tax (Rate) dated 28.06.2017 and the corresponding Maharashtra SGST notification. No GST is charged; this Bill of Supply is issued in place of a tax invoice.");
const invNames = invs.map((i) => "Inverter " + i).join(invs.length === 2 ? " and " : ", ");
notes.push(B.meter_basis === "meter"
  ? "Energy is measured at the solar generation meter at the site. Readings for the billing period are in Annexure A."
  : `Energy is measured as AC output of ${invNames} at the site. Daily readings for the billing period are in Annexure A.`);
const FIRST = cfg.first_bill === true; // first bill after COD: disclose pre-COD test energy
if (FIRST && exclKwh > 0) {
  notes.push(`Billing begins on ${longDate(D.start)}. Test generation of ${kwh(exclKwh)} kWh recorded before that date is not billed.`);
}
if ((D.gaps || []).length) notes.push(`${D.gaps.length} inverter-day reading(s) were unavailable in the billing period and are billed at nil.`);
(cfg.extra_notes || []).forEach((n) => notes.push(n));
notes.push(`Please pay by the due date and quote the ${EXEMPT ? "Bill" : "Invoice"} No. as the payment reference.`);
notes.push("We certify that the particulars given above are true and correct.");

const bk = S.bank;
const bankLines = [kv("Account Name: ", bk.account_name), kv("Bank: ", bk.bank), kv("Branch: ", bk.branch),
  kv("Account No.: ", bk.account_no), kv("IFSC: ", bk.ifsc)];
if (bk.swift) bankLines.push(kv("SWIFT: ", bk.swift));
const notesBank = table([6000, 4466], [
  new TableRow({ children: [hcell("DECLARATION AND NOTES", 6000), hcell("PAYMENT DETAILS (NEFT / RTGS)", 4466)] }),
  new TableRow({ children: [cell(notes.map(bullet), 6000, { valign: VerticalAlign.TOP }), cell(bankLines, 4466, { valign: VerticalAlign.TOP })] }),
]);
const sign = table([5233, 5233], [new TableRow({ children: [
  cell([p("Receiver's acknowledgement", { size: 15, color: "595959", before: 500 }), p("(Signature and stamp)", { size: 14, color: "7F7F7F", italics: true })], 5233, { borders: NOB, valign: VerticalAlign.BOTTOM }),
  cell([p("For " + S.legal_name, { bold: true, size: 17, align: R, after: 560 }), p(S.signatory, { bold: true, size: 17, align: R }), p(S.signatory_title, { size: 16, align: R })], 5233, { borders: NOB, valign: VerticalAlign.TOP }),
] })]);

// ---------- Annexure A ----------
const dec = Math.min(2, Math.max(1, ...dates.flatMap((d) => invs.map((i) => ((D.daily[d][i].split(".")[1] || "").replace(/0+$/, "")).length))));
const fx = (c) => inr(c / 100, dec);
const nCols = months.length * (invs.length + 1);
let annex;
if (nCols <= 12) {
  const dayW = 610, cw = Math.floor((W - dayW) / nCols), AW = [dayW, ...Array(nCols).fill(cw)];
  AW[AW.length - 1] += W - AW.reduce((a, b) => a + b, 0);
  const sub = [...invs.map((i) => "Inv " + i), "Total"];
  const rows = [
    new TableRow({ tableHeader: true, children: [hcell("Day", dayW, CEN, { size: 14 }), ...months.map((m) => hcell(m.label, cw * (invs.length + 1), CEN, { size: 15, span: invs.length + 1 }))] }),
    new TableRow({ tableHeader: true, children: [cell(p(""), dayW, { fill: LIGHT }), ...months.flatMap(() => sub.map((s) => cell(p(s, { bold: true, size: 14, align: R }), cw, { fill: LIGHT })))] }),
  ];
  for (let day = 1; day <= 31; day++) {
    const fill = day % 2 === 0 ? GREY : undefined, o = { mt: 10, mb: 10, fill };
    const cells = [cell(p(String(day).padStart(2, "0"), { size: 14, align: CEN }), dayW, { mt: 10, mb: 10 })];
    months.forEach((m) => {
      const ds = `${m.k}-${String(day).padStart(2, "0")}`, rec = D.daily[ds];
      if (rec) {
        invs.forEach((i) => cells.push(cell(p(fx(cK(rec[i])), { size: 14, align: R }), cw, o)));
        cells.push(cell(p(fx(invs.reduce((s, i) => s + cK(rec[i]), 0)), { size: 14, align: R, bold: true }), cw, o));
      } else {
        const lab = day <= m.lastDay && (ds < D.start || ds > D.end) ? "–" : "";
        for (let k = 0; k <= invs.length; k++) cells.push(cell(p(lab, { size: 14, align: CEN, color: "A6A6A6" }), cw, o));
      }
    });
    rows.push(new TableRow({ children: cells }));
  }
  rows.push(new TableRow({ children: [cell(p("Total", { bold: true, size: 14 }), dayW, { fill: LIGHT }),
    ...months.flatMap((m) => [...invs.map((i) => m.per[i]), m.tot].map((v) => cell(p(kwh(v), { bold: true, size: 14, align: R }), cw, { fill: LIGHT })))] }));
  annex = table(AW, rows);
} else {
  const dW = 1800, cw = Math.floor((W - dW) / (invs.length + 1)), AW = [dW, ...Array(invs.length + 1).fill(cw)];
  AW[AW.length - 1] += W - AW.reduce((a, b) => a + b, 0);
  const rows = [new TableRow({ tableHeader: true, children: [hcell("Date", dW, L, { size: 14 }), ...invs.map((i) => hcell("Inverter " + i, cw, R, { size: 14 })), hcell("Total", cw, R, { size: 14 })] })];
  dates.forEach((d, n) => {
    const o = { mt: 10, mb: 10, fill: n % 2 ? GREY : undefined }, rec = D.daily[d];
    rows.push(new TableRow({ children: [cell(p(shortDate(d), { size: 14 }), dW, o), ...invs.map((i) => cell(p(fx(cK(rec[i])), { size: 14, align: R }), cw, o)),
      cell(p(fx(invs.reduce((s, i) => s + cK(rec[i]), 0)), { size: 14, align: R, bold: true }), cw, o)] }));
  });
  rows.push(new TableRow({ children: [cell(p("Total", { bold: true, size: 14 }), dW, { fill: LIGHT }), ...invs.map((i) => cell(p(kwh(totInv[i]), { bold: true, size: 14, align: R }), cw, { fill: LIGHT })), cell(p(kwh(totK), { bold: true, size: 14, align: R }), cw, { fill: LIGHT })] }));
  annex = table(AW, rows);
}

const rcW = Math.floor((W - 3466) / (invs.length + 1)), RW = [3466, ...Array(invs.length + 1).fill(rcW)];
RW[RW.length - 1] += W - RW.reduce((a, b) => a + b, 0);
const recon = table(RW, [
  new TableRow({ children: [hcell("Reconciliation", RW[0], L, { size: 15 }), ...invs.map((i, n) => hcell(`Inverter ${i} (kWh)`, RW[n + 1], R, { size: 15 })), hcell("Total (kWh)", RW[RW.length - 1], R, { size: 15 })] }),
  ...months.map((m) => new TableRow({ children: [cell(p(`${m.label} (${m.period})`, { size: 15 }), RW[0]),
    ...invs.map((i, n) => cell(p(kwh(m.per[i]), { size: 15, align: R }), RW[n + 1])), cell(p(kwh(m.tot), { size: 15, align: R }), RW[RW.length - 1])] })),
  new TableRow({ children: [cell(p(`Billing period total = ${EXEMPT ? "Bill" : "Invoice"} line items 1–${months.length}`, { bold: true, size: 15 }), RW[0], { fill: LIGHT }),
    ...invs.map((i, n) => cell(p(kwh(totInv[i]), { bold: true, size: 15, align: R }), RW[n + 1], { fill: LIGHT })), cell(p(kwh(totK), { bold: true, size: 15, align: R }), RW[RW.length - 1], { fill: LIGHT })] }),
]);
const annexFoot = [];
const hasDash = nCols <= 12 && months.some((m) => m.k + "-01" < D.start || `${m.k}-${String(m.lastDay).padStart(2, "0")}` > D.end);
if (FIRST && exclKwh > 0) {
  const ed = Object.keys(D.excluded).sort().map(shortDate).join(", ");
  annexFoot.push(p(`${hasDash ? "“–” marks days outside the billing period. " : ""}Test generation of ${kwh(exclKwh)} kWh recorded before the billing start date (${ed}) is excluded from this ${EXEMPT ? "bill" : "invoice"}.`, { size: 14, italics: true, color: "595959", before: 100 }));
} else if (hasDash) {
  annexFoot.push(p("“–” marks days outside the billing period.", { size: 14, italics: true, color: "595959", before: 100 }));
}

// ---------- assemble ----------
const fr = (t) => run(t, { size: 14, color: "7F7F7F" });
const footer = new Footer({ children: [new Paragraph({ alignment: CEN, children: [
  fr(`${S.legal_name}  |  GSTIN ${S.gstin}  |  ${EXEMPT ? "Bill" : "Invoice"} No. ${doc.number}  |  Page `),
  new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 14, color: "7F7F7F" }), fr(" of "),
  new TextRun({ children: [PageNumber.TOTAL_PAGES], font: FONT, size: 14, color: "7F7F7F" }),
] })] });
const document = new Document({
  creator: S.legal_name, title: `${title} ${doc.number}`,
  styles: { default: { document: { run: { font: FONT, size: 17 } } } },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 640, bottom: 640, left: 720, right: 720 } } },
    footers: { default: footer },
    children: [
      header, rule, parties, spacer(140), table(CW, itemRows), spacer(60), table(TW, totRows),
      p([run("Amount in words: ", { bold: true }), run(`Rupees ${words(payable / 100)} Only`, { italics: true })], { before: 100, after: 100 }),
      notesBank, spacer(120), sign,
      new Paragraph({ children: [new PageBreak()] }),
      p(`ANNEXURE A – DAILY SOLAR GENERATION (kWh)`, { bold: true, size: 22, color: GREEN, after: 30 }),
      p(`${EXEMPT ? "Bill" : "Invoice"} No. ${doc.number}  |  ${B.name}${B.short_location ? ", " + B.short_location : ""}  |  ${B.capacity || ""} plant  |  Source: ${B.meter_basis === "meter" ? "generation meter readings" : "inverter reports, " + invNames}`, { size: 15, color: "595959", after: 120 }),
      annex, spacer(160), recon, ...annexFoot,
    ],
  }],
});
Packer.toBuffer(document).then((buf) => {
  fs.mkdirSync(path.dirname(cfg.out_docx), { recursive: true });
  fs.writeFileSync(cfg.out_docx, buf);
  console.log(JSON.stringify({
    out: cfg.out_docx, type: title, period: `${D.start} to ${D.end}`,
    months: months.map((m) => ({ month: m.label, kwh: kwh(m.tot), amount: rs(m.amt), ...Object.fromEntries(invs.map((i) => ["inv" + i, kwh(m.per[i])])) })),
    total_kwh: kwh(totK), value: rs(value), tax: rs(tax), round_off: rs(roundOff), payable: rs(payable),
    in_words: `Rupees ${words(payable / 100)} Only`, excluded_kwh: kwh(exclKwh), gaps: (D.gaps || []).length,
    checks: "parser total = builder total; inverter totals match; line rounding within tolerance",
  }, null, 1));
});
