---
name: ecommerce-ux-auditor
description: Audits e-commerce storefronts and websites (live URL, codebase, or screenshots) for conversion friction, WCAG 2.2 AA accessibility, mobile ergonomics, Core Web Vitals, honesty and trust, and AI-slop tells. Captures evidence at multiple widths, scores nine dimensions 0-10 against a written rubric, ranks findings P0-P3 with selector or file:line evidence, then fixes and re-verifies with before/after proof only after approval. Works with Shopify, WooCommerce, and headless (Next.js, Hydrogen) stores. Use when someone says "audit my store", "review my product page", "why isn't my Shopify store converting", "check my site for accessibility", "is this ready to launch", "UX review of my cart / checkout", "find what's wrong with my collection page", or "does this look AI-generated".
---

# E-Commerce UX, Accessibility & Anti-Slop Auditor

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Beautiful storefronts still lose people: a sale price nobody can read, a sold-out size that looks available, a cart drawer you cannot close with a keyboard, a cookie bar sitting on top of "Add to bag". This skill audits a store the way a careful studio would — scope first, evidence before opinion, a written rubric instead of vibes — and ends with a short, ranked list of fixes the owner can act on. When the owner says go, it fixes them and proves it with before/after evidence.

## At a glance

| | |
| :--- | :--- |
| **Input** | A live URL, a repository (Shopify theme, WooCommerce theme, Next.js/Hydrogen app), or screenshots — plus page types in scope and device priority. |
| **Output files** | `audit/report.md` (from [templates/audit-report.md](templates/audit-report.md)), `audit/scores.json`, `audit/screens/*.png`, `audit/snippet/*.json`, and after fixes `audit/after/*`. |
| **Time** | Quick pass (home + PDP + cart, 3 widths): about an hour of agent time. Full pre-launch audit (all page types, 8 widths, manual passes): half a day or more. |
| **Gates** | 1. Scope confirmed → 2. Evidence complete → 3. Scores rationalised → 4. Findings ranked → 5. **Report approved + fixes chosen** → 6. **Each fix batch reviewed** → 7. **Sign-off** |

## When to use

- Before launching a new store, theme, or redesign.
- When conversion is down and nobody can say why.
- When a store was built quickly (by an agent, a template, or an app stack) and needs an honest second look.
- When someone needs an accessibility review against WCAG 2.2 AA for a storefront.
- After a redesign, to prove it is better with before/after evidence.

## When NOT to use

| Situation | Use instead |
| :--- | :--- |
| No brand yet — palette, type, and voice are undecided | [`brand-identity-system`](../brand-identity-system/SKILL.md) |
| Building a new store or feature from scratch | [`design-process-pipeline`](../design-process-pipeline/SKILL.md) (it calls this skill at its QA stage) |
| Studying competitors' stores for ideas, not fixing your own | [`competitor-design-research`](../competitor-design-research/SKILL.md) |
| Making an animated short or social video | [`svg-cartoon-director`](../svg-cartoon-director/SKILL.md) |
| A formal legal accessibility conformance report (VPAT/ACR) | A qualified accessibility specialist; this audit is a strong first pass, not a certification. |

---

## Ground rules

1. **Evidence before opinion.** No finding without a location (URL + selector, or `file:line`), a width/state, and a screenshot or snippet reference.
2. **Never invent numbers.** No conversion uplift estimates, no "studies show", no review counts. Core Web Vitals thresholds and WCAG ratios are fine because they are published standards.
3. **Do not touch production.** Audit live sites read-only. Fix only in a local environment, a duplicate theme, or a branch — and only after Gate 5.
4. **No real personal or payment data.** Do not place orders, create accounts, or submit forms on a live store unless the owner asks and it is a test store in test mode.
5. **Signals are not severities.** Script output is a lead to follow, not a finding to paste.
6. **Group by root cause.** One muted-grey token failing contrast in twelve places is one finding.

---

## Phase 1 — Scope

**Goal:** Agree on exactly what is audited, at which widths, against which standard, and what "done" means.

**Steps**

1. Identify the input mode: **live URL**, **codebase**, or **screenshots only** (see [references/evidence-capture.md](references/evidence-capture.md) §7–8).
2. Detect the platform (Shopify, WooCommerce, headless, other) using [references/platform-notes.md](references/platform-notes.md).
3. Ask, in one short batch, only what you cannot infer:
   - Which page types? (Default: home, one collection, one PDP with variants, cart drawer/page, checkout handoff.)
   - Device priority: mostly mobile, mostly desktop, or unknown? (Default: mobile first.)
   - Quick pass (3 widths) or full pre-launch audit (8 widths + manual passes)?
   - Any known problems, recent changes, or areas off limits (hosted checkout, third-party apps)?
   - Is there a local/dev/duplicate-theme environment for fixes later?
4. Pick concrete URLs or routes for each page type — a PDP with multiple variants and at least one sold-out option is ideal.

**Deliverable:** A scope block at the top of `audit/report.md`: store, platform, pages with URLs, widths, mode, standard (WCAG 2.2 AA + Core Web Vitals), out-of-scope list.

> **Gate —** Stop after presenting the scope block. Wait for the owner to confirm or correct it. Do not capture evidence, open DevTools, or read theme files until they reply. If the owner said "just do it", proceed with the defaults above and state them.

## Phase 2 — Evidence capture

**Goal:** Collect everything needed to judge, before judging anything.

**Steps**

1. Create the `audit/` folder layout from [references/evidence-capture.md](references/evidence-capture.md) §1.
2. For each page × width × state in scope: screenshot, then run [`scripts/audit-snippet.js`](scripts/audit-snippet.js) and save the JSON to `audit/snippet/<page>-<width>.json`.
3. Open the interactive states (menu, filters, size guide, cart drawer, popups) and capture them too — most failures hide there.
4. Run the 10-minute keyboard pass and, for full audits, the screen reader spot-check from [references/wcag-22-checklist.md](references/wcag-22-checklist.md).
5. Walk the page checklists in [references/page-checklists.md](references/page-checklists.md) for each page type, ticking only what you saw.
6. Codebase mode: grep with intent (evidence-capture §7) and run the store locally so code findings can be seen rendered.
7. Note performance: lab LCP/CLS from the snippet, and field data from PageSpeed Insights if the store has it.

**Deliverable:** A complete `audit/screens/` and `audit/snippet/` set, ticked checklists, and a raw notes list of candidate issues (not yet ranked).

> **Gate —** Self-check, no owner wait: do not start scoring until every page × width in scope has a screenshot and snippet output, and every interactive state listed in evidence-capture §3 is captured or marked "not available". If something could not be captured (login wall, geo-block, hosted checkout), write it under "Not checked" now.

## Phase 3 — Score

**Goal:** Score nine dimensions 0–10 so two auditors would land within a point of each other.

**Steps**

1. Open [references/scoring-rubric.md](references/scoring-rubric.md). For each dimension, pick the nearest anchor (0 / 3 / 5 / 7 / 10).
2. Apply ceilings: a confirmed P0 in a dimension caps it at 3; two or more P1s cap it at 6.
3. Write one line of rationale per score citing the evidence.
4. Mark a dimension `n/a` only when it genuinely does not apply (no search on a ten-product store), and say why.
5. Fill `audit/scores.json` (copy [templates/scores.example.json](templates/scores.example.json)) and run:

```bash
python3 scripts/scorecard.py audit/scores.json
```

| # | Dimension | Weight | The question it answers |
| :-: | :--- | ---: | :--- |
| 1 | First impression & anti-slop | 5% | Within one screen, do I know what is sold, for whom, and why here? Is anything generic or invented? |
| 2 | Navigation & search | 10% | Can I find a product the way I think about it, including with a typo? |
| 3 | Merchandising (collections / PLP) | 10% | Can I compare and narrow down without friction? |
| 4 | Product detail page | 15% | Can I choose, trust, and add to cart in seconds at 375px? |
| 5 | Cart & checkout | 15% | Can I review, change, and pay with no surprises? |
| 6 | Trust, policies & honesty | 10% | Is every claim real, every fee visible, every policy reachable? |
| 7 | Accessibility (WCAG 2.2 AA) | 15% | Can everyone complete the purchase — keyboard, screen reader, low vision, motor? |
| 8 | Responsive & mobile ergonomics | 10% | Does it work one-handed at 375px and reflow at 320px? |
| 9 | Performance & media | 10% | Is it fast and stable: LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1? |

**Deliverable:** `audit/scores.json` and the scorecard table with rationale.

> **Gate —** Self-check, no owner wait: every score has a rationale line that cites at least one finding or screenshot. Any score without one is either re-examined or marked "provisional".

## Phase 4 — Prioritise

**Goal:** Turn raw notes into a short, ranked list of decisions.

**Steps**

1. Confirm each candidate issue by eye at the stated width. Drop false positives.
2. Merge issues that share a root cause (one token, one component, one app).
3. Assign severity with [references/severity-and-evidence.md](references/severity-and-evidence.md):

| Level | Meaning | Example |
| :-: | :--- | :--- |
| **P0** | Blocks a core task, deceives, or locks a group out | Cart drawer is a keyboard trap; popup hides Add to bag on mobile |
| **P1** | Possible but error-prone; AA failure on a core page | Sale price at 2.95:1; sold-out sizes look selectable; fees appear late |
| **P2** | Friction off the core path; AA failure on a secondary page | Footer icons under 24px; inconsistent card crops |
| **P3** | Polish and taste | Generic icon row; Title Case headings |

4. Size effort: **S** (under an hour, one file), **M** (half a day, one component), **L** (days, cross-cutting, or needs an owner decision).
5. Sort by severity, then effort. Pick the **Top 3 fixes**: most impact for least effort, written so the owner understands them without reading further.
6. For every finding fill the evidence standard: ID, where, width/state, screenshot, observed, expected, impact, criterion, fix, effort, severity.

**Deliverable:** The ranked findings table and Top 3.

> **Gate —** Self-check, no owner wait: every P0 and P1 has a detail block with a concrete fix (code, setting, or owner decision). No finding cites a number you cannot source.

## Phase 5 — Report

**Goal:** Hand the owner a report they can read in five minutes and act on.

**Steps**

1. Fill [templates/audit-report.md](templates/audit-report.md): summary, verdict, scorecard, Top 3, findings, details for P0/P1, what is working, not checked, method.
2. Keep the summary to five sentences. Lead with what blocks sales or people.
3. Include a "What is working" section — owners need to know what not to break.
4. In chat, present: verdict, overall score, Top 3, P0 count, and the path to the full report. Do not paste the whole report into chat.
5. Offer fix options: **(a)** P0s only, **(b)** P0 + P1, **(c)** a hand-picked list, **(d)** report only.

**Deliverable:** `audit/report.md`, `audit/scores.json`, evidence folders.

> **Gate —** Stop. Wait for the owner to choose which findings to fix (a/b/c/d) and to confirm where fixes may be made (local, duplicate theme, branch). Do not edit any file outside `audit/` before this answer. If they choose (d), the audit ends here — skip to Definition of done.

## Phase 6 — Fix

**Goal:** Apply approved fixes at the root cause, smallest change first.

**Steps**

1. Work in the approved environment only. For Shopify, a duplicate or development theme; for code, a branch.
2. Fix in batches: all approved P0s first, then P1s, then the rest. Within a batch, S before M before L.
3. Fix the root (token, component, setting, app config), not each symptom. See the "Where each finding type is usually fixed" table in [references/platform-notes.md](references/platform-notes.md).
4. Prefer native HTML over ARIA patches (a real `<button>`, real radios in a `<fieldset>`).
5. Do not introduce new slop while fixing — no new gradients, icon rows, or invented copy. Copy changes use the owner's words or are flagged for their review.
6. Log each change in the report's Fix log: ID, change, files/settings, before evidence.

**Deliverable:** Code or settings changes plus Fix log rows (status "Fixed — awaiting verification").

> **Gate —** After each batch, stop and show the owner: the diff summary (files and lines changed), any settings changed, and before/after screenshots for that batch. Wait for approval before starting the next batch. Settings that only the owner can change (apps, checkout, shipping) are listed as "owner action" — never change billing, app installs, or store settings without explicit approval.

## Phase 7 — Re-verify

**Goal:** Prove each fix worked and nothing else broke.

**Steps**

1. Re-capture every fixed finding at the **same width and state** into `audit/after/` with the same filenames.
2. Re-run the snippet on the same pages; record count changes (for example, `contrast.failing 14 → 0`).
3. Re-run the keyboard pass on the purchase path.
4. Spot-check one page per width that was not in a fix batch for regressions.
5. Re-score affected dimensions with the same rubric, and fill "Score after fixes".
6. Update statuses: **Verified**, **Partially fixed**, or **Reopened**, and list what remains open with the decision needed.

**Deliverable:** Completed Fix log with before/after pairs, updated scorecard, remaining-open list.

> **Gate —** Stop and present the before/after summary. Wait for the owner's sign-off. The audit is not complete until they confirm, or explicitly defer the remaining items.

---

## Definition of done

- [ ] Scope confirmed by the owner (or defaults stated) and written at the top of the report.
- [ ] Every page × width in scope has a screenshot and snippet output; uncapturable items are under "Not checked".
- [ ] Keyboard pass done on the purchase path; screen reader spot-check done for full audits.
- [ ] Nine dimensions scored with anchored rationale; overall computed with `scorecard.py` (P0 cap applied).
- [ ] Every finding has location, width/state, evidence, impact, fix, effort, and severity.
- [ ] Findings grouped by root cause and sorted severity → effort; Top 3 written for the owner.
- [ ] "What is working" and "Not checked" sections are filled in.
- [ ] No invented statistics, reviews, or uplift claims anywhere in the report.
- [ ] If fixes were approved: each one has a before/after pair at the same width and state, and statuses are updated.
- [ ] Owner has signed off or explicitly deferred remaining items.

## Anti-patterns

| Don't | Do instead |
| :--- | :--- |
| Paste raw snippet or Lighthouse output as findings | Confirm by eye, group by root cause, write it as a decision. |
| Score from the home page alone | Score from the pages and states where people actually buy. |
| "Improve conversion by 20%" | Describe the friction and who it affects. No numbers you cannot source. |
| Fifty findings of equal weight | A ranked list with a Top 3; P3s can be a short bulleted appendix. |
| Fix twelve elements one by one | Fix the token, component, or app setting behind them. |
| Add `aria-label` to a clickable `<div>` | Replace it with a `<button>`. |
| Audit only at 1280px | Mobile first: 375px, then 768 and 1280, then 320 for reflow. |
| Edit the live theme | Duplicate theme, local dev server, or branch — after Gate 5. |
| Treat a hosted checkout as "can't audit" | Audit what reaches it (totals, fees, handoff branding) and list settings for the owner. |
| Call it "fixed" from the code diff | Fixed means re-captured at the same width and state, and seen working. |

---

## Worked example (abbreviated)

**Store:** *Fernway Goods* (fictional) — linen shirts and homewares on a Shopify Dawn-based theme. Owner says most traffic is mobile from Instagram.

**Phase 1 — Scope (agent):**

> Scope: home, `/collections/shirts`, `/products/linen-camp-shirt` (6 sizes, XS sold out), cart drawer, checkout handoff. Widths 375 / 768 / 1280 plus 320 reflow. Mobile first. Live URL read-only; fixes later in a duplicate theme. Hosted checkout beyond the first screen is out of scope. Confirm?

Owner: "Yes, go."

**Phase 2 — Evidence highlights:** snippet on PDP at 375px reports `contrast.failing.count: 9` (all `#e07a5f` sale and badge text), `names.unnamed.count: 3` (cart drawer close, quantity minus and plus), `overlays` shows a bottom-anchored newsletter bar covering 38% of the viewport. Keyboard pass: focus leaves the open cart drawer and lands behind it.

**Phase 3–4 — Scorecard excerpt and Top 3:**

| Dimension | Score | Rationale |
| :--- | :-: | :--- |
| PDP | 5 | Clear gallery and price; XS looks selectable then errors (F-04). |
| Cart & checkout | 3 | Drawer not keyboard-operable, capped by P0 (F-01). |
| Trust & honesty | 3 | "Sale ends in 09:59" timer resets on reload (F-02). |
| Accessibility | 4 | Unnamed drawer buttons, sale-price contrast 2.95:1 (F-01, F-03). |
| **Overall** | **4.8** | Weighted across all nine. Verdict: Not ready (open P0). |

1. **F-01 · P0 · S** — Cart drawer: name the three icon buttons, trap focus, close on Esc, return focus. (`snippets/cart-drawer.liquid`, `assets/cart-drawer.js`)
2. **F-02 · P1 · S** — Remove the resetting countdown app embed, or replace it with the real sale end date.
3. **F-03 · P1 · S** — Darken the sale colour token to pass 4.5:1 on white; fixes nine instances at once.

**Phase 5 — Gate:** owner picks option (b), P0 + P1, in a duplicate theme.

**Phase 6–7 — Fix log excerpt:**

| ID | Change | Before → After | Status |
| :-- | :--- | :--- | :-: |
| F-01 | Added `aria-label`s from `locales/en.default.json`, focus trap and Esc handler | Snippet `unnamed 3 → 0`; keyboard pass completes checkout handoff | Verified |
| F-03 | Sale token `#e07a5f` → darker value checked with `contrast.py` | `contrast.failing 9 → 0` at 375 and 1280 | Verified |
| F-02 | Countdown app embed disabled by owner | Timer gone; no layout shift | Verified |

Score after fixes: Cart & checkout 3 → 7, Accessibility 4 → 6, Trust 3 → 6. Overall recomputed without the P0 cap. Remaining open: F-04 sold-out variant state (M), awaiting the owner's choice between hiding or labelling sold-out sizes.

---

## Pairs well with

**Coderina siblings**

- [`brand-identity-system`](../brand-identity-system/SKILL.md) — when the audit shows the real problem is an undecided palette, type, or voice.
- [`design-process-pipeline`](../design-process-pipeline/SKILL.md) — for rebuilds; this skill is its QA stage.
- [`competitor-design-research`](../competitor-design-research/SKILL.md) — to benchmark PDP and cart patterns against named competitors before redesigning.
- [`svg-cartoon-director`](../svg-cartoon-director/SKILL.md) — for launch content once the store is solid.

**Credited community skills** (see [guides/credits-and-attributions.md](../../guides/credits-and-attributions.md))

- [`gstack`](https://github.com/garrytan/gstack) by Garry Tan — `/design-review` for a second, independent review with before/after screenshots; `/plan-design-review` for 0–10 dimension scoring of plans.
- [Web Design Guidelines](https://github.com/vercel-labs/agent-skills) by Vercel Labs — pre-launch UI detail sweep alongside this audit.
- [Accessibility Auditor & UX Heuristics](https://github.com/richhemsley3/claude-design-skills) by Rich Hemsley — deeper heuristic and accessibility passes.
- [Impeccable](https://github.com/pbakaus/impeccable) by Paul Bakaus and [unslop-anything](https://github.com/erkamyaman/unslop-anything) by Erkam Yaman — when Dimension 1 scores low and the visual language needs a rethink.
- [`emil-design-eng`](https://github.com/emilkowalski/skills) by Emil Kowalski — for fixing drawer, toast, and add-to-cart motion without overdoing it.
- [Hallmark](https://github.com/Nutlope/hallmark) by Together AI — for its multi-width responsive checks and no-invented-metrics discipline.

---

## Reference files

| File | Read it when |
| :--- | :--- |
| [references/evidence-capture.md](references/evidence-capture.md) | Start of Phase 2, and again in Phase 7. Folder layout, widths, states, how to run the snippet in DevTools / Playwright MCP / Chrome DevTools MCP, code-audit greps. |
| [references/page-checklists.md](references/page-checklists.md) | Phase 2, once per page type in scope (home, PLP, search, PDP, cart, checkout, account, confirmation, 404/empty, popups). |
| [references/wcag-22-checklist.md](references/wcag-22-checklist.md) | Phase 2 keyboard/screen reader passes, and whenever a finding needs a WCAG 2.2 SC number. |
| [references/slop-tells.md](references/slop-tells.md) | Scoring Dimensions 1 and 6, and before writing any fix that touches copy or visuals. |
| [references/scoring-rubric.md](references/scoring-rubric.md) | Phase 3. Anchors for 0/3/5/7/10 per dimension, weights, overall-score rules. |
| [references/severity-and-evidence.md](references/severity-and-evidence.md) | Phase 4, or any time a severity feels uncertain. P0–P3 definitions, calibration examples, evidence standard, effort sizing. |
| [references/platform-notes.md](references/platform-notes.md) | Phase 1 to identify the platform; Phase 6 before editing Shopify, WooCommerce, Next.js, or Hydrogen files. |
| [templates/audit-report.md](templates/audit-report.md) | Phase 5 (report) and Phases 6–7 (fix log, before/after). |
| [templates/scores.example.json](templates/scores.example.json) | Phase 3, as the starting point for `audit/scores.json`. |
| [scripts/audit-snippet.js](scripts/audit-snippet.js) | Phase 2 and 7. Paste into the console or pass to a browser tool; returns JSON signals. Read-only. |
| [scripts/scorecard.py](scripts/scorecard.py) | Phase 3 and 7. `python3 scripts/scorecard.py audit/scores.json` → weighted scorecard with P0 cap and Top 3. |
| [scripts/contrast.py](scripts/contrast.py) | Any contrast question. `python3 scripts/contrast.py FG BG` → ratio and AA/AAA pass/fail, alpha composited. |
