---
name: competitor-design-research
description: Runs structured competitor UX and design research, from a scoped research question through ethical capture of public competitor sites, a scored teardown across consistent lenses, pattern synthesis, and three evidence-backed design bets saved to docs/competitor-research.md. Use before designing or redesigning a storefront, landing page, PDP, checkout, or SaaS onboarding, or when the user says things like "research my competitors", "do a competitor teardown", "what are other brands doing", "compare these sites", "turn my inspiration screenshots into something useful", "find gaps in the market", "benchmark our product page", or "what should we do differently". Works with Playwright MCP, Chrome DevTools MCP, or the user's own screenshots.
---

# Competitor Design Research & Synthesis

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Inspiration boards turn into noise without a lens. This skill runs competitor research the way a good studio does: it starts from the decision the research must inform, captures public sites the same way every time, scores every brand against the same anchored lenses, and climbs from observation to pattern to insight to **three design bets** the team can sketch on Monday. You leave with principles worth adopting, gaps worth owning, and a clear list of things you will deliberately not copy.

---

## At a glance

| | |
| :--- | :--- |
| **Input** | A product or store, the decision ahead, and either competitor URLs or the user's screenshots / inspiration links |
| **Output files** | `research/scope.md` · `research/capture-log.md` · `research/captures/<brand>/*.png` · `research/scores.csv` · `research/observations.md` · `docs/competitor-research.md` |
| **Time** | A focused set (3–5 brands, 2–3 flows, 2 widths) fits one working session; add time per extra flow or width |
| **Gates** | 5: scope · capture coverage · scored matrix · synthesis · final bets |

---

## When to use

- Before designing or redesigning a storefront, landing page, PDP, cart, checkout, or SaaS onboarding.
- When the user has a folder of inspiration screenshots and no idea what to do with them.
- When a team argues from taste ("I like what Brand X does") and needs evidence instead.
- When positioning feels crowded and you need to see where the set clusters and where there is room.
- Before a pitch or kickoff, to ground recommendations in what the category actually does.

## When NOT to use

| Situation | Use instead |
| :--- | :--- |
| Auditing **your own** site for UX, a11y, and conversion issues | [`ecommerce-ux-auditor`](../ecommerce-ux-auditor/SKILL.md) |
| Defining positioning, voice, palette, and tokens | [`brand-identity-system`](../brand-identity-system/SKILL.md) (feed it this skill's output) |
| Running the full discovery-to-build studio process | [`design-process-pipeline`](../design-process-pipeline/SKILL.md) (this skill slots into its Discovery stage) |
| Making a short animated story or explainer | [`svg-cartoon-director`](../svg-cartoon-director/SKILL.md) |
| Market sizing, pricing strategy, or SEO keyword research | A market/SEO tool; this skill studies experience, not markets |
| "Make our site look exactly like Brand X" | Decline the cloning; offer a principle-level teardown instead |

---

## Ground rules

These hold for every step. Full detail in [`references/capture-protocol.md`](references/capture-protocol.md).

1. **Public pages only.** Visit signed out. Never log into anyone else's account.
2. **Hard stops.** Never submit payment, personal data, contact, or newsletter forms. Never complete an order. Capture the first checkout or sign-up screen, then stop.
3. **Respect the site.** Follow `robots.txt` and terms of use; no bulk scraping; no bypassing CAPTCHAs, bot checks, or paywalls. Decline non-essential cookies.
4. **Principles, not pixels.** Never reuse competitors' copy, photography, icons, illustrations, or code. Paraphrase; extract the idea.
5. **Date everything.** Every capture and the final doc carry the capture date. Sites change.
6. **No invented numbers.** Counts come from your own pattern table ("3 of 4"). Competitors' ratings and awards are recorded as claims.
7. **Gates are real.** At each gate, stop, show the deliverable, and wait for the user. Do not continue on silence.

---

## The workflow

```text
1 Scope  ->  2 Capture  ->  3 Teardown & score  ->  4 Synthesize  ->  5 Design bets
  [gate]       [gate]          [gate]                 [gate]            [gate]
```

### Step 1 — Frame the question & scope

**Goal:** Agree on what decision this research informs, so you capture the right things and nothing else.

**Steps:**

1. Ask the framing questions, one compact message, and wait:

   | Ask | Why |
   | :--- | :--- |
   | What decision will this research inform, and by when? | Everything else follows from this. "Research competitors" is not a decision. |
   | What are you selling, to whom, at what price band? | Defines who counts as direct. |
   | Which competitors do you already watch, and why? | Their list is data about their anxieties. |
   | Which flows matter most? | Usually 2–3 of: home, collection, search, PDP, cart, checkout handoff, pricing/onboarding, editorial. |
   | Phone or desktop first? | Sets which width gets the deep walkthrough. |
   | Any brands you admire outside your category? | Seeds the aspirational and analog slots. |
   | What would make this research a success? | Becomes the definition of done. |

2. Propose a competitor set of **3–6 brands** using this mix:

   | Slot | Count | Definition |
   | :--- | :---: | :--- |
   | **Direct** | 2–3 | Same product, same customer, similar price band |
   | **Indirect** | 0–1 | Different product, same customer job |
   | **Aspirational** | 1 | The experience your customers silently compare you to |
   | **Out-of-category analog** | 0–1 | Solves the same UX problem in another industry (e.g. a linen brand's swatch picker for a ceramics glaze picker) |

3. Choose lenses: the 6 core lenses always, plus at most 2 extended lenses that match the question (see [`references/teardown-lenses.md`](references/teardown-lenses.md)).
4. Write `research/scope.md`: question, success criteria, set with slot and reason, flows, widths, lenses, out-of-scope, capture method.

**Deliverable:** `research/scope.md`

> **Gate — Scope approval.** Show the scope as one table plus the research question in a single sentence. Ask: "Is this the right question and the right set?" Stop and wait. Do not open a browser until the user approves or edits the scope.

---

### Step 2 — Capture

**Goal:** Collect comparable, dated evidence for every brand, flow, and width in scope.

**Steps:**

1. Read [`references/capture-protocol.md`](references/capture-protocol.md) and pick a capture method:

   | Available | Method |
   | :--- | :--- |
   | Playwright MCP | Scripted walkthroughs at fixed widths, accessibility snapshot + screenshot per step |
   | Chrome DevTools MCP | Same, plus measurement: computed styles, contrast, reduced-motion emulation |
   | Firecrawl MCP | Page structure and copy patterns only; no visual evidence |
   | No browser tools | Send the user the shot list from the protocol and work from their screenshots |

2. Copy [`templates/capture-log.md`](templates/capture-log.md) to `research/capture-log.md`.
3. For each brand, walk each flow using [`references/flow-checklists.md`](references/flow-checklists.md), at **375 and 1440** minimum.
4. Save every screenshot as:

   ```text
   research/captures/<brand-slug>/<flow>-<step>-<state>-<width>.png
   ```

5. Log every capture: action, step count, scroll depth to the key control, one-line observation, file, date.
6. At any hard stop (checkout entry, sign-up form, login wall, bot check), capture what is visible, log `STOP: <reason>`, and move on.

**Deliverable:** `research/capture-log.md` and `research/captures/`

> **Gate — Capture coverage.** Show a coverage grid (brands x flows x widths, marked captured / blocked / not observed) and list every STOP. Ask whether gaps are acceptable or whether the user can supply screenshots for them. Stop and wait before scoring.

---

### Step 3 — Teardown & score

**Goal:** Score every brand on the same lenses with evidence, so comparisons are fair and repeatable.

**Steps:**

1. For each brand and lens, answer the lens questions in [`references/teardown-lenses.md`](references/teardown-lenses.md) from your captures only.
2. Score 1–5 against the anchors. Start at 3; move only with evidence. Leave blank when not observed.
3. Write one row per score to `research/scores.csv`:

   ```csv
   brand,lens,score,note
   Glazehouse,Core flow friction,2,pdp-02-variant-375.png: swatches 1.5 screens below fold
   ```

4. Generate the matrix (Python 3.9+, standard library only):

   ```bash
   python3 scripts/teardown_matrix.py research/scores.csv --notes
   # Include the user's own current site without letting it skew leaders:
   python3 scripts/teardown_matrix.py research/scores.csv --exclude "Our Store"
   ```

5. Add a flow comparison table: steps to cart per width, variant selector above fold, price updates with variant, policies visible on PDP, interruptions.
6. Write a 3–5 line snapshot per brand: hook, does well, struggles with, principle worth learning.

**Deliverable:** `research/scores.csv`, generated matrix, flow comparison, brand snapshots

> **Gate — Matrix review.** Show the matrix, the flow comparison, and any score you are least sure of. Ask: "Do any scores contradict what you know about these brands?" Stop and wait. Adjust scores only with evidence, not preference.

---

### Step 4 — Synthesize

**Goal:** Turn observations into patterns and insights the team can act on. Method detail in [`references/synthesis-methods.md`](references/synthesis-methods.md).

**Steps:**

1. Write one observation per line in `research/observations.md`: `[Brand] [flow] [width]: [what is true] (file)`.
2. Cluster by **user problem**, not by widget. Name each cluster as a buyer-side sentence. Aim for 5–9 clusters.
3. Build the pattern frequency table. Always "n of N", never percentages for small sets.
4. Sort patterns into **table stakes**, **differentiators**, **shared blind spots**, and **noise**. Use the script's blind-spot and table-stakes flags as prompts, then apply judgment.
5. Draw a 2x2 positioning map with axes buyers actually trade off in this category. Mark the open quadrant as a question.
6. Write 3–5 insights: pattern, then "so what" for this project.
7. Score opportunities: Impact x Confidence x Effort (each 1–5; Effort 5 = easiest). Rank.

**Deliverable:** observations, pattern table, buckets, positioning map, insights, ranked opportunities

> **Gate — Synthesis check.** Present the buckets, the map, and the top five opportunities. Ask the user to confirm the insights ring true and to flag anything they know from customers that the captures cannot show. Stop and wait before writing bets.

---

### Step 5 — Design bets & handoff

**Goal:** Commit to three specific, evidenced, testable decisions, and write the final document.

**Steps:**

1. Pick three bets from the top of the opportunity ranking. Use at most one **Match** bet; the rest should be **Adapt**, **Leapfrog**, or **Avoid**.
2. Write each bet in the Design Bet format:

   | Field | Content |
   | :--- | :--- |
   | **Bet** | One sentence, specific enough to sketch |
   | **Evidence** | n of N + lens scores + capture files |
   | **Hypothesis** | We believe [change] for [audience] will [outcome] because [insight] |
   | **How we'd measure** | Signal that proves or disproves it |
   | **Risk** | What could make this wrong; what we give up |
   | **Smallest test** | Cheapest version that teaches us something |
   | **Type** | Match / Adapt / Leapfrog / Avoid |

3. List what you will deliberately **not** copy, and why.
4. Fill [`templates/competitor-research.md`](templates/competitor-research.md) and save to `docs/competitor-research.md`. Delete sections you did not run.
5. Name the next skill: bets about look and voice go to `brand-identity-system`; bets about flows and IA go to `design-process-pipeline`; bets that need verification after build go to `ecommerce-ux-auditor`.

**Deliverable:** `docs/competitor-research.md`

> **Gate — Bet approval.** Present the TL;DR and the three bets. Ask the user to approve, swap, or reword each bet. Stop and wait. Mark the doc `Status: Approved [date]` only after explicit approval.

---

## Definition of done

- [ ] Research question is a decision, written in one sentence, approved by the user
- [ ] Set includes direct brands plus at least one aspirational or analog, each with a reason
- [ ] Every brand captured at 375 and 1440 for every in-scope flow, or the gap is logged
- [ ] Captures follow the naming convention and carry a capture date
- [ ] No forms submitted, no sign-ins, no purchases; every STOP is logged
- [ ] Every score has an evidence note; blanks mean "not observed", not "bad"
- [ ] Pattern claims use "n of N" from the pattern table
- [ ] Table stakes, differentiators, and shared blind spots are each listed
- [ ] Positioning map axes are justified for this category
- [ ] Three design bets, each with evidence, hypothesis, measure, risk, and smallest test
- [ ] "Will not copy" list exists
- [ ] No competitor copy, imagery, or code reused in the deliverable
- [ ] `docs/competitor-research.md` saved and marked approved by the user

---

## Anti-patterns

| Anti-pattern | Why it hurts | Do this instead |
| :--- | :--- | :--- |
| **Screenshot dump** | A folder of pretty pictures informs nothing. | Every capture has a log line and an observation. |
| **Researching without a question** | You capture everything and conclude nothing. | Start from the decision. Gate on it. |
| **Only aspirational brands** | Unicorn benchmarks hide what your actual buyers compare. | 2–3 direct brands minimum. |
| **Copying the leader** | Produces a weaker clone and possible IP trouble. | Extract the principle; express it in your system. |
| **Desktop-only teardown** | Phone-specific friction (buried swatches, unreachable CTAs) is invisible at 1440. | Always capture both baseline widths. |
| **Vibes scoring** | "Feels premium, 5" cannot be defended or repeated. | Anchored rubric plus an evidence note per score. |
| **Percentages on tiny sets** | "80%" of five brands overstates certainty. | Write "4 of 5". |
| **Invented benchmarks** | Made-up conversion stats poison every later decision. | Cite only the user's own data or a source they supply. |
| **Ten bets** | A backlog is not a strategy. | Three bets, ranked, each falsifiable. |
| **Stale research** | Six-month-old captures quoted as current. | Date the doc; re-check before reuse. |
| **Crossing the line** | Logging in, submitting forms, or scraping catalogues. | Public pages, hard stops, ask the user. |

---

## Worked example (abbreviated)

*All brands below are fictional.*

**Project:** Ashbury Clay, a small studio selling handmade stoneware online, is redesigning its product page.

**Step 1 — Scope (approved):**

| | |
| :--- | :--- |
| **Question** | How should the PDP present glaze variants, care info, and trust so phone shoppers can decide without leaving the page? |
| **Set** | Glazehouse (direct) · Mossware (direct) · Kiln & Co (direct) · Northbeam Linen (aspirational, home textiles) |
| **Flows** | Collection -> PDP -> cart · **Device:** phone first · **Lenses:** 6 core |

**Step 2 — Capture (excerpt from log):**

```text
glazehouse/pdp-01-first-screen-375.png   step 3   swatches start 1.5 screens down
glazehouse/pdp-02-variant-selected-375.png step 4 image changes, price does not
kiln-and-co/pdp-03-specs-375.png         step 3   no care or dishwasher info found
northbeam-linen/cart-01-drawer-375.png   step 5   free-shipping threshold bar
STOP: checkout entry, no data entered (all brands)
```

**Step 3 — Matrix (generated by `scripts/teardown_matrix.py` from `templates/scores-template.csv`):**

| Lens | Glazehouse | Mossware | Kiln & Co | Northbeam Linen | Avg | Leader |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Positioning & hook | 4 | 3 | 4 | 5 | 4.0 | Northbeam Linen (5) |
| Visual system | 4 | 3 | 5 | 4 | 4.0 | Kiln & Co (5) |
| Core flow friction | 2 | 4 | 3 | 4 | 3.3 | Mossware, Northbeam Linen (4) |
| Trust & proof | 3 | 3 | 2 | 3 | 2.8 | Glazehouse, Mossware, Northbeam Linen (3) |

Shared blind spots flagged: **Trust & proof**, **Delight & motion**.

**Step 4 — Synthesis:**

- **Table stake:** variant selector above the fold at 375 (3 of 4).
- **Differentiator:** Northbeam shows the free-shipping threshold before the cart (1 of 4).
- **Blind spot:** "Buyers can't tell if a mug is dishwasher safe without scrolling past reviews" (care info missing or buried in 3 of 4 direct brands).

**Step 5 — Bet 1 (of 3):**

| | |
| :--- | :--- |
| **Bet** | Put an "everyday use" strip (dishwasher, microwave, oven, in words and icons) directly under price on the PDP. |
| **Evidence** | Care info absent or buried in 3 of 4; Trust & proof best score 3; `kiln-and-co/pdp-03-specs-375.png` |
| **Hypothesis** | We believe answering practicality on the first screen for phone shoppers will reduce hesitation because the category treats practicality as an afterthought. |
| **How we'd measure** | PDP add-to-cart rate before/after; count of pre-purchase care questions to support. |
| **Risk** | Strip clutters the first screen; must not push swatches down. |
| **Smallest test** | Ship on the three bestselling PDPs for two weeks. |
| **Type** | Leapfrog |

---

## Pairs well with

**Sibling skills (this repo)**

| Skill | How it connects |
| :--- | :--- |
| [`design-process-pipeline`](../design-process-pipeline/SKILL.md) | Run this skill inside Discovery; bets become brief inputs. |
| [`brand-identity-system`](../brand-identity-system/SKILL.md) | Visual-system and voice findings inform positioning and palette, without copying. |
| [`ecommerce-ux-auditor`](../ecommerce-ux-auditor/SKILL.md) | Audit your own build after the bets ship; use the same widths. |
| [`svg-cartoon-director`](../svg-cartoon-director/SKILL.md) | Turn the winning insight into a short explainer for the team or customers. |

**Credited community tools** (see [`guides/ecosystem-55-tools.md`](../../guides/ecosystem-55-tools.md), Team 3 · Research)

| Tool | Use it for | Link |
| :--- | :--- | :--- |
| **Playwright MCP** (Microsoft) | Repeatable walkthroughs, screenshots, accessibility snapshots | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) |
| **Chrome DevTools MCP** (Chrome DevTools team) | Device emulation, computed styles, contrast, reduced-motion checks | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| **Firecrawl MCP** | Clean markdown of a few public pages for structure and copy patterns (needs API key) | [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) |
| **Exa MCP** | Finding competitors and analogs you have not heard of | [exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server) |
| **gstack** (Garry Tan) | `/plan-design-review` to pressure-test your bets before build | [garrytan/gstack](https://github.com/garrytan/gstack) |
| **Impeccable** (Paul Bakaus) | Naming AI-slop tells you spot in competitor visual systems | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |

---

## Reference files

| File | Read it when |
| :--- | :--- |
| [`references/capture-protocol.md`](references/capture-protocol.md) | Before Step 2, and whenever you switch capture method. Ethics line, folder layout, naming, widths, tool-specific capture steps, user shot list. |
| [`references/flow-checklists.md`](references/flow-checklists.md) | During Step 2, once per flow in scope. What to capture, count, and notice for home, collection, search, PDP, cart, checkout handoff, SaaS onboarding, editorial. |
| [`references/teardown-lenses.md`](references/teardown-lenses.md) | In Step 1 (to choose extended lenses) and throughout Step 3. Questions and 1–5 anchors for 10 lenses; exact lens names for the CSV. |
| [`references/synthesis-methods.md`](references/synthesis-methods.md) | Steps 4 and 5. Clustering, pattern tables, buckets, 2x2 axes by category, opportunity scoring, Design Bet format, honesty rules. |
| [`templates/capture-log.md`](templates/capture-log.md) | Start of Step 2. Copy to `research/capture-log.md`. |
| [`templates/scores-template.csv`](templates/scores-template.csv) | Start of Step 3. Example of the CSV shape (fictional brands); replace rows with your own. |
| [`templates/competitor-research.md`](templates/competitor-research.md) | Step 5. Skeleton for `docs/competitor-research.md`. |
| [`scripts/teardown_matrix.py`](scripts/teardown_matrix.py) | Step 3 and 4. `python3 scripts/teardown_matrix.py --help`. Builds the matrix, per-lens averages, leaders, shared blind spots, table stakes. Stdlib only. |
