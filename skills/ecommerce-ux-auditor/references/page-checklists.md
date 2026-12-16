# Page-by-Page Checklists

*Part of [`ecommerce-ux-auditor`](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this in **Phase 2 (Evidence capture)** for each page type in scope. Tick only what you have seen with your own eyes at the stated width. Anything you could not verify becomes "not checked", never "pass".

Each list is ordered roughly by impact. Items tagged **[a11y]** map to [wcag-22-checklist.md](wcag-22-checklist.md); items tagged **[slop]** map to [slop-tells.md](slop-tells.md).

---

## Contents

1. [Global (every page)](#1-global-every-page)
2. [Home](#2-home)
3. [Collection / PLP](#3-collection--plp)
4. [Search & search results](#4-search--search-results)
5. [Product detail page (PDP)](#5-product-detail-page-pdp)
6. [Cart drawer & cart page](#6-cart-drawer--cart-page)
7. [Checkout handoff](#7-checkout-handoff)
8. [Account & login](#8-account--login)
9. [Order confirmation](#9-order-confirmation)
10. [404, empty & error states](#10-404-empty--error-states)
11. [Popups, banners & overlays](#11-popups-banners--overlays)

---

## 1. Global (every page)

- [ ] Header: logo links home; cart shows count and has an accessible name that includes it ("Cart, 2 items"). **[a11y]**
- [ ] Skip link is the first focusable element and moves focus to `<main>`. **[a11y]**
- [ ] Sticky header does not cover focused elements or in-page anchor targets (`scroll-padding-top`). **[a11y 2.4.11]**
- [ ] Announcement bar is readable (contrast), dismissible if animated, and does not rotate faster than people can read. **[a11y 2.2.2]**
- [ ] Footer has shipping, returns, contact, privacy, and terms — with real content behind each link.
- [ ] `<html lang>` set; page `<title>` unique and descriptive. **[a11y]**
- [ ] No horizontal scroll at 320 / 375px. **[a11y 1.4.10]**
- [ ] Currency and language selectors are labelled, keyboard-operable, and do not reset the cart.
- [ ] Consistent button styles: one primary style per screen; links look like links.

## 2. Home

- [ ] Above the fold at 375px: what is sold, for whom, and one primary action. Real product visible. **[slop]**
- [ ] Headline is specific to this brand (try swapping in a competitor's name — if it still works, it is generic). **[slop]**
- [ ] Hero image is not lazy-loaded, has dimensions, and is sized for mobile. (Performance)
- [ ] Carousels/sliders: pause control, no auto-advance faster than reading speed, keyboard arrows, visible position. **[a11y 2.2.2]**
- [ ] Featured collections link to real, non-empty collections.
- [ ] Social proof is real, attributed, and dated — or absent. No invented counts. **[slop]**
- [ ] Newsletter block states what people get and how often.
- [ ] No "icon soup": feature rows use real product facts (materials, delivery days, return window) instead of generic icons. **[slop]**

## 3. Collection / PLP

- [ ] Page has an `<h1>` naming the collection; optional short description that helps choose, not SEO filler.
- [ ] Product cards: consistent aspect ratio, full name (2-line clamp max), price, sale price with original struck and labelled for screen readers. **[a11y]**
- [ ] Sale price colour passes 4.5:1 — red/coral on white often fails. **[a11y 1.4.3]**
- [ ] Badges are honest and consistent ("Sold out", "New", "Low stock" only if true and computed).
- [ ] Swatches on cards (if any) have names, 24px+ targets, and change the image. **[a11y 2.5.8]**
- [ ] Filters reflect how people choose for this category (size, colour, fit, material, availability, price).
- [ ] Mobile filter drawer: opens with a labelled button, traps focus, closes with Esc and a visible close, shows a "Show N results" action. **[a11y]**
- [ ] Applied filters appear as removable pills plus "Clear all"; result count updates and is announced (live region). **[a11y 4.1.3]**
- [ ] Sort options are sensible and the default is explained if it is not "Featured".
- [ ] Filter/sort state is in the URL; back button returns to the same scroll position.
- [ ] Pagination or "Load more" is keyboard reachable; infinite scroll does not trap the footer.
- [ ] Empty collection or zero filter results: a helpful message and a way back.

## 4. Search & search results

- [ ] Search is visible on mobile (icon with label, or field) — not buried in the menu.
- [ ] Search input has a label, `type="search"`, 16px+ font, and a submit control with a name. **[a11y]**
- [ ] Predictive suggestions are keyboard-navigable and announced (combobox pattern). **[a11y]**
- [ ] Common typos and synonyms return results (try a misspelling of the top product).
- [ ] Zero results: shows the query, suggests alternatives or popular collections, never a dead end.
- [ ] Results page can be filtered and sorted like a collection.

## 5. Product detail page (PDP)

**Decision zone (above the fold at 375px)**

- [ ] Product title is the `<h1>`; price directly below; sale price and unit price clear.
- [ ] Taxes/duties wording is accurate for the market ("Tax included" or "Taxes calculated at checkout").
- [ ] Variant selectors are real radios/selects (or correct ARIA), labelled ("Size", "Colour"), with the selected value visible in text. **[a11y]**
- [ ] Unavailable variants are visibly and programmatically unavailable (`disabled` / `aria-disabled`), and say why ("Sold out — notify me"). **[a11y 4.1.2]**
- [ ] Colour swatches have names, not just colour; selected state is not colour-only. **[a11y 1.4.1]**
- [ ] Add to cart is the most prominent action, 44px tall, text contrast 4.5:1 and button boundary 3:1 against the page. **[a11y 1.4.11]**
- [ ] Quantity stepper buttons are named ("Decrease quantity") and 24px+ (44px preferred). **[a11y 2.5.8]**
- [ ] Clear feedback on add: drawer opens or a status message is announced; button does not just silently change. **[a11y 4.1.3]**
- [ ] Express pay buttons (Shop Pay, Apple Pay) do not visually outrank the main add-to-cart unless the owner chose that.

**Supporting information**

- [ ] Shipping cost/threshold, delivery estimate, and returns window within one tap of the button — not only in the footer.
- [ ] Size guide is specific to the product, opens accessibly, and works on mobile (tables scroll inside a container).
- [ ] Materials, care, dimensions in plain language; accordions use `<button aria-expanded>` or `<details>`. **[a11y]**
- [ ] Gallery: thumbnails named, swipe on mobile, zoom works by touch and keyboard; video has captions and no autoplay with sound. **[a11y 1.2.2]**
- [ ] Image `alt` describes the product view ("Linen shirt in sage, back view"), not the filename. **[a11y 1.1.1]**
- [ ] Reviews: real, from a named provider, with dates; average and count match the list; no review stars on products with zero reviews. **[slop]**
- [ ] Sticky add-to-cart bar on mobile does not cover content, the cookie bar, or focused fields. **[a11y 2.4.11]**
- [ ] Selecting a variant updates image, price, availability, and URL.
- [ ] Recommendations ("You may also like") are relevant and do not push the decision zone down.

## 6. Cart drawer & cart page

- [ ] Drawer opens with focus moved inside, traps focus, closes on Esc, close button named and 24px+, focus returns to the trigger on close. **[a11y 2.4.3]**
- [ ] Each line item shows image, name, variant, unit price, quantity, line total.
- [ ] Quantity change and remove are obvious, named, and announce the new subtotal (live region). **[a11y 4.1.3]**
- [ ] Subtotal visible; shipping estimate or free-shipping threshold explained honestly; taxes explained.
- [ ] Discount code field is collapsed or secondary so it does not send people off to hunt for codes.
- [ ] Upsells are relevant, few, and do not push the checkout button below the fold.
- [ ] No pre-ticked add-ons (insurance, donations, gift wrap). **[slop / trust]**
- [ ] Checkout button visible without scrolling in the drawer at 375 x 667.
- [ ] Empty cart: friendly message plus a path back (popular collections, search).
- [ ] Cart persists across reloads and between drawer and full cart page.

## 7. Checkout handoff

Hosted checkouts (Shopify, many payment providers) are often out of your control. Audit what you *can* change and note the rest.

- [ ] Total at checkout matches what the cart promised (no surprise shipping, fees, or duties).
- [ ] Guest checkout available; account creation offered after purchase, not forced before.
- [ ] Fields use correct `type`, `inputmode`, and `autocomplete` so browsers and password managers fill them. **[a11y 1.3.5]**
- [ ] Information already entered (email, shipping address) is not asked for again — billing defaults to "same as shipping". **[a11y 3.3.7]**
- [ ] Errors are inline, specific, and announced; the form does not clear on error. **[a11y 3.3.1, 3.3.3]**
- [ ] Delivery options state cost and realistic dates.
- [ ] Trust signals near payment are real (payment logos the store accepts, contact) — no fake "secure" badges. **[slop]**
- [ ] Branding carries into checkout (logo, colours) so the handoff does not look like a different site.

## 8. Account & login

- [ ] Login works with password managers and paste; no blocking of paste into password fields. **[a11y 3.3.8]**
- [ ] No cognitive function test (puzzle CAPTCHA, memorised characters) without an alternative such as email link or passkey. **[a11y 3.3.8]**
- [ ] "Show password" toggle is named and keyboard-operable.
- [ ] Errors do not reveal whether an email exists, and are announced. **[a11y]**
- [ ] Order history shows status, tracking, and a clear returns path.
- [ ] Address book and saved payment can be edited and deleted.

## 9. Order confirmation

- [ ] Restates what was ordered, total paid, delivery address, and expected date.
- [ ] Explains what happens next (confirmation email, tracking) and how to change or cancel.
- [ ] Offers account creation with the details already entered (no re-entry). **[a11y 3.3.7]**
- [ ] No aggressive upsell before the confirmation details.

## 10. 404, empty & error states

- [ ] 404 has a human message, search, and links to top collections; it returns HTTP 404.
- [ ] Empty states (cart, wishlist, search, filters, order history) each offer a next step.
- [ ] Error messages say what happened and what to do, in the brand voice, without blame.
- [ ] Out-of-stock product pages stay live with alternatives instead of 404.
- [ ] Loading states use skeletons that match final layout (no layout shift).

## 11. Popups, banners & overlays

- [ ] No popup on first load before people see the product; delay or exit-intent at most. Never on mobile PDP before add-to-cart.
- [ ] Every popup has a visible, named close button (24px+), closes on Esc, and returns focus. **[a11y]**
- [ ] Popup does not cover more of the mobile screen than needed; no full-screen interstitials on entry.
- [ ] Cookie banner: "Reject" is as easy as "Accept"; banner does not cover the add-to-cart or checkout button. **[a11y 2.4.11]**
- [ ] Chat bubble does not cover the sticky add-to-cart, cart checkout button, or pagination on mobile.
- [ ] Discount popup terms are honest (no fake spin-to-win odds, no countdown that resets). **[slop]**
- [ ] Only one overlay at a time; stacking a cookie bar, popup, and chat on the first screen is a P1 on mobile.
