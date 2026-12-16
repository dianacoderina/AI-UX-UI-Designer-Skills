# Scoring Rubric — Nine Dimensions, Anchored 0 to 10

*Part of [`ecommerce-ux-auditor`](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this in **Phase 3 (Score)**. Scores are only useful if two auditors would land within a point of each other, so every dimension has written anchors. Score what you saw, not what the theme promises.

---

## How to score

1. **Find the anchor.** Read the 0 / 3 / 5 / 7 / 10 descriptions and pick the closest one. Use 1, 2, 4, 6, 8, 9 for "between two anchors".
2. **Apply the ceilings.** A confirmed P0 in a dimension caps that dimension at **3**. Two or more P1s cap it at **6**.
3. **Write one sentence of rationale** per score that names the evidence ("Cart drawer has no keyboard path; see F-01"). A score with no rationale does not go in the report.
4. **Mark n/a honestly.** No search on a 12-product store is a design choice, not a zero. Mark the dimension `n/a` and the weights re-normalise.
5. **Compute the overall** with `scripts/scorecard.py`, or by hand: `sum(score x weight) / sum(weights of scored dimensions)`.

### Weights

| # | Dimension | Key (for `scorecard.py`) | Weight |
| :-: | :--- | :--- | ---: |
| 1 | First impression & anti-slop | `first_impression` | 5% |
| 2 | Navigation & search | `navigation_search` | 10% |
| 3 | Merchandising (collections / PLP) | `merchandising` | 10% |
| 4 | Product detail page | `pdp` | 15% |
| 5 | Cart & checkout | `cart_checkout` | 15% |
| 6 | Trust, policies & honesty | `trust_honesty` | 10% |
| 7 | Accessibility (WCAG 2.2 AA) | `accessibility` | 15% |
| 8 | Responsive & mobile ergonomics | `mobile` | 10% |
| 9 | Performance & media | `performance_media` | 10% |

The weights lean toward the moment of purchase (PDP, cart) and toward the people most often locked out (accessibility). Adjust them only if the owner asks, and say so in the report.

### Overall-score rules

| Rule | Effect |
| :--- | :--- |
| Any **open P0** | Overall capped at **5.0**, verdict "Not ready". |
| Any dimension **below 4** | Verdict can be no better than "Needs work". |
| Overall **8.5+** and no dimension below 4 | "Launch-ready — polish pass only". |
| Overall **7.0–8.4** and no dimension below 4 | "Solid — fix P1s before launch". |

---

## 1. First impression & anti-slop

Does the first screen say what this store sells, to whom, and why it is different — in a voice that could only belong to this brand?

| Score | Anchor |
| :-: | :--- |
| **0** | Cannot tell what is sold. Template placeholder copy or lorem ipsum, broken hero, or a popup covers the first screen before anything loads. |
| **3** | Generic: stock or AI-generated hero, "Elevate your everyday" headline, gradient blobs, three identical icon cards, invented ratings. Product appears below the fold. |
| **5** | Product and category are clear, but the voice is interchangeable with any competitor; a few slop tells remain (see [slop-tells.md](slop-tells.md)). |
| **7** | Real product photography, specific headline, clear primary path to shop. One or two minor clichés. |
| **10** | Specific, ownable, calm. Real product in context above the fold at 375px, one clear action, a visual system (type, colour, crop ratio) that is consistent across every page sampled. Nothing invented. |

## 2. Navigation & search

| Score | Anchor |
| :-: | :--- |
| **0** | Menu does not open on mobile, or opens and cannot be closed; no way to reach categories. |
| **3** | Menu works but labels are internal jargon or brand poetry ("Rituals", "The Edit") with no plain category names; search hidden or returns nothing for obvious queries and typos. |
| **5** | Plain categories, visible search, but no autocomplete, no handling of zero results, breadcrumbs missing on deep pages. |
| **7** | Plain, predictable taxonomy (5–7 top items); search visible on mobile with suggestions; zero-results page offers a next step; breadcrumbs on PLP and PDP. |
| **10** | Everything at 7, plus synonyms and typo tolerance, search results filterable like a collection, mega-menu keyboard-operable with Esc, current section indicated, and the menu does not trap or lose focus. |

## 3. Merchandising (collections / PLP)

| Score | Anchor |
| :-: | :--- |
| **0** | Grid broken or empty; prices missing; filters crash or clear the page. |
| **3** | Product cards inconsistent (mixed crops, truncated names), no filters on a catalogue that needs them, sold-out items mixed in without labels. |
| **5** | Consistent cards, basic filters (price, size) but no applied-filter pills, no count, filter drawer hard to dismiss on mobile. |
| **7** | Filters match how customers choose (size, colour, fit, availability, price); applied filters visible and removable; result count; sort; honest badges; consistent aspect ratio. |
| **10** | Everything at 7, plus filter state in the URL, swatches on cards that change the image, sold-out handling the owner chose deliberately (hidden or labelled), pagination or "load more" that keeps scroll position on back. |

## 4. Product detail page (PDP)

| Score | Anchor |
| :-: | :--- |
| **0** | Cannot add to cart: button missing, broken, hidden behind a popup, or variant selection fails silently. |
| **3** | Add to cart works, but price, variant state, or stock are unclear; sold-out variants look selectable; size guide or returns info missing. |
| **5** | Clear title, price, gallery, and variant selector, but shipping/returns are buried in the footer and the add-to-cart feedback is weak. |
| **7** | Price, variants, and primary action scannable in about two seconds at 375px; unavailable variants disabled and explained; shipping, returns, and size help next to the button; clear "added" feedback. |
| **10** | Everything at 7, plus the selected variant updates image, price, and URL; gallery zoom works by touch and keyboard; delivery estimate is honest; reviews are real and attributed (or absent); sticky add-to-cart on mobile does not cover content or focus. |

## 5. Cart & checkout

| Score | Anchor |
| :-: | :--- |
| **0** | Cannot reach checkout, cannot change quantity or remove an item, or the total changes without explanation at the last step. |
| **3** | Works with a mouse only; drawer does not trap focus or close on Esc; shipping cost appears only at the final step; forced account creation. |
| **5** | Functional and keyboard-operable, but fees appear late, discount field dominates, and there is no clear empty-cart path. |
| **7** | Quantity and remove are obvious; subtotal, shipping estimate, and taxes explained before checkout; guest checkout; express pay options do not crowd out the main button; helpful empty state. |
| **10** | Everything at 7, plus saved info is not re-requested (3.3.7), login supports password managers and paste (3.3.8), errors are inline and specific, address autocomplete works, and the order confirmation restates what, when, and how to change it. |

## 6. Trust, policies & honesty

| Score | Anchor |
| :-: | :--- |
| **0** | Deceptive patterns: fake countdowns, invented reviews or "X people are viewing this", pre-ticked add-ons, hidden subscription, or no contact information. |
| **3** | No fake data, but policies are hard to find, contact is a form only, and surprise fees exist. |
| **5** | Policies exist and are linked in the footer; contact visible; some vague claims ("premium quality", "eco-friendly") with no specifics. |
| **7** | Shipping, returns, and contact reachable from PDP and cart; claims are specific and sourced; reviews (if any) are real and from a named provider; prices include or clearly state taxes and duties. |
| **10** | Everything at 7, plus plain-language policies with dates, transparent sustainability or materials claims with evidence, easy cancellation for subscriptions, privacy-respecting consent banner (reject as easy as accept). |

## 7. Accessibility (WCAG 2.2 AA)

Use [wcag-22-checklist.md](wcag-22-checklist.md) for the criteria.

| Score | Anchor |
| :-: | :--- |
| **0** | A core task (browse, add to cart, check out) is impossible by keyboard or screen reader. |
| **3** | Core tasks technically possible, but multiple failures: unnamed icon buttons, no focus indicator, contrast failures on price or buttons, unlabeled inputs. |
| **5** | Most controls named and focusable; a handful of contrast and target-size failures; heading structure messy; modals do not manage focus. |
| **7** | No known AA failures on core flows; focus visible and not obscured; targets at least 24x24; a few minor issues off the core path. |
| **10** | Everything at 7 across every sampled page, plus 44x44 targets on the purchase path, reduced-motion respected, live regions announce cart updates, and it has been checked with a screen reader, not only a script. |

## 8. Responsive & mobile ergonomics

| Score | Anchor |
| :-: | :--- |
| **0** | Horizontal scrolling or overlapping content at 375px on a core page; primary action unreachable. |
| **3** | No overflow, but cramped: tiny text, inputs zoom on focus, primary action sits under a cookie bar or chat bubble. |
| **5** | Works at 375 and 1280 but breaks at in-between widths (768, 1024) or at 320 (reflow, 1.4.10). |
| **7** | Clean at every tested width; primary action in thumb reach; inputs 16px+; nothing fixed covers more than it needs to. |
| **10** | Everything at 7, plus layouts that are designed (not just stacked) for each breakpoint, landscape works, and safe-area insets respected on notched phones. |

## 9. Performance & media

| Score | Anchor |
| :-: | :--- |
| **0** | Page takes so long or shifts so much that it is unusable; images fail to load. |
| **3** | Poor Core Web Vitals in field data (LCP over 4s, CLS over 0.25, or INP over 500ms), huge unoptimised images, many third-party scripts. |
| **5** | Needs improvement: LCP 2.5–4s, CLS 0.1–0.25, or INP 200–500ms; hero lazy-loaded; missing image dimensions. |
| **7** | Good Core Web Vitals (LCP 2.5s or less, INP 200ms or less, CLS 0.1 or less) or, without field data, a clean lab run; responsive images; dimensions set. |
| **10** | Everything at 7 with margin, plus modern formats, prioritised hero, fonts that do not shift, and third-party apps audited and justified. |

Core Web Vitals thresholds are the published "good" boundaries at the 75th percentile of page loads. Lab numbers from one session are a signal, not field data — label them as lab.
