---
name: brand-identity-system
description: Builds a complete brand identity and a production-ready, WCAG 2.2 AA-verified CSS design-token system before any UI code is written. Runs discovery, presents 2-3 distinct direction cards, writes docs/brand-identity.md (positioning, voice, microcopy, art direction, type pairing, 60/30/10 palette) and styles/tokens.css (primitive and semantic layers, dark mode, focus, motion), proves contrast with a script, and maps tokens to Tailwind v4, Shopify, or Figma. Use when someone says "create a brand identity", "pick fonts and colors for my store", "set up design tokens", "build a design system", "my site looks generic", "rebrand my Shopify theme", "make it feel premium", or before building a new storefront, landing page, or portfolio.
---

# Brand Identity & Design System

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Never let an agent guess fonts, colours, or tone in the middle of a component. This skill runs a short studio process: listen, propose real alternatives, write the identity down, then turn it into a token file that is **proven** accessible before a single page is built. The result is a brand that feels chosen rather than generated, and a codebase where every colour, size, and sentence has a reason.

## At a glance

| | |
| :--- | :--- |
| **Input** | Five discovery answers (or an existing site, repo, logo, or brand deck to pre-fill them) |
| **Output files** | `docs/brand-identity.md` · `styles/tokens.css` · platform mapping (Tailwind `@theme`, Shopify settings + Liquid snippet, or Figma variable table) |
| **Time** | Typically three to four user turns: answers, direction pick, brief approval, token sign-off |
| **Gates** | 4 hard stops: after discovery questions, after direction cards, after the brief, after the contrast matrix |

## When to use

- Starting a new product, storefront, portfolio, or landing page that has no visual system yet
- An existing site "looks generic", inconsistent, or like every other AI-built page
- Rebranding or refreshing a Shopify theme, Next.js store, or static site
- Turning moodboards, references, or a logo into code-ready tokens
- A team needs one shared vocabulary for colour, type, and voice across code and Figma

## When NOT to use

| Situation | Use instead |
| :--- | :--- |
| The whole product needs a process (IA, tasks, build, QA), not only the identity | [`design-process-pipeline`](../design-process-pipeline/SKILL.md) (it calls this skill at its token stage) |
| The site exists and you need a prioritised list of UX, conversion, and accessibility problems | [`ecommerce-ux-auditor`](../ecommerce-ux-auditor/SKILL.md) |
| You need to understand competitors' design before choosing a direction | [`competitor-design-research`](../competitor-design-research/SKILL.md), then return here |
| The deliverable is an animated SVG story, not a brand system | [`svg-cartoon-director`](../svg-cartoon-director/SKILL.md) |
| A complete, approved brand guideline already exists | Skip to Phase 4 in **extension mode**: audit and tokenise, do not reinvent |
| Someone needs a finished logo mark | A human identity designer. This skill can propose a wordmark direction only. |

---

## Workflow

### Phase 0: Read what already exists *(skip if starting from nothing)*

**Goal:** Arrive at discovery with informed guesses instead of blank questions.

**Steps:**
1. If the user names a URL, repo, screenshots, logo, or brand deck, read it first.
2. In a repo, search for existing tokens and fonts: CSS custom properties, `tailwind.config.*` or `@theme`, `config/settings_schema.json`, `@font-face`, `next/font`, hard-coded hex values in components.
3. On a site, note product, price points, type in use, accent colour (and whether it passes contrast), voice in the About page and footer, the primary mobile CTA.
4. Fill a pre-fill table: *what I found · what I infer · confirm or correct*.

**Deliverable:** Pre-fill table, presented together with the Phase 1 questions.

Read [references/discovery.md](references/discovery.md) for the full audit checklist.

### Phase 1: Discovery

**Goal:** Five honest answers that every later decision can be tested against.

**Steps:**
1. Ask all five questions in **one numbered message**, each with its short "why we ask":

| # | Question | Why we ask |
| :--- | :--- | :--- |
| 1 | **Who is it for, and what do they buy or do?** Include the price tier: everyday, mid-market, premium, editorial luxury, craft. | Price tier drives density, whitespace, and type contrast more than any mood word. |
| 2 | **Three words for how it should feel**, and one word it must never feel like. | These words name the directions, shape the voice chart, and judge every later choice. |
| 3 | **One or two real-world references**: brands, magazines, spaces, packaging. Not "like Apple". | Specific references are compressed taste and save rounds of guessing. |
| 4 | **The primary action**: add to cart on mobile, book, join a waitlist, browse. | The accent colour exists for this action; it must sit above the fold at 375px. |
| 5 | **Hard constraints**: logo, required colours, dark mode, platform, licensed fonts, languages. | Constraints prune the option space now, not after approval. |

2. If an answer is vague ("modern, clean, premium"), ask **one** round of sharpening follow-ups: "Modern like a gallery or like a tech product?"
3. If the user says **"just pick for me"**: agree, and still show three directions in Phase 2 (one matching your inference, one safer, one bolder). Reacting to options *is* their discovery.
4. Restate the answers as a five-row summary table. Mark anything you inferred as **Assumed**.

**Deliverable:** Discovery summary table.

> **Gate —** Stop after sending the questions. Do not propose palettes, fonts, or code until the user answers. If they answer only partly, fill the gaps with marked assumptions and continue to Phase 2 rather than asking again.

### Phase 2: Direction cards

**Goal:** Two or three genuinely different directions the user can react to in under a minute.

**Steps:**
1. Build each card with [templates/direction-cards.md](templates/direction-cards.md): name, mood words, palette swatches as hex (60/30/10), type pairing, shape language, imagery, motion, sample headline, button and stock-line microcopy, best for, and an honest **risk**.
2. Make the directions differ on at least three axes: palette temperature, type structure, shape language, density, voice.
3. Pick type pairings from [references/typography.md](references/typography.md) and voice samples from [references/voice-and-microcopy.md](references/voice-and-microcopy.md). Use real, free-to-license fonts only.
4. Sanity-check each card's CTA label on its fill before showing it, for example `python3 scripts/contrast_check.py references/tokens-template.css --only-pairs --pair '#ffffff' '#a0533a'` (any tokens file works as the positional argument). Do not show a card whose CTA fails 4.5:1.
5. End with a side-by-side table and **one** recommendation with a reason tied to the discovery answers.

**Deliverable:** Two or three direction cards in chat.

> **Gate —** Stop and wait for the user to pick a direction or a combination ("A's palette with B's type"). Do not write the brief or tokens until they choose.

### Phase 3: Brand identity brief

**Goal:** One document that explains every decision, so designers, developers, and future agents stop guessing.

**Steps:**
1. Copy [templates/brand-identity-brief.md](templates/brand-identity-brief.md) to `docs/brand-identity.md` and fill it.
2. **Positioning:** two sentences maximum.
3. **Voice:** a we-are / we-are-not chart with three attributes, tone sliders, mechanics (case, person, contractions, numbers, emoji, locale), and the full commerce microcopy table: add to cart, stock states, empty cart, errors, shipping, returns, newsletter.
4. **Art direction:** surface personality, photography (light, crop, ratio, background), shape language per element, iconography, the single focal motion moment, explicit "never" list.
5. **Typography:** display + body (+ optional mono), source and license, scale parameters, rhythm, numerals, loading strategy.
6. **Colour:** the 60/30/10 table in light (and dark, if in scope), with the brand seed separated from the action colour. Build ramps with `scripts/oklch_ramp.py` and read [references/color.md](references/color.md).
7. **Accessibility commitments:** the WCAG 2.2 AA list from the template.

**Deliverable:** `docs/brand-identity.md`.

> **Gate —** Stop and ask the user to approve the brief, or name what to change. Do not generate `styles/tokens.css` from an unapproved brief.

### Phase 4: Production tokens and contrast proof

**Goal:** A token file that components can consume blindly, with evidence that it is accessible.

**Steps:**
1. Start from [references/tokens-template.css](references/tokens-template.css). Keep the **token names**; replace the values.
2. **Primitives** (ramps such as `--clay-600`, `--sand-50`) hold raw values. **Semantic** tokens (`--surface-canvas`, `--ink-primary`, `--accent-primary`, `--focus-ring`) reference primitives. Components use semantic tokens only.
3. Include the commerce layer when relevant: `--price-ink`, `--price-compare-ink`, `--price-sale-ink`, `--badge-sale-*`, `--badge-new-*`, `--stock-low-ink`, `--stock-out-ink`, `--trust-surface`.
4. Generate the type scale with `python3 scripts/type_scale.py` and paste it in. Add `--numeric-price: tabular-nums lining-nums`.
5. Dark mode, if in scope: remap the semantic layer in both `[data-theme="dark"]` and `@media (prefers-color-scheme: dark)`; keep the blocks identical.
6. Include focus ring, target sizes (`--target-min: 24px`, `--target-comfortable: 44px`), layout widths, z-index stack, motion durations with a `prefers-reduced-motion` override.
7. Run the matrix and fix every failure by changing primitives, never by relabelling text as "large":

```bash
python3 scripts/contrast_check.py styles/tokens.css
python3 scripts/contrast_check.py styles/tokens.css --pair ink-muted surface-subtle --ui-pair border-strong '#ffffff'
```

8. Paste the summary into section 6 of the brief.

**Deliverable:** `styles/tokens.css` plus the passing contrast matrix (exit code 0).

> **Gate —** Show the user the contrast summary and a short token excerpt. Stop and wait for sign-off before mapping tokens into a platform or touching components.

### Phase 5: Platform mapping and handoff

**Goal:** The tokens reach the place where the brand is actually built, without copying hex values around.

**Steps:**
1. Read [references/platform-mapping.md](references/platform-mapping.md) and produce the mapping for the user's stack:
   - **Plain CSS:** import `tokens.css` first; one example primary button using only tokens.
   - **Tailwind v4:** `@theme inline` colour mapping, `--color-*: initial`, type and radius moved into `@theme`, `@custom-variant dark`.
   - **Shopify:** `settings_schema.json` colour and `font_picker` settings, a `brand-tokens.liquid` snippet, and a `color_contrast` guard for merchant-edited pairs.
   - **Figma:** Primitives / Semantic (Light, Dark) / Layout collections, slash names, code syntax, scopes.
2. Add the mapping table to section 7 of the brief.
3. Hand off: list the files, the next skill to run, and any open questions.

**Deliverable:** Platform mapping files or snippets, and an updated brief.

> **Gate —** Do not refactor existing components or build pages as part of this skill unless the user asks. Offer the next step (for example `design-process-pipeline` Stage 5, or an `ecommerce-ux-auditor` pass after the build) and stop.

---

## Definition of done

- [ ] Discovery summary exists, with assumptions marked
- [ ] The user picked a direction from two or three real alternatives
- [ ] `docs/brand-identity.md` is approved and contains no unfilled placeholders
- [ ] Voice chart and the full commerce microcopy table are written; no banned phrases, no fake urgency
- [ ] Type: two families maximum (+ optional mono), real licenses noted, body at least 16px, fluid scale generated by the script, `tabular-nums` on prices
- [ ] Font loading plan: self-hosted WOFF2, one preload with `crossorigin`, fallback metrics from a tool or `font-display: optional`
- [ ] `styles/tokens.css` has primitive and semantic layers; components need only semantic tokens
- [ ] Brand seed colour is separated from the CTA/action colour where the seed fails contrast
- [ ] `contrast_check.py` exits 0 in every theme, including brand-specific pairs
- [ ] Focus ring token passes 3:1 (SC 1.4.11) and the sticky-header offset is set (SC 2.4.11)
- [ ] Target-size tokens exist: 24px minimum (SC 2.5.8), 44px for primary actions
- [ ] Reduced-motion override present
- [ ] No state relies on colour alone (sale, stock, selection, errors)
- [ ] Platform mapping delivered for the user's stack

## Anti-patterns

| The agent must refuse | Do this instead |
| :--- | :--- |
| Writing palettes or code before discovery answers | Ask the five questions; wait. |
| Presenting one direction as "the" answer | Two or three distinct cards, each with its risk. |
| Purple or indigo hero gradients, glowing bento cards | A solid canvas, confident type, real photography. |
| Inter or Roboto everywhere with no display face | A considered pairing from `typography.md`, or one superfamily with strong weight contrast. |
| `#999` grey body text, "muted" text below 4.5:1 | `--ink-muted` that passes; muted is a hierarchy level, not a licence to fail. |
| Using the logo colour as the CTA fill when white text fails on it | A darker action step from the same ramp. |
| Raw hex in components, colour-named tokens (`--blue-button`) | Semantic role tokens only. |
| Dark mode by inversion or `filter: invert()` | A remapped semantic layer, checked separately. |
| `outline: none` with no replacement | `:focus-visible` outline using `--focus-ring`. |
| Red/green dots as the only stock signal | Colour plus text plus icon. |
| Invented reviews, ratings, "27 people viewing", resetting countdowns | Real data or nothing; honest urgency from `voice-and-microcopy.md`. |
| "Elevate", "Unlock", "Seamless", "Submit", "Oops!" | Verb-first, specific copy in the chosen voice. |
| Emoji in feature grids, sparkle icons | Typography, product detail, or a single meaningful icon set. |
| Guessing `size-adjust` or font metric values | Generate with Fontaine, Capsize, or `next/font`; otherwise use `font-display: optional`. |
| Inventing statistics to justify a choice | State the principle without numbers. |

---

## Worked example (abbreviated)

**Brand:** *Oxbow Ceramics*, a fictional two-person studio selling small-batch tableware on Shopify.

**Phase 0 pre-fill:** Shopify Dawn theme; terracotta wordmark `#b5654b`; white `#ffffff` canvas; Assistant everywhere; white "Add to cart" label on the terracotta button measures 4.26:1 (fails).

**Phase 1 answers (summary):**

| # | Answer |
| :--- | :--- |
| 1 | Home cooks and gift buyers; mid-market to premium |
| 2 | Warm, tactile, unhurried. Never: precious |
| 3 | A printed pottery catalogue; a neighbourhood bakery's chalkboard |
| 4 | Add to cart on mobile |
| 5 | Shopify, keep the terracotta, light mode at launch, dark later |

**Phase 2 directions (one line each):**

| | Kiln Light | Studio Ledger | Glaze Pop |
| :--- | :--- | :--- | :--- |
| Palette | Warm paper `#f7efe8`, ink `#2a2421`, clay CTA `#a0533a` | Bone `#fffdfb`, charcoal, clay used only on links | Cream with sage and rose badges, clay CTA |
| Type | Instrument Serif + Plus Jakarta Sans | Newsreader + Schibsted Grotesk | Young Serif + Figtree |
| Shape | 12px cards, 6px controls | 0 to 2px, hairline rules | 20px cards, pill buttons |
| Sample button | "Add to cart" | "Add to cart" | "Add to cart" |
| Risk | Could feel familiar if photography is weak | Can read cold for gifts | Can tip into twee |

User picks **Kiln Light** with Glaze Pop's badges.

**Phase 3 brief excerpt:** voice "Warm · Precise · Unhurried"; low-stock line "Only 3 left in Speckle White"; sold-out line "Sold out in Large. Try Medium?"; photography 4:5 on warm paper in soft daylight; the one motion moment is the cart drawer slide.

**Phase 4 proof:** seed `#b5654b` kept for the wordmark only; CTA moved one step darker.

```text
$ python3 scripts/contrast_check.py styles/tokens.css --theme light
  --ink-on-accent   --accent-primary   5.46:1 ... text 1.4.3   PASS
  --ink-muted       --surface-subtle   5.00:1 ... text 1.4.3   PASS
  --border-strong   --surface-canvas   3.62:1 ... ui 1.4.11    PASS
Summary: 36 checks, 0 failing.
```

**Phase 5:** Shopify `settings_schema.json` colour settings, `snippets/brand-tokens.liquid` with a `color_contrast` guard, everything else in `assets/tokens.css`.

---

## Pairs well with

**Sibling skills in this repo**

- [`design-process-pipeline`](../design-process-pipeline/SKILL.md) — the full studio process; this skill fills its token stage.
- [`competitor-design-research`](../competitor-design-research/SKILL.md) — run before Phase 2 when references are mostly competitors.
- [`ecommerce-ux-auditor`](../ecommerce-ux-auditor/SKILL.md) — audit the build that uses these tokens.
- [`svg-cartoon-director`](../svg-cartoon-director/SKILL.md) — brand-consistent animated stories using the same palette and voice.

**Credited community skills** (see [`guides/credits-and-attributions.md`](../../guides/credits-and-attributions.md))

- [`gstack`](https://github.com/garrytan/gstack) by Garry Tan — `/plan-design-review` to stress-test the direction before the build.
- [`emil-design-eng`](https://github.com/emilkowalski/skills) by Emil Kowalski — motion craft for the single focal moment and micro-interactions.
- [`Hallmark`](https://github.com/Nutlope/hallmark) by Together AI (`Nutlope`) — curated looks to widen the direction space.
- [`Impeccable`](https://github.com/pbakaus/impeccable) by Paul Bakaus — critique vocabulary ("bolder", "quieter") when refining a direction.
- [`web-design-guidelines`](https://github.com/vercel-labs/agent-skills) by Vercel Labs — pre-launch interface review.
- [Accessibility Auditor & UX Heuristics](https://github.com/richhemsley3/claude-design-skills) by Rich Hemsley — deeper accessibility review after the build.

## Reference files

| File | Read it when |
| :--- | :--- |
| [references/discovery.md](references/discovery.md) | Phase 0 and 1: auditing an existing site or repo, follow-up questions, "just pick for me", conflicting moodboards |
| [references/typography.md](references/typography.md) | Phase 2 pairings; Phase 4 scale, rhythm, numerals, font loading, fallback metrics |
| [references/color.md](references/color.md) | Phase 2 swatches; Phase 3 and 4 ramps, semantic layer, dark mode, focus, colour-blind safety |
| [references/voice-and-microcopy.md](references/voice-and-microcopy.md) | Phase 2 sample copy; Phase 3 voice chart, microcopy library, banned phrases, honest urgency |
| [references/platform-mapping.md](references/platform-mapping.md) | Phase 5: Tailwind v4, Shopify, plain CSS, Figma variables, token JSON |
| [references/tokens-template.css](references/tokens-template.css) | Phase 4: the starting token file (passes AA in light and dark) |
| [templates/direction-cards.md](templates/direction-cards.md) | Phase 2: the card format |
| [templates/brand-identity-brief.md](templates/brand-identity-brief.md) | Phase 3: the skeleton for `docs/brand-identity.md` |

### Scripts (Python 3.9+, standard library only)

| Script | Use it to |
| :--- | :--- |
| `scripts/contrast_check.py` | Parse a tokens CSS file, resolve `var()`, and print a WCAG 2.2 matrix for light and dark; exits 1 on any failure. `--pair`, `--large-pair`, `--ui-pair`, `--only-pairs`, `--theme`, `--json`. |
| `scripts/type_scale.py` | Generate a fluid `clamp()` type scale from min/max base size and ratio. `--table` prints px values for review. |
| `scripts/oklch_ramp.py` | Build a 50 to 950 ramp from one seed hex in OKLCH, with contrast against white and the darkest step. `--css` prints custom properties. |

Run any script with `--help` for full options. Paths are relative to this skill folder.
