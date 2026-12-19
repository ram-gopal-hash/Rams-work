# Investor Teaser Template Reference

## PPTX Template Editing Workflow

### Prerequisites
```bash
pip install "markitdown[pptx]" Pillow --break-system-packages
```

### Step-by-Step

1. **Extract text to understand structure:**
```bash
python -m markitdown template.pptx
```

2. **Generate thumbnails for visual reference:**
```bash
python /mnt/skills/public/pptx/scripts/thumbnail.py template.pptx
```

3. **Unpack:**
```bash
python /mnt/skills/public/pptx/scripts/office/unpack.py template.pptx unpacked/
```

4. **Edit slide XML** — use str_replace tool on `unpacked/ppt/slides/slide1.xml`

5. **Pack:**
```bash
python /mnt/skills/public/pptx/scripts/office/pack.py unpacked/ output.pptx --original template.pptx
```

6. **Visual QA:**
```bash
python /mnt/skills/public/pptx/scripts/office/soffice.py --headless --convert-to pdf output.pptx
pdftoppm -jpeg -r 200 output.pdf slide
```

---

## Field Mapping — Standard Teaser Template

### Target Overview Table (Left Side)

| Template Field | Green2Green Value |
|---------------|-------------------|
| Name | Green2Green Enterprises Pvt. Ltd. |
| Date of Incorporation | 2023 |
| Business purpose | Solar IPP - Distributed Generation (DISCOM + C&I/SME) |
| MD | Promoter-led |
| No. of Employees | 15 (scaling to 100+) |
| Registered Office | Mumbai, Maharashtra |
| Project Locations | Pan-India (Solar Belt States) |
| Shareholding Pattern | 100% Promoter-held; seeking Rs. [X] Cr |

### Financial Summary Table (Right Side)

Columns depend on what's available:
- **FY25(A):** Startup actuals (zero revenue, losses = holdco opex ~Rs. 0.40 Cr)
- **FY27(P):** First full year projection from model
- **FY30(P):** Mid-point projection showing scale

All values in Rs. Crore = Model values in Rs. Lakhs ÷ 100.

EBIT = EBITDA - Book Depreciation (not IT depreciation).

For FY25 startup year: EBIT = EBITDA = PAT = negative holdco opex only.
Mark margins as "n.m." (not meaningful) for startup year.

### Investment Highlights (Bottom Left)

Three bullet points:
1. Portfolio scale: "[X] MW solar portfolio ([Y] DISCOM + [Z] SME) over FY27-FY33"
2. Revenue quality: "Contracted PPA revenue (8-25 yr); Rs. [X] Cr at scale"
3. Margin story: "Scalable holdco; EBITDA [X]% to [Y]%"

**Keep each to one line (≤60 chars) to fit template constraints.**

### Transaction Rationale (Bottom Right)

Three sections with headers and short paragraphs:
1. **Reason for Capital Raise:** Equity ask, MW target, total capex, debt leverage
2. **Deal structure:** Minority stake, holdco structure, SPV deployment, D:E
3. **Promoter Management Position:** Operational control, board representation, exit path

**Keep each paragraph to 2 lines (≤100 chars) to fit template.**

---

## XML Editing Patterns

### Replacing Simple Text
```python
xml = xml.replace('<a:t>Old Text</a:t>', '<a:t>New Text</a:t>')
```

### Filling Empty Table Cells

Empty cells have `<a:endParaRPr>` with no `<a:r>` element before it. Insert a run:

```python
def fill_after_label(xml, label, value):
    """Find label in table, fill next cell with value."""
    label_pos = xml.find(f'<a:t>{label}</a:t>')
    end_tc = xml.find('</a:tc>', label_pos)
    next_tc = xml.find('<a:tc>', end_tc)
    end_para = xml.find('<a:endParaRPr', next_tc)

    insert = f'''<a:r>
        <a:rPr lang="en-US" sz="1100" dirty="0">
          <a:latin typeface="Arial" panose="020B0604020202020204" pitchFamily="34" charset="0"/>
          <a:cs typeface="Arial" panose="020B0604020202020204" pitchFamily="34" charset="0"/>
        </a:rPr>
        <a:t>{value}</a:t>
      </a:r>
      '''
    xml = xml[:end_para] + insert + xml[end_para:]
    return xml
```

### Filling Financial Table Rows (3 columns)

For rows like Revenue with 3 year columns:

```python
def fill_fin_row(xml, label, v1, v2, v3):
    pos = xml.find(f'<a:t>{label}</a:t>')
    for val in [v1, v2, v3]:
        end_tc = xml.find('</a:tc>', pos)
        next_tc = xml.find('<a:tc>', end_tc)
        end_para = xml.find('<a:endParaRPr', next_tc)
        # Insert <a:r> with value before <a:endParaRPr>
        # Then advance pos past the insertion
```

### Common Gotchas

1. **Split runs in Korean template:** The original template uses Korean fonts (`휴먼모음T`, `맑은 고딕`). Company name "A社" is split across two `<a:r>` elements. Replace both and switch font to Arial.

2. **% row alignment:** The financial table has three `%` rows (EBIT%, EBITDA%, PAT%). When inserting values, be careful not to put them in the label cell — find the data cells by navigating past `</a:tc>` to the next `<a:tc>`.

3. **Text overflow:** The template has fixed text box sizes. Keep investment highlights and transaction text SHORT. Test with visual QA after every edit.

4. **Semicolons as separators:** The original template uses "  ;" as bullet separators in the Investment Highlights and Transaction sections. Replace these with empty `<a:t></a:t>`.

5. **Footer overlap:** The bottom of the slide has a footer ("Strictly private and confidential") that can be overlapped by long text. Keep the last bullet point and transaction section text to 1-2 short lines.
