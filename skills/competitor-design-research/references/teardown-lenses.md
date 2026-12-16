# Teardown Lenses & Scoring Rubric

*Part of [competitor-design-research](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this during **Step 3 (Teardown & score)**. Every competitor is looked at through the same lenses, with the same questions, scored against the same anchors. That sameness is the whole point: it is what lets you say "4 of 5 do X" with a straight face.

---

## Contents

1. [How to score](#how-to-score)
2. [Core lenses (always run)](#core-lenses-always-run)
3. [Extended lenses (pick what the question needs)](#extended-lenses-pick-what-the-question-needs)
4. [Lens name list for the CSV](#lens-name-list-for-the-csv)
5. [Common scoring mistakes](#common-scoring-mistakes)

---

## How to score

### The universal 1–5 scale

| Score | Label | Means |
| :---: | :--- | :--- |
| **1** | Broken | Blocks or misleads the user. You would file a bug. |
| **2** | Weak | Works, but with obvious friction, confusion, or generic execution. |
| **3** | Competent | Category default. Nothing wrong, nothing memorable. |
| **4** | Strong | Clearly considered. A deliberate choice that helps the user. |
| **5** | Benchmark | The version you would show a team as "this is how it is done". Rare. |

### Rules

- **Score only what you captured.** Every score cites at least one capture filename or log line. No capture, no score: leave it blank (not observed).
- **3 is the default, not the safe answer.** Start every cell at 3 and move it only with evidence.
- **5s are rare.** If one competitor gets 5 on more than two lenses, re-check: you may be scoring taste, not execution.
- **Score the experience, not the brand.** A famous logo does not earn a point.
- **Score per device when it differs.** If mobile and desktop diverge by 2+ points, record both (`Core flow friction (375)`, `Core flow friction (1440)`) rather than averaging away the story.
- **One evidence note per score.** "Swatches below fold at 375 (`pdp-variant-375.png`)" beats "PDP is a bit clunky".

---

## Core lenses (always run)

### 1. Positioning & hook

*What does the first screen promise, to whom, and what does it ask you to do?*

| Ask | Record |
| :--- | :--- |
| What is the headline, verbatim, and the subhead? | Paraphrase for the doc; keep the exact text only in your private log. |
| Can a stranger say what is sold and for whom in 5 seconds? | Yes / partly / no |
| How many CTAs compete above the fold? | Count at 375 and 1440 |
| Is the hook about the product, the feeling, the price, or the founder? | One word |
| Does the hero image show the product in use, in isolation, or neither? | In use / isolated / abstract |
| Any category clichés? ("handmade with love", "elevate your everyday") | Quote the cliché in your notes |

| Score | Anchor |
| :---: | :--- |
| 1 | Cannot tell what is sold from the first screen. |
| 2 | Product is clear but the promise is generic; three or more competing CTAs. |
| 3 | Clear product + one CTA; wording is category-standard. |
| 4 | Specific promise aimed at a specific person; one obvious next step. |
| 5 | A hook you remember the next day, backed by an image that proves it. |

### 2. Visual system

*Is there a system, or a pile of pages?*

| Ask | Record |
| :--- | :--- |
| Palette mood and roughly how many hues are in use | e.g. "warm neutrals + one terracotta accent" |
| Type pairing and how many sizes appear on one page | Families if identifiable; "serif display + grotesk body" otherwise |
| Whitespace density | Airy / balanced / dense |
| Image treatment | Consistent background, crop ratio, lighting? |
| Card and component consistency across homepage, collection, PDP | Same / drifts / unrelated |
| AI-slop tells (gradient blobs, icon-card grids, emoji bullets) | List any |

| Score | Anchor |
| :---: | :--- |
| 1 | Inconsistent to the point of looking like several sites. |
| 2 | Template defaults, mismatched imagery, or slop tells. |
| 3 | Coherent but interchangeable with others in the category. |
| 4 | Distinct, consistent system; imagery and type carry the brand. |
| 5 | Recognizable with the logo covered. |

### 3. Navigation & IA

*Can people find the thing without thinking about the menu?*

| Ask | Record |
| :--- | :--- |
| Top-level nav item count (desktop) | Number |
| Mega-menu, simple dropdown, or flat links? | Pattern |
| Mobile menu pattern and nesting depth | Drawer / full-screen / tabs; depth |
| Is search visible without opening a menu? | Yes / icon only / hidden |
| How are categories named: by product, use, room, collection, or season? | Naming model |
| Breadcrumbs on collection and PDP? | Yes / no |

| Score | Anchor |
| :---: | :--- |
| 1 | Key category unreachable or mislabeled; dead ends. |
| 2 | Deep nesting or jargon labels; search hidden. |
| 3 | Standard structure that works. |
| 4 | Labels match how customers think; mobile menu is shallow and fast. |
| 5 | The structure itself teaches the range. |

### 4. Core flow friction

*How much work stands between intent and the key action?*

| Ask | Record |
| :--- | :--- |
| Clicks/taps from landing to add-to-cart (or sign-up) | Count, per width |
| Is variant selection (size, colour, finish) visible without scrolling on 375? | Yes / no |
| Does price update with variant without a reload? | Yes / no |
| Are out-of-stock variants disabled and explained? | Yes / no / hidden |
| Add-to-cart feedback: drawer, toast, page, or nothing? | Pattern |
| Forced account creation before checkout? | Yes / no (observe only; never submit) |

| Score | Anchor |
| :---: | :--- |
| 1 | Flow breaks, errors, or traps the user. |
| 2 | Required info hidden; unexpected steps; unclear feedback. |
| 3 | Works with category-standard steps. |
| 4 | Fewer steps than peers, clear feedback, honest states. |
| 5 | Feels effortless on a phone with one thumb. |

### 5. Trust & proof

*Why should a stranger believe this and hand over money?*

| Ask | Record |
| :--- | :--- |
| Reviews: present, where, with photos, with filters? | Placement + format |
| Shipping cost/threshold and returns: where is it first visible? | Header / PDP / cart / footer only |
| Guarantees, warranties, care instructions | Present / absent |
| Editorial proof: maker story, process, materials | Where and how deep |
| Third-party signals: press, certifications, payment badges | List (do not verify claims; note them as claims) |
| Any proof that looks invented or unverifiable? | Note neutrally as "unverified" |

| Score | Anchor |
| :---: | :--- |
| 1 | No proof, or proof that undermines trust. |
| 2 | Proof exists but is buried (footer-only policies, no review content). |
| 3 | Reviews and policies findable at decision time. |
| 4 | Proof placed exactly where doubt happens (PDP, cart). |
| 5 | Proof is part of the story, not a badge row. |

### 6. Delight & motion

*Where does motion or craft add clarity or tactility, and where does it get in the way?*

| Ask | Record |
| :--- | :--- |
| How many moving moments per page? | Count |
| Does motion explain something (state change, spatial relation)? | Yes / decorative |
| Scroll hijacking, autoplay, or parallax that fights the thumb? | List |
| Micro-interactions: button press, drawer, toast, swatch hover | Note any done well |
| `prefers-reduced-motion` respected? | Only if testable via DevTools emulation |

| Score | Anchor |
| :---: | :--- |
| 1 | Motion blocks content or causes jank. |
| 2 | Decorative motion everywhere; no hierarchy. |
| 3 | Little or no motion; nothing wrong. |
| 4 | One or two purposeful moments that make state changes clear. |
| 5 | Motion is part of the brand and never costs the user time. |

---

## Extended lenses (pick what the question needs)

Choose extended lenses in Step 1 based on the research question. Do not run all ten by habit: every extra lens dilutes attention.

### 7. Content & voice

| Ask | Record |
| :--- | :--- |
| Does the voice stay consistent from hero to error states? | Consistent / drifts |
| Product descriptions: specs, story, or both? Scannable? | Pattern |
| Microcopy on buttons: verb + object ("Add to bag") or vague ("Submit")? | Examples (paraphrased) |
| Reading level: plain or jargon-heavy? | Plain / mixed / dense |

| Score | Anchor |
| :---: | :--- |
| 1 | Confusing, contradictory, or machine-flat copy. |
| 3 | Clear, generic category voice. |
| 5 | A distinct voice that also answers the buyer's real questions. |

### 8. Mobile ergonomics

| Ask | Record |
| :--- | :--- |
| Primary CTA in thumb reach on 375? Sticky? | Yes / no |
| Tap targets visibly at least ~44px tall for primary controls? | Pass / borderline / fail (visual estimate unless measured) |
| Horizontal overflow at 375 or 320? | Yes / no |
| Intrusive interstitials (newsletter, cookie walls) on first load? | List, with timing |

| Score | Anchor |
| :---: | :--- |
| 1 | Overflow, unreachable controls, or blocking pop-ups. |
| 3 | Usable, not optimized. |
| 5 | Designed for one-handed use first. |

### 9. Accessibility signals (quick, not an audit)

These are signals, not a compliance verdict. For a real audit, hand off to [`ecommerce-ux-auditor`](../../ecommerce-ux-auditor/SKILL.md).

| Ask | Record |
| :--- | :--- |
| Visible focus ring when tabbing through nav and PDP? | Yes / no |
| Body text and price contrast look comfortable? (measure with DevTools if available) | Ratio if measured, else "visual only" |
| Images of products have meaningful alt text? (inspect a few) | Yes / some / no |
| Swatches convey colour by label too, not colour alone? | Yes / no |

| Score | Anchor |
| :---: | :--- |
| 1 | Keyboard trap, invisible focus, or unreadable text. |
| 3 | Basics present, gaps on custom components. |
| 5 | Custom components (swatches, drawers) clearly built with a11y in mind. |

### 10. Pricing & merchandising

| Ask | Record |
| :--- | :--- |
| How is price shown: single, from-price, range, per-unit? | Pattern |
| Discounts: strike-through, badge, bundle, subscription? | Pattern (do not record exact prices unless the question needs them) |
| Cross-sell and upsell: where and how many? | PDP / cart / post-add |
| Collection sorting and badges (new, bestseller, low stock) | List |
| Scarcity or urgency messaging: honest or manufactured-looking? | Note neutrally |

| Score | Anchor |
| :---: | :--- |
| 1 | Price hidden, confusing, or changes unexpectedly at checkout handoff. |
| 3 | Clear prices, standard merchandising. |
| 5 | Merchandising helps the buyer choose, not just spend more. |

---

## Lens name list for the CSV

Use these exact strings in `research/scores.csv` so matrices from different projects line up:

```text
Positioning & hook
Visual system
Navigation & IA
Core flow friction
Trust & proof
Delight & motion
Content & voice
Mobile ergonomics
Accessibility signals
Pricing & merchandising
```

Device-split variants append the width: `Core flow friction (375)`.

---

## Common scoring mistakes

| Mistake | Fix |
| :--- | :--- |
| Scoring from memory of a site rather than this session's captures | Re-capture or leave blank. |
| Letting the aspirational brand set the ceiling for everyone | Score against the anchors, not against each other. |
| Averaging mobile and desktop into a meaningless 3 | Split the lens by width. |
| Scoring "I like it" as Visual system 5 | Ask: would it be recognizable with the logo covered? |
| Treating a missing feature as a 1 | Missing is information; score the experience that is there and note the absence. |
