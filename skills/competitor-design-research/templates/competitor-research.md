# Competitor Design Research: [Project name]

> Save as `docs/competitor-research.md`. Replace every `[bracket]`. Delete any section you did not run, rather than leaving it empty.
> Method: `competitor-design-research` skill by Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))

| | |
| :--- | :--- |
| **Decision this informs** | [e.g. PDP layout and trust placement for the spring relaunch] |
| **Prepared for** | [Name / team] |
| **Captured** | [YYYY-MM-DD to YYYY-MM-DD] · sites change; re-check before quoting |
| **Method** | [Playwright MCP at 375 + 1440 / user screenshots] · public pages only, no sign-ins, no purchases |
| **Status** | Draft / Approved [date] |

---

## 1. TL;DR

- **Biggest table stake we're missing:** [one line]
- **Biggest shared blind spot:** [one line]
- **Three bets:** [Bet 1 name] · [Bet 2 name] · [Bet 3 name]

## 2. Research question & scope

**Question:** [What decision will this research inform?]

**Success looks like:** [e.g. three bets the team agrees to sketch next week]

| Competitor | Type | Why included | Entry URL |
| :--- | :--- | :--- | :--- |
| [Brand A] | Direct | [same product, same price band] | `[url]` |
| [Brand B] | Direct | | |
| [Brand C] | Indirect | [different product, same job] | |
| [Brand D] | Aspirational | [the experience our customers compare us to] | |
| [Brand E] | Out-of-category analog | [solves the same UX problem elsewhere] | |

**Flows compared:** [home, pdp, cart] · **Device priority:** [mobile first] · **Lenses:** [6 core + Pricing & merchandising]

**Out of scope:** [e.g. checkout beyond the first screen, SEO, pricing strategy]

## 3. Teardown matrix

<!-- Paste output of: python3 scripts/teardown_matrix.py research/scores.csv -->

| Lens | [A] | [B] | [C] | [D] | Avg | Leader |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Positioning & hook | | | | | | |
| Visual system | | | | | | |
| Navigation & IA | | | | | | |
| Core flow friction | | | | | | |
| Trust & proof | | | | | | |
| Delight & motion | | | | | | |

_Scale 1-5 per `references/teardown-lenses.md`. '-' = not observed._

## 4. Flow comparison

| Metric | [A] | [B] | [C] | [D] |
| :--- | :---: | :---: | :---: | :---: |
| Steps to cart (375) | | | | |
| Steps to cart (1440) | | | | |
| Variant selector above fold (375) | | | | |
| Price updates with variant | | | | |
| Shipping/returns visible on PDP | | | | |
| Interruptions on first visit | | | | |

## 5. Brand snapshots

<!-- 3-5 lines each. Observations, not adjectives. Cite capture files. -->

### [Brand A]
- **Hook:** [paraphrased promise; who it speaks to]
- **Does well:** [observation] (`[file]`)
- **Struggles with:** [observation] (`[file]`)
- **Principle worth learning:** [the idea, not the pixels]

## 6. Patterns

| Pattern | [A] | [B] | [C] | [D] | Count |
| :--- | :---: | :---: | :---: | :---: | :---: |
| [pattern] | Y | - | Y | Y | 3 of 4 |

### Table stakes (match these)
- [Pattern] — [n of N] — [what we do today]

### Differentiators (adopt, adapt, or avoid)
- [Pattern] — [who] — [our stance]

### Shared blind spots (room to lead)
- [User-side sentence] — best score [n] — [evidence]

## 7. Positioning map

**Axes:** [X axis: left label vs right label] · [Y axis: top label vs bottom label] — chosen because [buyers trade these off when ...]

```text
                    [Top]
                      |
                      |
 [Left] --------------+-------------- [Right]
                      |
                      |
                   [Bottom]
```

**Open space:** [quadrant] — [opportunity or warning?]

## 8. Insights

1. **[Insight headline]** — [pattern] -> [so what for us]
2. **[Insight headline]** — ...
3. **[Insight headline]** — ...

## 9. Opportunities (ranked)

| # | Opportunity | Impact | Confidence | Effort | Priority | Evidence |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| O1 | | | | | | |
| O2 | | | | | | |
| O3 | | | | | | |

_Priority = Impact x Confidence x Effort (each 1-5; Effort 5 = easiest). Orders the conversation; does not end it._

## 10. Design bets

### Bet 1: [Short imperative name]

| | |
| :--- | :--- |
| **Bet** | |
| **Evidence** | |
| **Hypothesis** | We believe [change] for [audience] will [outcome] because [insight]. |
| **How we'd measure** | |
| **Risk** | |
| **Smallest test** | |
| **Type** | Match / Adapt / Leapfrog / Avoid |

### Bet 2: [Name]

<!-- same table -->

### Bet 3: [Name]

<!-- same table -->

## 11. What we will deliberately not copy

- [Common pattern] — [why it does not fit our brand or buyer]

## 12. Open questions & next steps

- [ ] [Question the research could not answer, and how we'd answer it]
- [ ] Hand bets to [design-process-pipeline / brand-identity-system / ecommerce-ux-auditor]
- [ ] Re-check captures before [date] if this doc is used later

## Appendix: method & ethics

- Public pages only, visited signed out, non-essential cookies declined.
- No forms submitted, no purchases, no account creation on competitor sites.
- Captures kept in `research/captures/` for internal reference only; no competitor assets, copy, or code reused.
- Competitor claims (ratings, awards, customer counts) are reported as claims, not verified facts.
- Capture log: `research/capture-log.md` · Scores: `research/scores.csv`
