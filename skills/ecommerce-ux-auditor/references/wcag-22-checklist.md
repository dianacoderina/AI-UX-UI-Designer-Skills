# WCAG 2.2 AA — A Practical Checklist for Storefronts

*Part of [`ecommerce-ux-auditor`](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this when scoring **Dimension 7 (Accessibility)** or when a finding needs a success criterion (SC) number. This is not the full standard — it is the subset that breaks storefronts most often, phrased as things you can check. The normative text lives at [w3.org/TR/WCAG22](https://www.w3.org/TR/WCAG22/).

**Legend:** `Auto` = `scripts/audit-snippet.js` gives a signal · `Manual` = needs eyes, keyboard, or a screen reader · **New in 2.2** marks criteria added in WCAG 2.2.

---

## The 10-minute keyboard pass (do this first)

Unplug the mouse, start at the address bar, and press `Tab` through **home → PLP → PDP → add to cart → cart drawer → checkout button**.

- [ ] Every interactive element receives focus, in an order that matches the visual order.
- [ ] You can always see where focus is — and it is never hidden under a sticky header, cookie bar, or chat bubble.
- [ ] Menus, filter drawers, size guides, and the cart drawer open with `Enter`/`Space`, trap focus while open, close with `Esc`, and return focus to the button that opened them.
- [ ] You can choose a variant, change quantity, add to cart, and reach checkout without a mouse.
- [ ] Nothing moves, auto-advances, or times out before you can act.

If any of these fail on the purchase path, it is a **P0**.

---

## Perceivable

| SC | Name | What to check on a storefront | How |
| :-- | :--- | :--- | :-- |
| 1.1.1 | Non-text content | Product images have descriptive `alt` (colour, view); decorative images `alt=""`; icon buttons have names; no `alt="IMG_1234.jpg"`. | Auto + Manual |
| 1.2.2 | Captions (prerecorded) | Product and brand videos with speech have captions. | Manual |
| 1.3.1 | Info and relationships | Headings are real headings; price/original price relationship exposed (visually-hidden "Original price"/"Sale price"); size tables use `<th>`; form fields grouped (`fieldset`/`legend` for variant radios). | Auto (headings) + Manual |
| 1.3.2 | Meaningful sequence | DOM order matches visual order (watch CSS `order` and grid placement on PDP). | Manual |
| 1.3.4 | Orientation | Store works in portrait and landscape. | Manual |
| 1.3.5 | Identify input purpose | Checkout, account, and newsletter fields have correct `autocomplete` tokens (`email`, `given-name`, `postal-code`, `tel`, `cc-number`...). | Auto |
| 1.4.1 | Use of colour | Selected swatch, sale price, errors, and in-stock state are not shown by colour alone. | Manual |
| 1.4.3 | Contrast (minimum) | Text 4.5:1; large text (24px+, or 18.66px+ bold) 3:1. Hot spots: sale prices, muted grey copy, placeholder text, text on hero images, white text on light product photos. | Auto + Manual |
| 1.4.4 | Resize text | Page usable at 200% zoom; `maximum-scale=1` / `user-scalable=no` in the viewport meta is a failure risk. | Auto + Manual |
| 1.4.10 | Reflow | No two-dimensional scrolling at **320 CSS px** wide (equivalent to 1280px at 400% zoom). Data tables and carousels may scroll inside their own container. | Auto + Manual |
| 1.4.11 | Non-text contrast | 3:1 for input borders, button boundaries (when the button has no text-contrasting fill), focus indicators, swatch outlines, checkbox borders, icon-only controls. | Manual (use `contrast.py`) |
| 1.4.12 | Text spacing | No clipped text when line-height 1.5, letter-spacing 0.12em, word-spacing 0.16em are applied (fixed-height buttons and badges break). | Manual |
| 1.4.13 | Content on hover or focus | Mega-menus and tooltips can be dismissed with `Esc`, can be hovered without vanishing, and stay until dismissed. | Manual |

## Operable

| SC | Name | What to check on a storefront | How |
| :-- | :--- | :--- | :-- |
| 2.1.1 | Keyboard | All of the keyboard pass above. Custom swatches, quantity steppers, image zoom, and "quick add" are frequent failures. | Manual |
| 2.1.2 | No keyboard trap | Drawers and modals can be left with `Esc` or a close button; embedded widgets (reviews, chat) do not swallow focus. | Manual |
| 2.2.1 | Timing adjustable | Cart reservations or checkout timers can be extended, or are long enough to be irrelevant. | Manual |
| 2.2.2 | Pause, stop, hide | Auto-rotating announcement bars, hero sliders, and marquee text have a pause control or stop within 5 seconds. | Manual |
| 2.3.1 | Three flashes | No flashing sale banners. | Manual |
| 2.4.1 | Bypass blocks | Skip link to main content; landmarks (`header`, `nav`, `main`, `footer`). | Auto |
| 2.4.2 | Page titled | Unique `<title>` per product and collection. | Auto |
| 2.4.3 | Focus order | Opening a drawer moves focus into it; closing returns focus to the trigger. | Manual |
| 2.4.4 | Link purpose (in context) | "Shop now" ×6 going to different collections need distinct accessible names. | Auto + Manual |
| 2.4.6 | Headings and labels | Headings describe sections; labels describe fields ("Size", not "Select"). | Manual |
| 2.4.7 | Focus visible | Every focusable element has a visible indicator; no global `outline: none` without replacement. | Auto (hint) + Manual |
| 2.4.11 | Focus not obscured (minimum) — **New in 2.2** | A focused element is not **entirely** hidden by author content: sticky headers, sticky add-to-cart bars, cookie banners, chat bubbles, promo bars. Fix with `scroll-padding-top`/`-bottom` matching the sticky heights, and by not stacking overlays. | Auto (lists fixed/sticky layers) + Manual |
| 2.5.3 | Label in name | Visible text is part of the accessible name ("Add to bag" button is not `aria-label="Purchase"`). | Manual |
| 2.5.7 | Dragging movements — **New in 2.2** | Price range sliders and drag-to-reorder have a non-drag alternative (input fields or buttons). Carousels can be operated with buttons. | Manual |
| 2.5.8 | Target size (minimum) — **New in 2.2** | Targets at least **24x24 CSS px**, unless spaced so a 24px circle on each does not overlap another target, inline in text, or an equivalent control exists. Hot spots: swatches, steppers, close icons, filter checkboxes, footer social icons, carousel dots. **Best practice: 44x44** on the purchase path (Apple HIG; SC 2.5.5 is the AAA version). | Auto + Manual |

## Understandable

| SC | Name | What to check on a storefront | How |
| :-- | :--- | :--- | :-- |
| 3.1.1 | Language of page | `<html lang="en">` (or the correct language per market). | Auto |
| 3.2.1 / 3.2.2 | On focus / on input | Selecting a filter or variant does not unexpectedly navigate or submit, unless clearly explained. Currency selectors that reload on change need a warning or a submit button. | Manual |
| 3.2.6 | Consistent help — **New in 2.2** | Help (contact link, chat, FAQ) appears in the same relative place on every page. | Manual |
| 3.3.1 | Error identification | Errors say which field and what is wrong, in text. | Manual |
| 3.3.2 | Labels or instructions | Every field has a visible label — placeholder alone is not enough. | Auto |
| 3.3.3 | Error suggestion | "Enter a postcode like SW1A 1AA" rather than "Invalid input". | Manual |
| 3.3.4 | Error prevention (legal, financial) | Before an order is placed, people can review and correct it. | Manual |
| 3.3.7 | Redundant entry — **New in 2.2** | Information entered earlier in the same process is auto-filled or selectable: "Billing same as shipping", email carried from cart to checkout, details carried into account creation. | Manual |
| 3.3.8 | Accessible authentication (minimum) — **New in 2.2** | Login and checkout do not require a cognitive function test (remembering, transcribing, solving puzzles) without an alternative: allow paste and password managers, offer email links or passkeys; object-recognition CAPTCHAs are allowed at AA but still costly. | Manual |

## Robust

| SC | Name | What to check on a storefront | How |
| :-- | :--- | :--- | :-- |
| 4.1.2 | Name, role, value | Custom swatches, toggles, accordions, and drawers expose name, role, and state (`aria-pressed`, `aria-expanded`, `aria-checked`, `aria-disabled`). | Auto (names) + Manual |
| 4.1.3 | Status messages | "Added to cart", filter result counts, discount applied/failed, and form errors are announced without moving focus (`role="status"` / `aria-live="polite"`). | Manual |

> WCAG 2.2 removed **4.1.1 Parsing**. Do not cite it.

---

## Screen reader spot-check (15 minutes)

Use VoiceOver (macOS/iOS) or NVDA (Windows) on the PDP and cart only.

- [ ] Heading navigation (`VO+Cmd+H` / `H`) reveals a sensible outline with one `h1`.
- [ ] Price is read once, with sale and original prices distinguished.
- [ ] Variant group is announced with its label and the selected value; unavailable options say so.
- [ ] Add to cart announces success; cart count update is announced.
- [ ] Cart drawer is announced as a dialog with a name; closing returns you to the button.

## Fix patterns that clear the most failures

| Pattern | Clears |
| :--- | :--- |
| One `--focus-ring` token applied with `:focus-visible` to every interactive element | 2.4.7, part of 1.4.11 |
| `scroll-padding-top: var(--header-height)` and `scroll-padding-bottom: var(--sticky-bar-height)` on `html` | 2.4.11 |
| Darkening one `--color-muted` or `--color-sale` token | Most 1.4.3 failures |
| Native `<input type="radio">` inside `<fieldset>` for variants, styled with CSS | 1.3.1, 2.1.1, 4.1.2 |
| `min-width: 24px; min-height: 24px` (44px on the purchase path) on icon buttons, plus padding on swatches | 2.5.8 |
| A single `role="status"` region the theme writes cart and filter messages into | 4.1.3 |
| Correct `autocomplete` tokens and "same as shipping" default | 1.3.5, 3.3.7 |
