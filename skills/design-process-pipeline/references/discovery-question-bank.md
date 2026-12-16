# Discovery Question Bank

*Stage 1 reference for the [design-process-pipeline](../SKILL.md). Built on Matt Pocock's [`grill-me`](https://github.com/mattpocock/skills) idea: interview relentlessly until the plan is unambiguous, but do it kindly and with a recommendation in hand.*

Read this when starting Stage 1, or the merged grill in Sprint mode. Use the **core set** for every project, then add the section for the project type. Never ask every question here. Pick the ones whose answers would change the design.

---

## How to ask

| Rule | Why |
| :--- | :--- |
| **3 to 5 questions per batch** | Large batches get skimmed and half-answered |
| **Highest leverage first** | Audience and core job change everything downstream; footer links change nothing |
| **Every question carries a recommended default** | The person can reply "defaults are fine" and you can still move |
| **Give the reason in one line** | It shows what the answer will change and invites a better answer |
| **Do not ask what you can read** | Check the repo, the existing site, and supplied links first |
| **Push back once on vague answers** | Then offer a concrete default instead of looping |
| **Number questions across batches** | "Q7: yes" is easier than quoting |
| **Stop when the brief can be written without guessing** | Usually two to four batches. A fifth batch is a smell |

### Question format

```text
Q4. What should a first-time visitor do within 10 seconds of landing?
    Recommended: open a collection from the hero. Most traffic is new and browsing.
    Changes: hero composition, primary CTA label, above-the-fold priority stack.
```

### Turning vague answers into decisions

| They say | You ask | Default to offer |
| :--- | :--- | :--- |
| "Everyone" | "Who would be most disappointed if this disappeared?" | The narrowest group that pays or converts |
| "Modern and clean" | "Name three words it should feel like, and three it must never feel like" | Two references per adjective |
| "Like Apple" | "Which part: the restraint, the product photography, or the type?" | Restraint and photography; not the scroll choreography |
| "Mobile and desktop equally" | "Where does traffic come from today, and on which device do people buy?" | Mobile-first unless analytics say otherwise |
| "We'll figure out content later" | "Who writes it, and by when? What do we design with until then?" | Labelled placeholders plus a content deadline in the brief |
| "Just make it convert" | "Convert to what, measured where?" | One primary action per page, named in the brief |

### Logging

Write answers into `docs/decision-log.md` (see [templates/decision-log.md](../templates/decision-log.md)) after each batch, not at the end. Mark each as:

- `answered` — the person gave a specific answer
- `default, accepted` — they explicitly accepted your recommendation
- `default, unconfirmed` — no answer; you are proceeding on the default and will surface it at the gate

---

## Core set (every project)

| # | Question | Recommended default |
| :- | :--- | :--- |
| C1 | Who is the primary user, and what state are they in when they arrive (rushed, curious, comparing, returning)? | One primary persona described by situation, not demographics |
| C2 | What is the single most important task they must complete? | The task tied to revenue or retention |
| C3 | What does success look like in numbers you can actually observe? | One primary signal (conversion, sign-up, task completion) and one guardrail |
| C4 | What device and context dominate? | Mobile, one-handed, intermittent attention |
| C5 | What already exists that we must keep (brand, components, URLs, content)? | Keep URLs and brand marks; everything else is negotiable |
| C6 | What is explicitly out of scope for v1? | Accounts, blog, localization, unless named |
| C7 | Who supplies copy, photography, and data, and are they real yet? | Placeholders clearly labelled; real assets before Stage 7 |
| C8 | What are the hard constraints: framework, hosting, CMS, deadline, accessibility commitments? | Existing stack, WCAG 2.2 AA |
| C9 | Name two sites you admire and one you never want to resemble. What specifically? | Treat the "never" site as a slop guard source |

---

## E-commerce storefront

| # | Question | Recommended default |
| :- | :--- | :--- |
| E1 | How many products, and how many collections? | Under 50: skip complex filtering; 50 to 500: facet filters; 500+: search-led |
| E2 | Do products have variants (size, color, material)? How many per product? | Swatches for color, buttons for size, dropdown only above ~8 options |
| E3 | Are items stocked, made to order, or one-of-a-kind? | Show lead time wherever price appears if not stocked |
| E4 | What are shipping costs, speed, and thresholds? | Show threshold progress in the cart drawer |
| E5 | What is the returns policy in one sentence? | Link it beside Add to cart and in the cart |
| E6 | Which platform (Shopify, WooCommerce, custom, headless)? | Respect the platform's checkout; do not redesign hosted checkout |
| E7 | Do you have real reviews? How many, and from where? | If none, omit the section; never invent |
| E8 | What is the average order value and typical basket size? | Drives cross-sell and cart drawer design |
| E9 | Is there a sale, subscription, bundle, or gift flow? | Out of scope for v1 unless named |
| E10 | How are product photos shot: consistent backgrounds and ratios? | One aspect ratio across the grid, chosen from real photos |

## PDP and cart (Sprint focus)

| # | Question | Recommended default |
| :- | :--- | :--- |
| P1 | What does a shopper need to know before Add to cart that they are missing today? | Price, variant, availability, delivery estimate, returns |
| P2 | Which variant is selected by default, and can a sold-out variant be selected? | First in-stock variant; sold-out visible, disabled, and explained |
| P3 | Cart drawer or cart page? | Drawer on add, with a full cart page fallback |
| P4 | What happens after Add to cart: drawer, toast, or inline confirmation? | Drawer with the item, subtotal, and checkout button |
| P5 | Are there upsells or cross-sells? Who chooses them? | At most one row, merchant-curated, below the primary action |
| P6 | Which trust content exists and is true (secure payment, guarantees, real reviews)? | Only what is verifiable |
| P7 | What are the error cases: stock changes, quantity limits, failed add? | Inline, specific messages next to the control |

## Marketing or landing page

| # | Question | Recommended default |
| :- | :--- | :--- |
| L1 | What one action should this page drive? | One primary CTA, repeated at most twice |
| L2 | Where does traffic come from, and what did they just see? | Match the ad or post message in the hero |
| L3 | What objection stops people from acting? | Address the top objection directly above the second CTA |
| L4 | What proof is real: logos with permission, quotes with names, numbers with sources? | Use only what can be sourced |
| L5 | Is there a product visual, or are we explaining something abstract? | Real product screenshot or photo over illustration |
| L6 | How long does a reader need to decide? | Short page for known offers; longer for new categories |
| L7 | One focal moving moment, or none? | One, or none |

## SaaS dashboard

| # | Question | Recommended default |
| :- | :--- | :--- |
| D1 | What decision does the user make from this dashboard, and how often? | Daily triage; design for scanning |
| D2 | Which 3 numbers matter most, and compared to what? | Each metric shows a comparison (period, target) |
| D3 | What are typical and extreme data volumes (rows, series, empty accounts)? | Design empty, typical, and 10x states |
| D4 | Roles and permissions: who sees what? | Hide what a role cannot act on; do not disable silently |
| D5 | Desktop-only, or must it work on a phone? | Read-only on mobile, full on desktop |
| D6 | Real-time, near real-time, or daily? | Show "last updated" time explicitly |
| D7 | What actions start from the dashboard? | Primary action per widget, max one |
| D8 | Density preference: comfortable or compact? | Comfortable default, compact toggle if power users exist |

## Onboarding flow

| # | Question | Recommended default |
| :- | :--- | :--- |
| O1 | What is the "first value" moment, and how many steps away is it today? | Reach it in the fewest steps; defer everything else |
| O2 | Which fields are truly required to start? | Email only; ask the rest in context later |
| O3 | Can users skip or resume? | Skippable steps, progress saved |
| O4 | Is there an empty product state after onboarding? | Design it with a sample or a single next action |
| O5 | Social sign-in, email, or both? | Whatever the auth stack already supports |
| O6 | What errors are common (taken email, invalid invite, expired link)? | Inline, specific, recoverable |
| O7 | Should onboarding personalize the product? | Only if the answer visibly changes what they see next |

## Portfolio or personal site

| # | Question | Recommended default |
| :- | :--- | :--- |
| F1 | Who must be impressed, and what should they do next (hire, contact, buy)? | One audience, one contact action |
| F2 | How many projects, and which three are the strongest? | Three to six, strongest first |
| F3 | Case studies or gallery? | Case studies for UX, gallery for visual work |
| F4 | What is the point of view in one sentence? | Placed in the hero, in the owner's own words |
| F5 | Any NDA limits on imagery? | Blurred or abstracted visuals with clear labels |
| F6 | How personal should the voice be? | First person, specific, no buzzwords |

---

## Ending the grill

Before the gate, present:

```text
Discovery summary
1. Audience: tea enthusiasts on mobile, arriving from Instagram
2. Core job: find a piece they love and buy it with confidence about lead time
3. Success signal: add-to-cart rate on PDP; guardrail: returns
4. Constraints: Shopify, 40 products, made to order (2 to 3 weeks)
5. Non-goals: blog, accounts, subscriptions

Unconfirmed defaults: Q8 (cart drawer over page), Q11 (no reviews section)
Confirm or correct, and I will write the brief.
```
