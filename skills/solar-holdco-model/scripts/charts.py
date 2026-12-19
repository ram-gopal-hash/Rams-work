#!/usr/bin/env python3
"""Rewrite the deck's two data charts from the model.

A chart carries its own embedded workbook, so editing the slide text leaves it
stale and nothing in a text-based gate would notice.
"""
import json
from pptx.chart.data import CategoryChartData

REG = {e["lab"]: e for e in json.load(open("/tmp/register.json"))}

def fmt_labels(chart, nf):
    """replace_data resets labels to General, which prints 60.62 as 61."""
    for pl in chart.plots:
        pl.has_data_labels = True
        pl.data_labels.number_format = nf
        pl.data_labels.number_format_is_linked = False
        for ser in pl.series:
            dl = ser.data_labels
            dl.number_format = nf
            dl.number_format_is_linked = False

def proj_chart(chart, log):
    """Slide 13: EBITDA and free cash to equity, Y1 to Y7."""
    cats = [f"Y{y}" for y in range(1, 8)]
    want = {"EBITDA": "EBITDA, Rs Cr", "Free cash to equity": "free cash to equity, Rs Cr"}
    cd = CategoryChartData(); cd.categories = cats
    names = [s.name for pl in chart.plots for s in pl.series]
    for nm in names:
        metric = want.get(nm)
        if metric is None: log.append(f"slide 13 chart: no mapping for series {nm!r}"); return
        vals = []
        for y in range(1, 8):
            e = REG.get(f"Y{y} {metric}")
            if e is None: log.append(f"slide 13 chart: no entry for Y{y} {metric}"); return
            vals.append(round(e["mdl"], 2))
        cd.add_series(nm, vals)
    chart.replace_data(cd)
    fmt_labels(chart, "0.0")
    return True

def tornado(chart, sweep, scen, base_irr, log):
    """Slide 15: reduction in equity IRR, in percentage points, largest first."""
    SRC = {
      "Generation 10% below P50": ("scen", "Generation down 10%"),
      "Exit at 7.0x not 9.0x":    ("sweep", "Exit 7.0x"),
      "Capex 10% over budget":    ("scen", "Capex up 10%"),
      "SLM tax depreciation":     ("sweep", "Tax depreciation 5.28% SLM"),
      "BESS host with no diesel":  ("sweep", "No diesel: tariff savings only"),
      "C&I tariff Rs 4.50":       ("sweep", "C&I tariff Rs 4.50"),
      "Open access Rs 3.75":      ("sweep", "Open access Rs 3.75"),
      "DISCOM tariff Rs 2.50":    ("sweep", "DISCOM tariff Rs 2.50"),
      "Debt at 10.75%":           ("sweep", "Interest 10.75%"),
    }
    bars = []
    for label, (src, key) in SRC.items():
        v = (sweep.get(key, {}).get("irr") if src == "sweep" else scen.get(key))
        if v is None: log.append(f"slide 15 tornado: no result for {label!r} ({key})"); return
        bars.append((label, round((base_irr - v) * 100, 2)))
    bars.sort(key=lambda t: -t[1])
    cd = CategoryChartData()
    cd.categories = [b[0] for b in bars]
    cd.add_series("Change in equity IRR, percentage points", [b[1] for b in bars])
    chart.replace_data(cd)
    fmt_labels(chart, "0.0")
    if chart.has_title:
        tf = chart.chart_title.text_frame
        p = tf.paragraphs[0]
        txt = f"Reduction in equity IRR from a {base_irr*100:.2f}% base case, percentage points"
        if p.runs:
            p.runs[0].text = txt
            for r in p.runs[1:]: r.text = ""
        else: p.add_run().text = txt
    return bars
