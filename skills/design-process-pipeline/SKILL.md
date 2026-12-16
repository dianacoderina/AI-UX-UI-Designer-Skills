---
name: design-process-pipeline
description: Runs a gated, studio-style 7-stage design process that takes a vague idea to a reviewed, production-quality frontend - Discovery Grill, Design Brief, Information Architecture, Design Tokens, Brief to Tasks, Intentional Build, and Autonomous QA. Writes each stage to docs/*.md, stops for approval at every gate, and can resume mid-way by reading pipeline state. Offers Full, Sprint (single page or component), and Rescue (existing messy UI) modes. Use when someone says "build me a site/app/storefront properly", "design this before you code it", "take this from idea to UI", "grill me on requirements", "plan the IA", "break the brief into tasks", "redesign this messy page", "where are we in the design process", or wants a real product, dashboard, or e-commerce experience instead of prompt-and-pray output.
---

# Design Process Pipeline

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com)). Adapted from Julian Oczkowski's [designer-skills](https://github.com/julianoczkowski/designer-skills) 7-step product design process, with the discovery stage built on Matt Pocock's [`grill-me`](https://github.com/mattpocock/skills) concept. Full credits in [guides/credits-and-attributions.md](../../guides/credits-and-attributions.md).*

"Prompt and pray" is fast and forgettable. This pipeline runs the way a good studio does: interrogate the problem, write it down, structure it, systematize it, plan it, build it, then judge it with fresh eyes. Every stage leaves a file in `docs/`, every file ends at a gate, and nothing downstream starts until the person who owns the project says yes. The result is a frontend where every layout, token, and interaction can answer the question *"why is this here?"*

---

## At a glance

| | |
| :--- | :--- |
| **Input** | A vague idea, a brief, a repo, or an existing UI that needs rescuing |
| **Output files** | `docs/decision-log.md`, `docs/design-brief.md`, `docs/information-architecture.md`, `styles/tokens.css` (+ `docs/brand-identity.md` or `docs/design-tokens.md`), `docs/tasks.md`, the built UI, `docs/qa-report.md` |
| **Time** | Full: several working sessions. Sprint: one session. Rescue: one audit session, then Full or Sprint pacing |
| **Gates** | One per stage (7 in Full), plus two build checkpoints. The agent never self-approves |

### Stage map

| # | Stage | Question it answers | Artifact | Gate |
| :- | :--- | :--- | :--- | :--- |
| 1 | Discovery Grill | What problem, for whom, and how do we know it worked? | `docs/decision-log.md` | Decisions confirmed |
| 2 | Design Brief | What are we making, how should it feel, what are we *not* making? | `docs/design-brief.md` | Brief approved |
| 3 | Information Architecture | Where does everything live and in what order? | `docs/information-architecture.md` | IA approved |
| 4 | Design Tokens | What is the visual system, in code? | `styles/tokens.css` + token doc | Tokens approved |
| 5 | Brief to Tasks | In what order do we build, and what does done mean? | `docs/tasks.md` | Plan approved |
| 6 | Intentional Build | Does the code honor the brief, IA, and tokens? | Source code, ticked `docs/tasks.md` | Checkpoints after Foundation and Core flows |
| 7 | Autonomous QA | Does it actually work, at every width, for every input method? | `docs/qa-report.md` | Sign-off |

---

## When to use

- Building a new site, storefront, landing page, dashboard, or app flow that needs to be *good*, not just present.
- A stakeholder has a vague idea ("a shop for my candles") and you need to turn it into decisions before code.
- An existing UI has drifted into inconsistency and needs a structured rescue (use **Rescue mode**).
- A single page or component needs the same discipline in a compressed form (use **Sprint mode**).
- Someone asks "where are we?" on a project already using this pipeline (run the resume protocol below).

## When NOT to use

| Situation | Use instead |
| :--- | :--- |
| You only need positioning, voice, palette, type, and tokens | [`brand-identity-system`](../brand-identity-system/SKILL.md) (this pipeline calls it at Stage 4) |
| You need an audit of a live store, not a build | [`ecommerce-ux-auditor`](../ecommerce-ux-auditor/SKILL.md) |
| You need to study competitors or a pile of inspiration screenshots | [`competitor-design-research`](../competitor-design-research/SKILL.md) (feed its output into Stage 2) |
| You need an animated vertical SVG story | [`svg-cartoon-director`](../svg-cartoon-director/SKILL.md) |
| A one-line fix (typo, color swap, padding tweak) | Just make the fix. A pipeline for a padding change is theatre |

---

## Operating rules

1. **One stage at a time.** Finish the artifact, present it, stop at the gate.
2. **Write it down.** If a decision is not in `docs/`, it was not made. Log every decision in `docs/decision-log.md`.
3. **Inspect before inventing.** Read the repo (framework, components, existing styles, routes) before proposing anything.
4. **Recommend, don't interrogate.** Every question you ask comes with a recommended default the person can accept with one word.
5. **Never invent proof.** No fake reviews, ratings, customer counts, logos, testimonials, or statistics. Use clearly marked placeholders (`[REVIEW QUOTE - client to supply]`).
6. **Approval is explicit.** "Looks good", "approved", "yes, go" count. Silence, a change of subject, or "hmm" do not.
7. **Changes flow upstream.** If Stage 6 reveals the IA is wrong, pause, update `docs/information-architecture.md`, log it, re-confirm, then continue.

---

## Modes

Pick the mode at the start and record it in the status block of `docs/tasks.md` (and the top of `docs/design-brief.md`).

| Mode | Use when | Stages run | Artifacts |
| :--- | :--- | :--- | :--- |
| **Full** | New product, storefront, multi-page site, or anything with more than one primary flow | 1 → 2 → 3 → 4 → 5 → 6 → 7 | All seven |
| **Sprint** | One page or one component inside a project that already has tokens and conventions | 1+2 merged (a 5-question grill feeding a one-page sprint brief that includes a short IA section), 4 only if new tokens are needed, then 5 → 6 → 7 | `design-brief.md`, `tasks.md`, `qa-report.md` (decision log optional) |
| **Rescue** | Existing UI that is inconsistent, inaccessible, or underperforming | 0 Audit first, then backfill 2 (intent), 3 (as-is vs to-be), 4 (extract existing values into tokens), then 5 → 6 → 7 against the baseline | `docs/audit.md` + all Full artifacts |

**Choosing:** if you cannot name the single page or component, it is not a Sprint. If there is already shipped UI the person is unhappy with, it is a Rescue. Otherwise, Full. State your choice and the reason in one line, and let the person override it.

**Rescue, Stage 0 (Audit):** run the protocol in [references/qa-review-protocol.md](references/qa-review-protocol.md) against the current UI (or invoke [`ecommerce-ux-auditor`](../ecommerce-ux-auditor/SKILL.md) for storefronts) and write `docs/audit.md` with screenshots, a hardcoded-value inventory (colors, font sizes, spacing values found in the code), and P0/P1/P2 findings.

> **Gate —** Present the audit summary (top findings, hardcoded-value count, recommended next mode for the rebuild). Stop. Do not backfill the brief or touch code until `docs/audit.md` is `Status: Approved`.

---

## Pipeline state and resuming

The pipeline is resumable because state lives in files, not in conversation memory.

**Approval line.** Every stage document starts with a header block:

```markdown
# Design Brief - Kiln & Kettle
Status: Approved
Approved by: Mara (owner), 2026-03-04
Mode: Full
```

Valid `Status` values: `Draft`, `In review`, `Approved`. Only the person can move a document to `Approved`; the agent writes `In review` when presenting it.

**Status block.** `docs/tasks.md` carries the live pipeline summary (see [templates/tasks.md](templates/tasks.md)):

```markdown
<!-- pipeline-status -->
Mode: Full
Current stage: 6 - Intentional Build
Next gate: Checkpoint B (after Core flows)
Last updated: 2026-03-11
<!-- /pipeline-status -->
```

**Resume protocol.** At the start of any session on an existing project:

1. Run `python3 scripts/pipeline_status.py <project-root>` (path relative to this skill folder), or read `docs/*.md` headers by hand.
2. Report: mode, which artifacts exist, which are approved, open P0/P1 findings, and the next stage.
3. Re-read every approved artifact upstream of the next stage before doing any work. Do not rely on memory of earlier sessions.
4. If an upstream document changed after a downstream one was approved, flag it and ask whether to re-open the downstream stage.

---

## Stage 1 — Discovery Grill

**Goal.** Stress-test the idea until the problem, audience, core job, constraints, and success signal are concrete enough to brief.

**Entry criteria.** A request exists. Nothing else is required.

**Steps.**
1. Inspect the repo and any material provided (links, screenshots, existing site) so you do not ask what you could have read.
2. Choose the question set for the project type from [references/discovery-question-bank.md](references/discovery-question-bank.md).
3. Ask in batches of **3 to 5 questions**, highest-leverage first. Each question carries a recommended default and a one-line reason.
4. After each batch, log the answers (and accepted defaults) in `docs/decision-log.md` using [templates/decision-log.md](templates/decision-log.md).
5. Push back on vague answers once ("everyone" is not an audience; "modern" is not a tone). Then offer a concrete default.
6. Stop grilling when you can fill every section of the brief template without guessing. Usually two to four batches.

**Artifact.** `docs/decision-log.md` with a Discovery section: audience, core job, constraints, success signal, open questions.

**Exit criteria.** No open question blocks the brief. Every default the person did not explicitly answer is marked `(default, accepted)` or `(default, unconfirmed)`.

> **Gate —** Present a 5-line summary of the key decisions and list any `(default, unconfirmed)` items. Stop. Do not write the brief until the person confirms the decisions or corrects them.

---

## Stage 2 — Design Brief

**Goal.** One document anyone on the project can read in five minutes and know what we are making, for whom, how it should feel, and what we are not making.

**Entry criteria.** Stage 1 decisions confirmed.

**Steps.**
1. Re-read `docs/decision-log.md` and inspect the repo: framework, routing, component library, existing CSS or tokens, image pipeline.
2. If competitor or inspiration research exists (for example from [`competitor-design-research`](../competitor-design-research/SKILL.md)), pull its design bets into the brief.
3. Fill [templates/design-brief.md](templates/design-brief.md): problem statement, audience and mental model, core jobs ranked, tone (three adjectives *and* three anti-adjectives), references with *what* to take from each, responsive priority, content inventory and who supplies it, success signals, explicit non-goals, technical constraints.
4. Write a **slop guard** section: the specific generic patterns this project will not use (for example "no three-column icon card row", "no purple-to-blue gradient hero", "no invented review counts").

**Artifact.** `docs/design-brief.md`, `Status: In review`.

**Exit criteria.** Every section filled or explicitly marked `N/A` with a reason. Non-goals list has at least three items.

> **Gate —** Share the brief and ask for approval or edits. Stop. Do not start IA until the brief is `Status: Approved`.

---

## Stage 3 — Information Architecture

**Goal.** Decide structure before style: what pages exist, how people move between them, and what each page says first.

**Entry criteria.** Brief approved.

**Steps.**
1. Build the sitemap using the notation in [references/information-architecture.md](references/information-architecture.md). Include utility pages (404, empty search, account, legal).
2. Choose navigation patterns per breakpoint (bottom bar, drawer, mega menu, tabs) with a one-line justification each. Cap top-level items at 5 to 7.
3. Define route and URL conventions.
4. For each key page, write a content priority stack: what must be visible on first load at 375px, what comes next, what is progressively disclosed.
5. For e-commerce, map the funnel: Discovery → Collection and filters → PDP → Cart drawer → Checkout handoff, including where trust content (shipping, returns, payment) appears at each step.
6. Map key flows as numbered step lists, including the unhappy paths (out of stock, no results, payment declined, session expired).

**Artifact.** `docs/information-architecture.md` from [templates/information-architecture.md](templates/information-architecture.md).

**Exit criteria.** Every page in the sitemap has a priority stack or is marked as a template instance. Every primary flow has an unhappy path.

> **Gate —** Present the sitemap, nav decisions, and the priority stack for the two most important pages. Stop. Do not touch tokens or code until the IA is `Status: Approved`.

---

## Stage 4 — Design Tokens

**Goal.** Turn tone and brand into a small, named, accessible system the build can consume. No component will be allowed to invent a value.

**Entry criteria.** IA approved. (Sprint: existing tokens checked and found sufficient, or a gap identified.)

**Steps.**
1. **If the repo already has tokens:** inventory them, map them to the brief, and propose only the missing ones.
2. **If not:** run [`brand-identity-system`](../brand-identity-system/SKILL.md), which produces `docs/brand-identity.md` and `styles/tokens.css`.
3. **Rescue mode:** extract every hardcoded value from the audit inventory, cluster near-duplicates (for example five greys within a few percent of each other), and propose a consolidated token per cluster with a migration map.
4. Verify contrast for every text and UI pairing against WCAG 2.2 AA: 4.5:1 body text and 3:1 large text (SC 1.4.3), 3:1 for UI components, focus indicators, and meaningful graphics (SC 1.4.11).
5. Include tokens for states, not just brand: focus ring, disabled, error, success, warning, skeleton, overlay, and (for commerce) sale, low stock, price.
6. Include motion tokens (durations, easings) and a reduced-motion rule.

**Artifact.** `styles/tokens.css` plus either `docs/brand-identity.md` or `docs/design-tokens.md` (token table, contrast results, rationale).

**Exit criteria.** Every color pairing in use has a recorded ratio that passes. Spacing, type, radius, shadow, and motion scales are defined.

> **Gate —** Show the palette with contrast ratios, the type scale at mobile and desktop, and the spacing scale. Stop. Do not write components until tokens are `Status: Approved`.

---

## Stage 5 — Brief to Tasks

**Goal.** A build plan small enough to verify one step at a time and ordered so that the riskiest, most foundational work happens first.

**Entry criteria.** Brief, IA, and tokens approved.

**Steps.**
1. Copy [templates/tasks.md](templates/tasks.md) to `docs/tasks.md` and fill the status block.
2. Group tasks into four sections, in this order: **Foundation** (tokens wired, global styles, layout shell, navigation), **Core flows** (primary pages and components in IA priority order), **States and polish** (loading, empty, error, success, focus, motion, breakpoints), **Verification** (Stage 7 protocol).
3. Write each task as one verifiable outcome with an acceptance line, sized to roughly one component or one page section.
4. Reference sources: each task names the brief section, IA page, or token group it satisfies.
5. Mark the two build checkpoints: **Checkpoint A** after Foundation, **Checkpoint B** after Core flows.

**Artifact.** `docs/tasks.md`, `Status: In review`.

**Exit criteria.** Every page in the IA is covered by at least one task. Every task has an acceptance line.

> **Gate —** Present the task list with an estimate of how many tasks per section. Stop. Do not write application code until `docs/tasks.md` is `Status: Approved`.

---

## Stage 6 — Intentional Build

**Goal.** Build exactly what was approved, with every state, consuming only tokens.

**Entry criteria.** `docs/tasks.md` approved.

**Steps.**
1. Work through `docs/tasks.md` top to bottom. Tick each box only when its acceptance line is met.
2. Follow [references/build-standards.md](references/build-standards.md): component state matrix, token consumption rules, semantic HTML, reduced motion, responsive breakpoints, image handling.
3. Build mobile-first at 375px, then widen. Check 320px before calling any layout done.
4. Use real or clearly marked placeholder content. Never lorem ipsum in a primary heading, never invented proof.
5. Update the status block after every section. Log any deviation from the brief or IA in `docs/decision-log.md`.
6. If a task reveals an upstream problem, stop and raise it (operating rule 7).

**Artifact.** Working code. `docs/tasks.md` with ticked boxes and an updated status block.

**Exit criteria.** All Foundation, Core flows, and States and polish tasks ticked. A grep for raw hex, `rgb(`, and pixel font sizes outside the tokens file returns nothing unexplained.

> **Gate — Checkpoint A.** After Foundation, show the layout shell and navigation at 375px and 1280px. Stop and wait for a go-ahead before building Core flows.

> **Gate — Checkpoint B.** After Core flows, show the primary flow end to end. Stop and wait for a go-ahead before States and polish.

---

## Stage 7 — Autonomous QA

**Goal.** Judge the rendered output, not the code you remember writing. Find, fix, and prove.

**Entry criteria.** Stage 6 exit criteria met. The UI runs locally.

**Steps.**
1. Follow [references/qa-review-protocol.md](references/qa-review-protocol.md) using Playwright MCP (`@playwright/mcp`) or Chrome DevTools MCP (`chrome-devtools-mcp`). If neither is available, ask the person for screenshots at the listed widths.
2. Capture every key page at 320, 375, 768, 1024, 1280, and 1440px (add 480 and 1920 for storefronts).
3. Run the passes: layout and overflow, keyboard and focus, contrast, target size, states, content honesty, slop-tell scan, reduced motion.
4. Log each finding with severity: **P0 (Blocker)**, **P1 (High)**, **P2 (Polish)**.
5. Fix P0 and P1 findings directly when the fix stays inside the approved brief, IA, and tokens. Re-capture and log before/after.
6. Anything that would change an approved decision (a new token, a nav change, a cut feature) is listed as a proposal, not fixed.

**Artifact.** `docs/qa-report.md` from [templates/qa-report.md](templates/qa-report.md).

**Exit criteria.** Zero open P0. Every open P1 has an owner and a reason. All widths captured.

> **Gate —** Present the report: what was found, what was fixed (with before/after), what is proposed, what is left. Stop. The project is done only when the person marks `docs/qa-report.md` as `Status: Approved`.

---

## Definition of done

- [ ] Every stage artifact for the chosen mode exists and reads `Status: Approved`
- [ ] `docs/decision-log.md` records every decision, including accepted defaults and mid-build changes
- [ ] No component uses a raw color, font size, spacing, radius, or duration outside `styles/tokens.css`
- [ ] Every interactive component implements its state matrix (default, hover, focus-visible, active, disabled, loading, and where relevant empty, error, success)
- [ ] All text meets WCAG 2.2 AA contrast (4.5:1, or 3:1 for large text); UI components and focus indicators meet 3:1
- [ ] Every interactive element is reachable and operable by keyboard, with a visible focus indicator (SC 2.4.7) that is never hidden behind sticky headers or drawers (SC 2.4.11)
- [ ] Every pointer target is at least 24x24 CSS px (SC 2.5.8), with 44x44 used for primary actions and mobile controls
- [ ] No horizontal overflow at 320px; layouts verified at all QA widths
- [ ] `prefers-reduced-motion: reduce` removes non-essential motion
- [ ] No invented reviews, ratings, statistics, or testimonials; placeholders are clearly labelled
- [ ] Zero open P0 findings in `docs/qa-report.md`

---

## Anti-patterns

| Refuse or avoid | Do this instead |
| :--- | :--- |
| Writing components during discovery "to show something" | Write the decision log. A sketch in words beats a prototype built on guesses |
| Asking 20 questions at once | 3 to 5 per batch, each with a recommended default |
| Accepting "modern, clean, minimal" as a tone | Ask for three adjectives plus three anti-adjectives and one reference per adjective |
| Self-approving a stage because the person seemed happy | Wait for an explicit yes, then write `Status: Approved` with their name and date |
| Hardcoding `#6B4EFF` "just for this button" | Add or reuse a token; log new tokens in the decision log |
| Designing desktop first and squeezing it down | Build at 375px, verify at 320px, then widen |
| Hover-only affordances (menus, tooltips, add-to-cart) | Every hover reveal has a tap and keyboard equivalent |
| `outline: none` without a replacement | A `:focus-visible` ring from the focus token, 3:1 against adjacent colors |
| Three-column icon card rows, gradient blobs, sparkle emoji | Real product photography, specific copy, typographic hierarchy |
| "4.9 stars from 2,000+ happy customers" when no data exists | `[REVIEWS - client to supply]` or remove the section |
| Fixing QA issues by changing approved tokens silently | List it as a proposal in the QA report and ask |
| Declaring done from code inspection | Render it, capture it at every width, then judge |

---

## Worked example (abbreviated)

**Request:** "I need an online shop for my handmade ceramic teaware. Something calm. I sell about 40 products."

**Mode.** Full: new storefront, multiple flows.

**Stage 1, batch 1 (excerpt).**

```text
1. Who buys most: gift buyers or tea enthusiasts buying for themselves?
   Recommended: tea enthusiasts first, gift buyers second. Shapes PDP copy depth.
2. Are pieces one-of-a-kind or made in repeatable batches?
   Recommended: batches with small variations. Lets us show one photo set per product.
3. Where do most visitors arrive from?
   Recommended: Instagram on mobile. Means 375px is the primary design width.
```

Answers logged: enthusiasts first; batches; Instagram mobile confirmed; returns accepted within 30 days but shipping is slow (made to order, 2 to 3 weeks). Slow shipping becomes a design problem, not a footnote.

**Stage 2 brief (excerpt).** Tone: *calm, tactile, exact*. Anti-tone: *cute, rustic-cliche, luxury-glossy*. Non-goals: no blog, no accounts in v1, no subscription. Slop guard: no hero carousel, no icon-card trio, no invented reviews.

**Stage 3 IA (excerpt).**

```text
/                     Home: one hero product, 3 collections, making-of strip
/shop                 All products, filter by collection and glaze
/shop/[collection]    Teapots, Cups, Sets
/products/[slug]      PDP: price, glaze swatches, lead time, Add to cart
/cart                 Drawer on all sizes; page fallback without JS
/about  /shipping-returns  /404
```

Lead time ("Made to order, ships in 2 to 3 weeks") appears on the product card, the PDP above Add to cart, and in the cart drawer.

**Stage 4.** Palette from glazes: celadon surface, iron-brown ink, persimmon accent. Persimmon on cream measured below 4.5:1, so it is used only for large display text and icons (3:1 rule), with a darker persimmon token for button text.

**Stage 5 to 7.** 31 tasks across four sections. QA finds one P0 (glaze swatches not keyboard-operable), two P1 (lead time clipped at 320px; focus ring hidden under sticky header), five P2. P0 and P1 fixed with before/after screenshots; P2 logged for the owner.

---

## Pairs well with

| Stage | Skill | Why |
| :--- | :--- | :--- |
| 1 | Matt Pocock's [`grill-me`](https://github.com/mattpocock/skills) | The original relentless-interview pattern this Discovery Grill builds on |
| 1 to 7 | Julian Oczkowski's [`designer-skills`](https://github.com/julianoczkowski/designer-skills) | The 7-step process this pipeline adapts, built around Claude Code and Playwright MCP |
| 2 | [`competitor-design-research`](../competitor-design-research/SKILL.md) | Turns references into design bets for the brief |
| 2, 7 | Garry Tan's [`gstack`](https://github.com/garrytan/gstack) | `/plan-design-review` before building, `/design-review` after |
| 4 | [`brand-identity-system`](../brand-identity-system/SKILL.md) | Produces the brand brief and `styles/tokens.css` |
| 4, 6 | Together AI's [`Hallmark`](https://github.com/Nutlope/hallmark) | Curated looks and real imagery when the brief needs a visual starting point |
| 6 | Emil Kowalski's [`emil-design-eng`](https://github.com/emilkowalski/skills) | Motion and interaction craft, and when not to animate |
| 7 | [`ecommerce-ux-auditor`](../ecommerce-ux-auditor/SKILL.md) | Deep storefront audit (PDP, filters, cart) |
| 7 | Vercel Labs' [`web-design-guidelines`](https://github.com/vercel-labs/agent-skills) | Pre-launch interaction and detail review |
| 7 | Paul Bakaus' [`Impeccable`](https://github.com/pbakaus/impeccable) or Erkam Yaman's [`unslop-anything`](https://github.com/erkamyaman/unslop-anything) | Second opinion on AI-slop patterns |
| 7 | Rich Hemsley's [Accessibility Auditor and UX Heuristics](https://github.com/richhemsley3/claude-design-skills) | Additional accessibility and heuristic review |

---

## Reference files

| File | Read it when |
| :--- | :--- |
| [references/discovery-question-bank.md](references/discovery-question-bank.md) | Starting Stage 1, or Sprint's merged grill. Pick the project-type section |
| [references/information-architecture.md](references/information-architecture.md) | Starting Stage 3, choosing nav patterns, or backfilling as-is IA in Rescue |
| [references/build-standards.md](references/build-standards.md) | Before writing the first component in Stage 6, and whenever unsure how a state should behave |
| [references/qa-review-protocol.md](references/qa-review-protocol.md) | Starting Stage 7, or Rescue Stage 0 |
| [templates/decision-log.md](templates/decision-log.md) | First batch of Stage 1 answers |
| [templates/design-brief.md](templates/design-brief.md) | Writing Stage 2 (or the Sprint brief) |
| [templates/information-architecture.md](templates/information-architecture.md) | Writing Stage 3 |
| [templates/tasks.md](templates/tasks.md) | Writing Stage 5; its status block is the pipeline's source of truth |
| [templates/qa-report.md](templates/qa-report.md) | Writing Stage 7 or the Rescue audit |
| [scripts/pipeline_status.py](scripts/pipeline_status.py) | Resuming a project, or answering "where are we?" Run with `--help` for options |
