# Severity, Evidence & Effort — How a Finding Earns Its Place

*Part of [`ecommerce-ux-auditor`](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this in **Phase 4 (Prioritise)** and whenever you are unsure what severity to give a finding. A finding without evidence is an opinion; an opinion without a fix is a complaint. Neither goes in the report.

---

## Severity levels

| Level | Name | Definition | Test question |
| :-: | :--- | :--- | :--- |
| **P0** | Blocker | A customer cannot complete a core task (find, choose, add, pay), or the store deceives them, or a legal/accessibility barrier blocks a whole group of people. | "Does someone lose the sale, or their trust, every time?" |
| **P1** | High | The task is possible but slow, confusing, or error-prone for many people; or a clear WCAG 2.2 AA failure on a core page. | "Would a reasonable customer hesitate, mis-tap, or give up?" |
| **P2** | Medium | Noticeable friction or inconsistency off the core path, or an AA failure on a secondary page. | "Does it make the store feel less careful?" |
| **P3** | Polish | Taste, rhythm, microcopy, and craft improvements. No one is blocked. | "Would a design lead circle it in review?" |

**Severity is about impact, not effort.** A one-line fix can be P0. Effort is tracked separately.

### Escalation rules

- **Core path multiplier.** The same issue is one level more severe on home → PLP → PDP → cart → checkout than elsewhere.
- **Mobile multiplier.** If most traffic is mobile (ask in Phase 1), a mobile-only issue keeps its severity; do not discount it as "just mobile".
- **Deception is never below P1.** Fake urgency, invented reviews, pre-ticked add-ons, or hidden costs start at P1 and are P0 when they affect price or consent.
- **Keyboard trap on the purchase path is always P0.**

### Calibration examples

| Finding | Severity | Why |
| :--- | :-: | :--- |
| Add-to-cart button hidden behind a newsletter popup on mobile with no visible close | P0 | Blocks the core task. |
| Cart drawer cannot be closed with Esc and focus escapes behind it | P0 | Keyboard trap / lost focus on purchase path. |
| Countdown timer resets on reload | P1 (P0 if it gates a price) | Deceptive pattern. |
| Sold-out sizes look selectable, error appears only after tapping Add | P1 | Error-prone core task. |
| Sale price text at 2.95:1 contrast | P1 | AA failure (1.4.3) on PDP and PLP. |
| Shipping cost first shown at payment step | P1 | Late surprise fee on core path. |
| Filter chips 30x30 CSS px on mobile | P2 | Passes 2.5.8 (24px) but below 44px best practice on a frequent control. |
| Footer social icons 20x20 with no spacing | P2 | 2.5.8 failure off the core path. |
| Inconsistent product card crop ratios | P2 | Feels careless, slows scanning. |
| Three identical icon cards under the hero | P3 | Slop tell; no one is blocked. |
| "Click here" link text in the blog | P3 | Minor 2.4.4 concern off-path. |

---

## Evidence standard

Every finding carries **all** of these. If you cannot fill a field, you have not confirmed the finding yet.

| Field | What to write | Example |
| :--- | :--- | :--- |
| **ID** | Stable, sequential | `F-07` |
| **Where** | URL + CSS selector, or `file:line` for code audits | `/products/linen-shirt` · `.product-form__submit` or `sections/main-product.liquid:142` |
| **Width / state** | Viewport width and UI state | `375px, size drawer open` |
| **Screenshot** | File reference | `audit/screens/pdp-375-size.png` |
| **Observed** | What happens, in plain words | "Tapping XS (sold out) selects it; Add to bag then shows a red toast." |
| **Expected** | What a careful store does | "XS is visibly unavailable, announced as such, and offers 'Notify me'." |
| **Impact** | Who is hurt and how | "Mobile shoppers mis-select and abandon; screen reader users get no state." |
| **Criterion** | WCAG SC or heuristic, if any | `WCAG 4.1.2`, `Nielsen #5 Error prevention` |
| **Fix** | Specific change, ideally code-level | "Add `disabled` + `aria-disabled` to sold-out inputs; strike label; append '— sold out'." |
| **Effort** | S / M / L (below) | `S` |
| **Severity** | P0–P3 | `P1` |

### Evidence by audit mode

| Mode | Primary evidence | Secondary evidence |
| :--- | :--- | :--- |
| **Live URL** | Screenshots at each width, `audit-snippet.js` JSON, selector | Accessibility tree, Lighthouse / PageSpeed Insights |
| **Codebase** | `file:line`, the rendered output of a local dev server | Component props, theme settings, CSS tokens |
| **Screenshots only** | Annotated screenshot regions | Clearly mark every finding "visual only — not verified in DOM" |

---

## Effort sizing

| Size | Meaning | Typical examples |
| :-: | :--- | :--- |
| **S** | Under an hour; one file; no design decision needed | Add `aria-label`, fix a colour token, add `width`/`height`, remove `maximum-scale`. |
| **M** | Half a day; a few files or one component; small design decision | Rebuild variant selector states, add applied-filter pills, restyle focus ring system-wide. |
| **L** | Multiple days; cross-cutting or needs owner decisions, an app swap, or a platform setting | Replace a review app, redesign navigation, change checkout provider settings, image pipeline. |

## Prioritisation order

Sort the fix list by **severity, then effort**, so the first rows are the blockers you can clear fastest:

1. P0 · S → P0 · M → P0 · L
2. P1 · S → P1 · M → P1 · L
3. P2 · S (quick wins), then everything else.

Group findings that share one root cause (for example, a single `--color-muted` token behind twelve contrast failures) into **one** finding with a count. The report should read as a short list of decisions, not a long list of symptoms.
