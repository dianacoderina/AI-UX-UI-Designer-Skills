# Synthesis Methods: From Observations to Design Bets

*Part of [competitor-design-research](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this during **Step 4 (Synthesize)** and **Step 5 (Design bets)**. A teardown that ends in a list of observations is a mood board with extra steps. Synthesis is where observations become a point of view.

The ladder this file walks you up:

```text
Capture  ->  Observation  ->  Pattern  ->  Insight  ->  Opportunity  ->  Design bet
(file)       (one brand)      (n of N)     (so what)    (where to act)   (what we will do)
```

---

## Contents

1. [Writing good observations](#1-writing-good-observations)
2. [Affinity clustering](#2-affinity-clustering)
3. [Pattern frequency table](#3-pattern-frequency-table)
4. [Table stakes, differentiators, blind spots](#4-table-stakes-differentiators-blind-spots)
5. [Positioning map (2x2)](#5-positioning-map-2x2)
6. [From pattern to insight](#6-from-pattern-to-insight)
7. [Opportunity scoring](#7-opportunity-scoring)
8. [The Design Bet format](#8-the-design-bet-format)
9. [Honesty rules for synthesis](#9-honesty-rules-for-synthesis)

---

## 1. Writing good observations

One observation = one brand, one fact, one capture.

| Weak | Strong |
| :--- | :--- |
| "Glazehouse PDP is cluttered." | "Glazehouse: glaze swatches start 1.5 screens below the fold at 375 (`pdp-variant-375.png`)." |
| "Nice trust stuff." | "Northbeam: free-shipping threshold in the header bar on every page, including PDP (`home-hero-375.png`)." |
| "Search is bad." | "Mossware: query `mugg` returns zero results, no suggestions (`search-typo-375.png`)." |

Format each as a single line so it can be clustered:

```text
[Brand] [flow] [width]: [what is true] (capture-file)
```

## 2. Affinity clustering

1. Put every observation on its own line in `research/observations.md`.
2. Group lines that describe the **same user problem** (not the same UI element). "Swatches below fold" and "no care info on PDP" both belong to *"buyer cannot answer their deciding question on the first screen"*.
3. Name each cluster as a user-side sentence, starting with the buyer: *"Buyers can't tell if it is dishwasher safe before adding to cart."*
4. Clusters with one brand only are **anecdotes**: keep them, but do not build a bet on them alone.
5. Aim for 5–9 clusters. Fewer means you grouped too broadly; more means you grouped by widget.

## 3. Pattern frequency table

Count how many brands in the set do each thing. This is the backbone of every claim you make in the final doc.

| Pattern | Glazehouse | Mossware | Kiln & Co | Northbeam | Count |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Free-shipping threshold visible before cart | - | - | - | Y | 1 of 4 |
| Variant selector above fold at 375 | - | Y | Y | Y | 3 of 4 |
| Care / material specs on PDP | Y | Y | - | Y | 3 of 4 |
| Photo reviews | - | - | - | - | 0 of 4 |

Rules:

- Always write **"n of N"**, never a percentage for sets under 10. "75%" of four brands is three brands wearing a lab coat.
- Note the denominator honestly. If one brand had no search, the search row is "n of 3".
- Mark aspirational and out-of-category brands separately if they skew a count.

## 4. Table stakes, differentiators, blind spots

Sort every pattern into one bucket:

| Bucket | Rule of thumb | What to do with it |
| :--- | :--- | :--- |
| **Table stakes** | Most of the direct set does it, and does it well (lens scores mostly 4+). | Match it. Do not spend your differentiation budget here. |
| **Differentiators** | One or two brands do it distinctly well; others don't. | Decide: adopt, adapt, or deliberately avoid. |
| **Shared blind spots** | Nobody does it well (best lens score 3 or below), yet buyers need it. | Prime territory for a design bet. |
| **Noise** | Common, but no evidence it helps the buyer's decision. | Ignore, and say so. |

`scripts/teardown_matrix.py` flags candidate blind spots (best score at or below 3) and table stakes (every brand 4+) from your scores CSV. Treat its output as a prompt for judgment, not a verdict.

## 5. Positioning map (2x2)

A 2x2 shows where the set clusters and where there is room. Choose axes **per category**, from attributes buyers actually trade off. Never use "good vs bad" as an axis.

| Category | Useful axes (pick two) |
| :--- | :--- |
| Handmade / craft goods | Artisanal story vs product-first · Curated range vs broad catalogue |
| Skincare / wellness DTC | Clinical vs sensory · Routine-led vs product-led |
| Fashion & apparel | Editorial vs utilitarian · Trend vs timeless |
| Home & furniture | Inspiration-led vs spec-led · Room-based vs category-based IA |
| Food & drink | Ritual vs convenience · Subscription vs one-off |
| SaaS tools | Self-serve vs sales-led · Opinionated vs flexible |

Render it as a simple text grid in the doc so it survives any markdown viewer:

```text
                    Product-first
                          |
          Mossware        |        Northbeam (asp.)
                          |
 Broad range -------------+------------- Curated range
                          |
          Glazehouse      |        Kiln & Co
                          |        [ open: curated + practical? ]
                    Story-first
```

Place brands from evidence in the matrix, and mark the empty quadrant as a **question**, not a conclusion. An empty quadrant can mean opportunity or a place nobody wants to be.

## 6. From pattern to insight

An insight is a pattern plus a "so what" for **this** project.

```text
Pattern:  3 of 4 direct competitors bury care and material info below reviews.
Insight:  Buyers of functional ceramics must leave the decision moment to answer
          "can I use this every day?"; the category treats practicality as an
          afterthought to beauty.
So what:  A store that answers practicality on the first screen competes on a
          dimension nobody in the set currently owns.
```

Test each insight: *would a sharp colleague say "obviously" or "huh, true"?* "Obviously" is a table stake. "Huh, true" is an insight.

## 7. Opportunity scoring

Score each candidate opportunity 1–5 on three axes, then rank.

| Axis | 1 | 3 | 5 |
| :--- | :--- | :--- | :--- |
| **Impact** | Cosmetic; unlikely to change a decision. | Removes real friction in a key flow. | Changes whether buyers can decide at all. |
| **Confidence** | One brand, one capture. | Pattern across most of the set. | Pattern across set + supporting signal from the user's own data or customer feedback. |
| **Effort** (inverted: 5 = easy) | New system or new content production. | New component, existing content. | Reorder, relabel, or restyle existing elements. |

```text
Priority = Impact x Confidence x Effort   (range 1-125)
```

Use the number to **order a conversation**, not to end one. Two opportunities 10 points apart are a tie.

Template:

| # | Opportunity | Impact | Confidence | Effort | Priority | Evidence |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| O1 | Answer "everyday use?" above the fold on PDP | 4 | 4 | 4 | 64 | Pattern table row 3; `pdp-*-375.png` |
| O2 | Photo reviews | 3 | 2 | 2 | 12 | 0 of 4 do it; no customer-photo supply yet |

## 8. The Design Bet format

Pick **three** bets from the top of the opportunity list. Three forces choice; ten is a backlog.

```markdown
### Bet 1: [Short imperative name]

| | |
| :--- | :--- |
| **Bet** | What we will do, in one sentence, specific enough to sketch. |
| **Evidence** | n of N pattern + lens scores + capture filenames. |
| **Hypothesis** | We believe [change] for [audience] will [outcome] because [insight]. |
| **How we'd measure** | The signal that would prove or disprove it (metric, test, or qualitative check). |
| **Risk** | What could make this wrong, and what we give up. |
| **Smallest test** | The cheapest version that would teach us something in under two weeks. |
| **Type** | Match / Adapt / Leapfrog / Avoid |
```

Bet types:

| Type | Meaning |
| :--- | :--- |
| **Match** | Close a table-stakes gap. Necessary, rarely exciting. Use at most one bet slot for this. |
| **Adapt** | Take a differentiator's *principle* and express it in your own system. |
| **Leapfrog** | Own a shared blind spot. |
| **Avoid** | Deliberately do not copy a common pattern, with a reason. |

Good bets are specific, evidenced, falsifiable, and owned by **principle**, not by copied pixels.

| Bad bet | Why | Better |
| :--- | :--- | :--- |
| "Make the PDP better." | Not sketchable. | "Put a 3-icon 'everyday use' strip (dishwasher, microwave, oven) directly under price on the PDP." |
| "Copy Northbeam's header." | Copies pixels, not principle. | "Show the free-shipping threshold before the cart, in our own type and tone." |
| "Increase conversion by 20%." | Invented outcome. | "Measure add-to-cart rate on PDPs before/after; also watch pre-purchase care questions to support." |

## 9. Honesty rules for synthesis

- **No invented numbers.** Every count comes from your pattern table. Never cite industry statistics unless the user supplied the source.
- **Claims, not facts.** Competitors' own statements (awards, "10,000 happy customers") are recorded as *claims*.
- **Date everything.** The doc states the capture date range. Sites change weekly.
- **Small-N humility.** Five competitors is a sample of five. Say "in this set", not "in the industry".
- **Separate observation from opinion.** Use "we observed" and "we believe" deliberately.
