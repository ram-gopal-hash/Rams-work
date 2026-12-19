# GST treatment of RESCO energy bills

For discussion only. This is not tax or legal advice. Get the CA's written position before changing any client's GST mode.

## Default: exempt supply, Bill of Supply

- G2G sells solar electricity per kWh under a PPA. Electrical energy is HSN 2716 00 00. It is exempt under Sl. No. 104 of Notification No. 2/2017 – Central Tax (Rate) dated 28.06.2017, and under the matching State notification.
- A registered supplier making an exempt supply issues a **Bill of Supply** under Rule 49 of the CGST Rules. It does not issue a tax invoice.
- The bill states "No GST charged" and cites the exemption. It shows no CGST, SGST or IGST lines.
- The Bill of Supply still carries the following:
  - G2G's GSTIN, a consecutive serial number unique for the financial year, and the date.
  - The recipient's name and address, plus GSTIN if the recipient is registered.
  - HSN, description, value, and signature.
- R R Hospital is billed this way. Ram confirmed on 3 Nov 2026 that its supply carries no GST.

## Using `gst.mode` other than exempt

Use `cgst_sgst` or `igst` only when Ram confirms that the client's contract is drafted as a taxable service and the CA has signed off. Use `igst` when the client's state code differs from G2G's (27).

- **Rate and code.** Assumed: 18%. The SAC must come from the CA. Do not pick one.
- **Customer economics.**
  - A client that is GST-registered and makes taxable supplies (most manufacturing MSMEs) can claim the 18% back as input tax credit (ITC). For them, a taxable service structure costs nothing.
  - A client that is exempt or unregistered pays the 18% as a real cost. This covers hospitals and other healthcare, education, and unregistered entities.
  - For example, Rs 6.90/kWh becomes Rs 8.14/kWh effective. To keep that client's cost unchanged, G2G's pre-tax tariff would drop to Rs 5.85/kWh.
- **What G2G gains.**
  - G2G gets ITC on GST paid on EPC and O&M. Under the exempt structure that GST is a sunk cost.
  - Weigh the one-time EPC ITC against the tariff cut over the PPA life. You need the EPC GST figure from the vendor invoices to make the comparison.
- **Substance over label.** Likely: if the consideration is still per kWh of energy delivered, the tax department can treat the supply as electricity whatever the contract calls it.
  - A service structure is more defensible when the consideration is a fixed monthly fee for the use of the plant or an energy service, rather than a per-kWh price.
  - That shifts generation risk to the client. This is a commercial change, not just a drafting change.
- **Timing.** A signed PPA can only move to a new structure by amendment, and only for supply after the amendment. Never re-characterise months already billed.

## Common ITC note

While G2G makes exempt supplies, ITC on common inputs used for both exempt and taxable supplies needs proportionate reversal under Rules 42 and 43. Flag this to the CA if G2G starts any taxable line of business alongside exempt energy sales.
