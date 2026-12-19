#!/usr/bin/env python3
"""Restate the deck and the plan to the current model.

For every register entry whose model value has moved, find the figure as it is
currently printed and replace it with the model's value at the same precision.
Reports every ambiguous or missing replacement rather than guessing.

    python3 restate.py deck_in.pptx plan_in.docx deck_out.pptx plan_out.docx
"""
import json, re, sys, collections
from pptx import Presentation
import docx

DIN, PIN, DOUT, POUT = sys.argv[1:5]
REG = json.load(open("/tmp/register.json"))

def dpof(v):
    t = repr(float(v))
    return len(t.split(".")[1].rstrip("0")) if "." in t else 0

def unitof(lab, v):
    if isinstance(v,float) and v < 1.5 and any(k in lab for k in ("IRR","yield","terminal")):
        return "pct"
    if "DSCR" in lab or "money" in lab: return "x"
    return "cr"

def forms(v, u, dp):
    """Every way this figure could legitimately be printed, longest first."""
    out = []
    if u == "pct": dp = max(0, dp-2)      # 0.2474 prints as 24.74%, not 24.7400%
    for d in sorted({dp, max(dp,1), max(dp,2)}, reverse=True):
        if u == "pct":  out += [f"{v*100:.{d}f}%", f"{v*100:.{d}f}"]
        elif u == "x":  out += [f"{v:.{d}f}x", f"{v:.{d}f}"]
        else:           out += [f"{v:,.{d}f}", f"{v:.{d}f}"]
    seen=set(); return [x for x in out if not (x in seen or seen.add(x))]

# ── every text run in both documents, as one addressable list ─────────────
OWNED = set()
def own(t):
    for row in list(t.rows):
        for c in row.cells:
            for p_ in (c.paragraphs if hasattr(c, "paragraphs") else c.text_frame.paragraphs):
                # hold the element itself: lxml recycles proxies, so an id()
                # taken now can belong to a different node by the time it is read
                OWNED.add(p_._p)

def deck_runs(prs):
    for si, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            tfs = []
            if sh.has_text_frame: tfs.append(sh.text_frame)
            if sh.has_table:
                for r in sh.table.rows:
                    for c in r.cells: tfs.append(c.text_frame)
            for tf in tfs:
                for p in tf.paragraphs:
                    yield ("deck", si, p)

def plan_runs(d):
    for p in d.paragraphs: yield ("plan", 0, p)
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs: yield ("plan", 0, p)

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import tables as TB
from openpyxl import load_workbook
RFP = json.load(open("/tmp/platform_model_refs.json"))
RET = load_workbook(sys.argv[5], data_only=True)["Returns"]
EX  = {k: [RET.cell(r, c).value for c in (4, 5, 6)] for k, r in RFP["EXROW"].items()}
_LR = load_workbook(sys.argv[5], data_only=True)["Line Returns"]
for _r in range(1, 30):
    if str(_LR.cell(_r, 2).value or "").strip().lower() == "demand aggregation":
        TB.VPP_IRR = _LR.cell(_r, 9).value; break

prs = Presentation(DIN); doc = docx.Document(PIN)
tlog = []
for s_ in prs.slides:
    for sh in s_.shapes:
        if not sh.has_table: continue
        head = [c.text.strip() for c in list(sh.table.rows)[0].cells]
        if head[:2] == ["Business line", "Scale"]:
            TB.deck_lines(sh.table, tlog); own(sh.table)
        elif head[:4] == ["", "Y1", "Y4", "Y7"]:
            TB.deck_proj(sh.table, tlog); own(sh.table)
        elif head[0].startswith("Exit multiple"):
            TB.deck_exit(sh.table, EX, tlog); own(sh.table)
for t in doc.tables:
    head = [c.text.strip() for c in list(t.rows)[0].cells]
    if head[:3] == ["", "Y1", "Y2"]:
        TB.plan_table4(t, tlog); own(t)
    elif head[:3] == ["Line", "Scale", "Volume"]:
        TB.deck_lines(t, tlog, plan=True); own(t)
    elif head[:4] == ["", "8.0x", "9.0x", "10.0x"]:
        TB.plan_exit(t, EX, TB.REG["Y7 EBITDA, Rs Cr"]["mdl"], tlog); own(t)
    elif head[:2] == ["Variable", "Range tested"]:
        import prose as PR
        for row in list(t.rows)[1:]:
            lab = row.cells[0].text.strip()
            lab = PR.SENS_RENAME.get(lab, lab)
            v = PR.SENS.get(lab)
            if v is None: tlog.append(f"plan table 5: no sweep row for {lab!r}"); continue
            TB.setcell(row.cells[0], lab)
            for ci, txt in zip((1, 2, 3), v): TB.setcell(row.cells[ci], txt)
        own(t)

# the two data charts carry their own embedded workbook
import charts as CH, prose as PR
SCJ = json.load(open("/tmp/scen.json")); SWP = json.load(open("/tmp/sweep_all.json"))
SCEN_IRR = {k: v["irr"] for k, v in SCJ["scen"].items()}
for s_ in prs.slides:
    for sh in s_.shapes:
        if not sh.has_chart: continue
        c = sh.chart
        names = [se.name for pl in c.plots for se in pl.series]
        if names == ["EBITDA", "Free cash to equity"]:
            CH.proj_chart(c, tlog); tlog.append("slide 13 chart rebuilt")
        elif c.has_title and "equity IRR" in c.chart_title.text_frame.text:
            bars = CH.tornado(c, SWP, SCEN_IRR, SCJ["base_irr"], tlog)
            if bars: tlog.append("tornado rebuilt: " +
                                 ", ".join(f"{b[0]} {b[1]:.2f}" for b in bars))

print(f"tables rewritten; {len(TB.CONSUMED)} register entries consumed positionally")
for m in tlog: print("   NOTE  " + m)

ALL_PARAS = list(deck_runs(prs)) + list(plan_runs(doc))
# the value-matching pass must not touch a cell a positional pass owns
PARAS = [x for x in ALL_PARAS if x[2]._p not in OWNED]

def ptext(p): return "".join(r.text for r in p.runs)

def replace_in(p, old, new):
    """Replace inside one run if it fits, else flatten the paragraph."""
    for r in p.runs:
        if old in r.text:
            r.text = r.text.replace(old, new, 1); return True
    j = ptext(p)
    if old in j and p.runs:
        p.runs[0].text = j.replace(old, new, 1)
        for r in p.runs[1:]: r.text = ""
        return True
    return False

# the sentences and risk-table cells no register entry covers
pn = 0
for _old, _new in PR.PAIRS:
    for _w, _si, _p in PARAS:
        if _old in ptext(_p) and replace_in(_p, _old, _new): pn += 1
# whole-paragraph replacements, matched on the text the paragraph holds now
pg = 0; pgmiss = []
for _old, _new in PR.PARAGRAPHS:
    norm = " ".join(_old.split())
    found = False
    for _w, _si, _p in PARAS:
        if " ".join(ptext(_p).split()).find(norm) >= 0:
            j = ptext(_p).replace(_old, _new) if _old in ptext(_p) else None
            if j is None:
                j = " ".join(ptext(_p).split()).replace(norm, _new)
            _p.runs[0].text = j
            for _r in _p.runs[1:]: _r.text = ""
            pg += 1; found = True; break
    if not found: pgmiss.append(norm[:70])
print(f"prose pairs applied in {pn} places; {pg} of {len(PR.PARAGRAPHS)} paragraphs rewritten")
for m in pgmiss: print("   PARAGRAPH NOT FOUND  " + m)
wn = 0; wmiss = []
for _anchor, _full in PR.WHOLE:
    hit = False
    for _w, _si, _p in PARAS:
        t = ptext(_p)
        if t.strip().startswith(_anchor):
            _p.runs[0].text = _full
            for _r in _p.runs[1:]: _r.text = ""
            wn += 1; hit = True; break
    if not hit: wmiss.append(_anchor)
# the sources-and-uses table in both documents
su = 0
for _w, _si, _p in ALL_PARAS:
    pass
def fix_su(tbl, getcells):
    n = 0
    for row in getcells(tbl):
        lab = row[0].text.strip()
        if lab in PR.SOURCES_USES:
            TB.setcell(row[1], PR.SOURCES_USES[lab]); n += 1
    return n
for s_ in prs.slides:
    for sh in s_.shapes:
        if sh.has_table and [c.text.strip() for c in list(sh.table.rows)[0].cells][:1] == ["Uses"]:
            su += fix_su(sh.table, lambda t: [list(r.cells) for r in list(t.rows)])
for t in doc.tables:
    if [c.text.strip() for c in list(t.rows)[0].cells][:1] == ["Uses"]:
        su += fix_su(t, lambda t_: [list(r.cells) for r in list(t_.rows)])
bc = 0
for t in doc.tables:
    if [c.text.strip() for c in list(t.rows)[0].cells][:2] == ["Cycles per year", "Discharged"]:
        hdr = PR.BESS_TABLE["header"]; rws = PR.BESS_TABLE["rows"]
        for ci, h in enumerate(hdr): TB.setcell(list(t.rows)[0].cells[ci], h)
        for ri, row in enumerate(list(t.rows)[1:]):
            if ri >= len(rws): break
            for ci, v in enumerate(rws[ri]): TB.setcell(row.cells[ci], v)
            bc += 1
        own(t)
print(f"{bc} rows of the BESS host table rebuilt")
print(f"{wn} of {len(PR.WHOLE)} whole paragraphs replaced; {su} sources-and-uses cells")
for m in wmiss: print("   ANCHOR NOT FOUND  " + m)

BOUND = r"(?<![0-9.,])%s(?![0-9])"
done, ambig, missing, dup, ctx, unchanged = [], [], [], [], [], 0
for e in REG:
    if e["same"]: unchanged += 1; continue
    if e["lab"] in TB.CONSUMED or e["lab"] in PR.CONSUMED: continue
    u  = unitof(e["lab"], e["doc"]); dp = dpof(e["doc"])
    # The register's source column names where a figure was first noticed, not
    # everywhere it is printed. Search both documents and show the context.
    want_deck = want_plan = True
    olds = forms(e["doc"], u, dp)
    hit = False
    for old in olds:
        new = None
        if   old.endswith("%"): new = f"{e['mdl']*100:.{len(old.split('.')[1])-1 if '.' in old else 0}f}%"
        elif old.endswith("x"): new = f"{e['mdl']:.{len(old.split('.')[1])-1 if '.' in old else 0}f}x"
        else:
            d = len(old.split(".")[1]) if "." in old else 0
            new = f"{e['mdl']:,.{d}f}" if "," in old else f"{e['mdl']:.{d}f}"
        pat = re.compile(BOUND % re.escape(old))
        cands = [(w, si, p) for (w, si, p) in PARAS if pat.search(ptext(p))]
        if not cands: continue
        n = 0
        for w, si, p in cands:
            before = ptext(p)
            if new == old: continue        # already correct; replacing would not terminate
            guard = 0
            while pat.search(ptext(p)) and guard < 12:
                if not replace_in(p, old, new): break
                n += 1; guard += 1
            m = pat.search(before)
            if m is None: continue
            ctx.append((e["lab"], w, old, new,
                        before[max(0, m.start()-60):m.start()+len(old)+60].replace("\n"," ")))
        done.append((e["lab"], old, new, n, len(cands)))
        if n > 1: ambig.append((e["lab"], old, new, n))
        hit = True; break
    if not hit:
        news = forms(e["mdl"], u, dp)
        already = False
        for nw in news:
            pat = re.compile(BOUND % re.escape(nw))
            if any(pat.search(ptext(p)) for (w, si, p) in ALL_PARAS):
                already = True; break
        if already: dup.append(e["lab"])
        else: missing.append((e["lab"], e["doc"], e["mdl"], e["src"], olds[0]))

prs.save(DOUT); doc.save(POUT)
print(f"\nregister {len(REG)}  unchanged {unchanged}  "
      f"in tables {len(TB.CONSUMED)}  restated {len(done)}  "
      f"already correct via a duplicate entry {len(dup)}  not located {len(missing)}")
if ambig:
    print(f"\n{len(ambig)} figure(s) matched in more than one place, all replaced:")
    for lab, o, n, c in ambig[:25]: print(f"   {lab}: {o} -> {n}  ({c} places)")
# A pair written against the restated text cannot match before the
# value-matching pass has run, and one written against the original cannot
# match after. Both are idempotent, so apply them on both sides.
pn2 = 0
for _old, _new in PR.PAIRS:
    for _w, _si, _p in PARAS:
        if _old in ptext(_p) and replace_in(_p, _old, _new): pn2 += 1
print(f"prose pairs re-applied in {pn2} further places")

with open("/tmp/restate_context.txt","w") as fh:
    for lab, w, o, n, c in ctx:
        fh.write(f"[{w}] {lab}\n    {o} -> {n}\n    ...{c}...\n\n")
print(f"\ncontext for every replacement written to /tmp/restate_context.txt "
      f"({len(ctx)} passages)")
if missing:
    print(f"\n{len(missing)} figure(s) could not be located as printed:")
    for lab, d, m, src, f0 in missing[:40]:
        print(f"   {lab}: looked for {f0} ({src}); model now {m:,.4f}")
