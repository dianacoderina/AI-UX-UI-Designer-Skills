# Flow Checklists

*Part of [competitor-design-research](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this during **Step 2 (Capture)** for every flow in the approved scope. Each checklist says what to capture, what to count, and what to notice. Record answers in the capture log (`templates/capture-log.md`), not in your head.

**Hard stops for every flow:** never sign in to anyone else's account, never submit payment or personal details, never complete an order, never submit contact or newsletter forms. When a flow reaches one of those points, capture the screen, log `STOP: <reason>`, and move on.

---

## Contents

| Flow | Use when the question is about |
| :--- | :--- |
| [A. Homepage storytelling](#a-homepage-storytelling) | First impression, brand story, section order |
| [B. Collection & filtering](#b-collection--filtering) | Browsing, range presentation, finding a fit |
| [C. Search](#c-search) | Intent-driven shoppers, catalogue size |
| [D. PDP & variant selection](#d-pdp--variant-selection) | Decision moment, specs, proof |
| [E. Cart](#e-cart) | Add-to-cart feedback, upsell, cost clarity |
| [F. Checkout handoff](#f-checkout-handoff) | Last visible step before payment |
| [G. SaaS onboarding & pricing](#g-saas-onboarding--pricing) | Sign-up flows, plan choice, first-run |
| [H. Content & editorial](#h-content--editorial) | Journals, guides, lookbooks feeding commerce |

---

## How to count steps

Use the same counting rule for every brand or the numbers mean nothing:

- **1 step** = one deliberate click or tap that changes what the user sees (page load, drawer open, variant select).
- Scrolling is not a step, but record **scroll depth** to reach the key control (for example "1.5 screens at 375").
- Dismissing a pop-up **is** a step, logged as `interruption`.
- Record step counts separately at 375 and 1440.

---

## A. Homepage storytelling

**Capture:** first screen, full page, at 375 and 1440. Note any pop-up and the second it appears.

- [ ] Section order, top to bottom, as a list (hero, categories, bestsellers, story, reviews, newsletter, footer)
- [ ] Number of sections before the first product appears
- [ ] Hero: product shown, in use, or abstract?
- [ ] CTAs above the fold (count per width)
- [ ] Where shipping, returns, or guarantees are first mentioned
- [ ] Is there a narrative (problem, maker, material, outcome) or a catalogue dump?
- [ ] Interruptions: newsletter modal, cookie banner, chat widget (timing and how intrusive)

**Notice:** repetition across brands in section order. If every competitor runs hero, three categories, bestsellers, newsletter, that order is a table stake, and breaking it is a deliberate bet.

## B. Collection & filtering

**Capture:** default collection view, filters open, filters applied, empty-result state if reachable.

- [ ] Products per row at 375 and 1440
- [ ] Filter pattern: sidebar, top bar, drawer, sheet
- [ ] Filter types: size, colour, price, material, use, availability
- [ ] Applied filters visible as removable chips?
- [ ] Result count shown and updated live?
- [ ] Sort options and the default sort
- [ ] Product card content: image count on hover/swipe, swatches, price, badge, rating
- [ ] Pagination, load-more, or infinite scroll; does back-navigation keep position?
- [ ] Zero-results state: helpful next step or dead end?

**Notice:** whether filters match how buyers describe their need ("for small kitchens") or how the warehouse describes stock ("SKU type").

## C. Search

**Capture:** search open, autocomplete with a partial query, results page, a typo query, a zero-result query.

- [ ] Search entry: visible field, icon only, or hidden in menu?
- [ ] Autocomplete: products, categories, suggestions, recent searches?
- [ ] Typo tolerance (try one realistic misspelling)
- [ ] Synonym handling (try a customer word versus the catalogue word)
- [ ] Zero-results recovery: suggestions, popular items, contact?

**Notice:** search quality is invisible on the homepage but decisive for returning buyers. Log the exact queries you used so the comparison is fair.

## D. PDP & variant selection

**Capture:** first screen at 375 and 1440, each variant state, gallery open, reviews section, size/spec guide, sticky elements while scrolling.

- [ ] Above the fold at 375: title, price, primary image, variant selector, add-to-cart. Which are missing?
- [ ] Gallery: count, zoom, video, in-use versus isolated shots, scale reference
- [ ] Variant UI: swatches, buttons, dropdown; labelled with text, not colour alone?
- [ ] Price and image update with variant without reload?
- [ ] Out-of-stock variant behaviour: disabled, hidden, notify-me
- [ ] Specs: dimensions, materials, care, compatibility. Where and how scannable?
- [ ] Shipping and returns on the PDP itself?
- [ ] Reviews: summary near the title, detail lower; photo reviews; filtering
- [ ] Sticky add-to-cart on mobile? What does it show?
- [ ] Cross-sell placement and count

**Notice:** the single question a buyer must answer before buying (size? colour accuracy? dishwasher safe?) and how many steps each brand takes to answer it.

## E. Cart

**Capture:** add-to-cart feedback, cart drawer or page, quantity change, remove item, empty cart.

- [ ] Feedback pattern: drawer, toast, redirect, nothing
- [ ] Line item shows variant, image, and per-item price?
- [ ] Quantity and remove controls: size and clarity on 375
- [ ] Shipping cost or free-shipping threshold shown? Progress bar?
- [ ] Upsell placement and count
- [ ] Discount code field prominence (a prominent empty field can send buyers off to search for codes)
- [ ] Empty cart: helpful next step or blank?
- [ ] Clicks from cart to checkout

## F. Checkout handoff

**Capture:** the first checkout screen only. **Do not enter any data. Do not proceed past the first screen.**

- [ ] Guest checkout offered, or account forced?
- [ ] Express payment options visible (note brand names of wallets as displayed; do not test them)
- [ ] Is the checkout visually continuous with the store or a hard switch?
- [ ] Order summary visible on mobile, or collapsed?
- [ ] Trust content repeated (returns, secure payment) or dropped?

Log `STOP: checkout entry, no data entered` and close the tab.

## G. SaaS onboarding & pricing

**Capture:** pricing page at both widths, plan comparison, first screen of sign-up. Only proceed past sign-up if the user has provided **their own** test account or explicitly approves creating one; otherwise stop at the first form.

- [ ] Number of plans; is a plan highlighted as recommended?
- [ ] Monthly/annual toggle default
- [ ] Feature comparison: table, list, or accordions
- [ ] Free trial: card required? (as stated on the page)
- [ ] Sign-up fields count on the first screen
- [ ] SSO options shown
- [ ] Time-to-value promise ("set up in minutes") stated? Note as a claim, not a fact
- [ ] If onboarding is observable (via the user's own account or a public demo): steps to first meaningful action, empty states, checklists, tours

## H. Content & editorial

**Capture:** journal or guide index, one article, any shoppable story.

- [ ] Content types: guides, lookbooks, maker stories, recipes, care
- [ ] Do articles link to products, and how (inline, carousel, end card)?
- [ ] Does editorial appear in the main nav or only the footer?
- [ ] Freshness: visible publish dates? (record, do not judge from the date alone)

**Notice:** editorial is often where small brands can outgun larger ones. Record depth, not just presence.
