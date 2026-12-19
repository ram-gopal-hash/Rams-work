---
name: financial-research
description: "Apply institutional-grade financial research frameworks to equity analysis and investor writing for Green2Green. Use this skill whenever the user needs help with: writing value investor research articles, analysing stocks using DCF or expectations-based methods, assessing competitive moats and ROIC sustainability, reverse-engineering price-implied expectations, base rate analysis for business performance, capital allocation quality assessment, building an investment thesis, or producing credible peer-quality research for a value investing audience. Also trigger for: 'research article', 'investment thesis', 'moat analysis', 'ROIC', 'expectations investing', 'value investor writeup', 'stock analysis'. The full Mauboussin framework library is bundled at references/financial_research_reference.md."
---

# Financial Research Skill — Green2Green

## Purpose

This skill guides the creation of institutional-quality financial research articles aimed at a serious value investing audience. The goal is to establish credibility through analytical rigour, not volume — think Measuring the Moat depth, not sell-side summary.

## Core Reference

All analytical frameworks are drawn from `references/financial_research_reference.md` (bundled with this skill) — a comprehensive Mauboussin-based reference covering 12 frameworks including Expectations Investing, Moat analysis, ROIC, base rates, capital allocation, and more. Load that file when executing any research task.

---

## Article Quality Standard

### The Bar
- Primary audience: experienced value investors who will spot lazy analysis immediately
- Style: direct, evidence-based, no hedging without a reason
- Structure: thesis-driven, not descriptive
- Tone: confident but intellectually honest — acknowledge what you don't know
- Length: as long as the argument requires; no padding

### What Separates Good from Generic
| Generic | Credible |
|---------|----------|
| "The company has strong competitive advantages" | "ROIC has exceeded WACC by 800+ bps for 8 consecutive years — the question is how long that persists" |
| "Management is experienced" | "Capital allocation track record: 3 acquisitions, 2 write-downs — organic reinvestment has been the value driver" |
| "Valuation looks attractive" | "At current price, the market implies 4% revenue growth and 12% margins — both below the 5-year average" |
| "There are risks to the thesis" | "The base rate for companies sustaining >25% ROIC beyond year 10 is 17% — that's the real risk" |

---

## Research Process

### Step 1: Anchor the Thesis
Before any modelling, state in one sentence:
> "The market is wrong about [X] because [Y], and the evidence for [Z] is [A]."

If you can't write that sentence, you don't have a thesis yet.

### Step 2: Read Price-Implied Expectations (PIE)
- Reverse-engineer current stock price into implied: revenue growth, margins, reinvestment rate
- State explicitly: "At ₹[X], the market is pricing in [Y]% growth and [Z]% margins"
- This is your benchmark — the article argues whether those expectations are too high, too low, or mispriced on the wrong variable

### Step 3: Moat Assessment
Using the framework from `references/financial_research_reference.md`:
- Identify the moat source (cost advantage, switching costs, network effects, intangibles, efficient scale)
- Test for ROIC sustainability — what is the competitive force most likely to erode it?
- Use base rates: what % of companies with this ROIC profile sustain it for 10 years?
- State a view on fade rate (how fast ROIC converges to WACC)

### Step 4: Capital Allocation Quality
- How does management deploy incremental capital? (Reinvest, M&A, return to shareholders)
- What is the track record on each?
- Does the incentive structure align management with long-term value creation?

### Step 5: Scenario Analysis
Build three scenarios, not one:
- Base: management guidance or consensus
- Bull: best-case on the key disputed variable
- Bear: what happens if the moat erodes faster than expected
- State probability weights — force yourself to commit

### Step 6: Write the Article
Structure:
1. **Opening hook**: the specific mispricing or overlooked insight (1 paragraph)
2. **Business overview**: only what's necessary to understand the thesis (not a Wikipedia summary)
3. **Moat analysis**: the core analytical section — what creates value and why it persists or doesn't
4. **Financial analysis**: ROIC, margins, capital allocation — with historical data
5. **Valuation**: PIE framework — what the price implies vs what you believe
6. **Risks**: honest treatment of the bear case, with your counter-argument
7. **Conclusion**: restate the thesis, state your conviction level

---

## Writing Style Rules

- Use the **humanizer** skill when drafting prose, followed by the **anti-ai-writing** skill — no AI tells, no filler, confident voice
- Avoid: "It is worth noting that...", "Importantly...", "In conclusion...", "It is clear that..."
- Use specific numbers always — "ROIC of 22%" not "high returns on capital"
- Name the competitive force threatening the moat — don't hide behind "competitive pressures"
- If using a base rate, cite the source (Mauboussin's Base Rate Book is the reference)
- Short paragraphs. No padding. Every sentence earns its place.

---

## Key Frameworks (Quick Reference)

Load `references/financial_research_reference.md` for full detail. Summary:

| Framework | Use When |
|-----------|----------|
| Expectations Investing | Anchoring valuation to price-implied assumptions |
| Base Rate Analysis | Calibrating how sustainable current performance is |
| Moat Assessment | Evaluating competitive advantage sources and durability |
| ROIC Framework | Measuring true economic value creation |
| Capital Allocation | Assessing management quality beyond operations |
| Scenario Analysis | Structuring bull/bear/base cases with probabilities |

---

## Output Standards

- Every article should be submittable directly to a peer investing community — not a draft
- Include a one-paragraph "thesis summary" at the top for readers who want the bottom line first
- Financial data tables should be clearly labelled with sources
- Assumptions in models must be stated explicitly — never buried
- Disclaimer: research is for informational purposes only, not investment advice
