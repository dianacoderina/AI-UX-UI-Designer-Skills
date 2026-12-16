# Voice and Microcopy Reference

*Part of the `brand-identity-system` skill. Read this in Phase 2 (sample headline and button copy on direction cards) and Phase 3 (writing the voice chart and microcopy section of the brief).*

Voice is the part of the identity people hear. In commerce it lives in tiny places: the button, the stock line, the empty cart, the error after a failed card. Those moments decide whether a brand feels considered or generated.

---

## 1. Voice vs. tone

| | Voice | Tone |
| :--- | :--- | :--- |
| What it is | The brand's stable personality | How that personality adapts to the moment |
| Changes? | Rarely | Constantly: celebration, apology, instruction |
| Example | "Warm, precise, unhurried" | Playful on the newsletter sign-up; calm and plain on a payment error |

A useful frame for tone is the Nielsen Norman Group's four dimensions: **formal to casual**, **serious to funny**, **respectful to irreverent**, **matter-of-fact to enthusiastic**. Place the brand on each, then note which moments may move and how far.

---

## 2. Voice chart (we are / we are not)

Fill one row per voice attribute. Three attributes is the sweet spot; five is the maximum.

| We are | We are not | Sounds like | Never sounds like |
| :--- | :--- | :--- | :--- |
| Warm | Saccharine | "Thanks for being here." | "OMG you're amazing!!" |
| Precise | Clinical | "Ships in 2 to 4 working days." | "Shipping timelines may vary based on numerous factors." |
| Unhurried | Passive | "Take your time. Your cart will be here." | "Hurry! Selling fast!" |

### Tone sliders (fill per brand)

```text
Formal        |----o-----|  Casual
Serious       |--o-------|  Funny
Respectful    |-o--------|  Irreverent
Matter-of-fact|---o------|  Enthusiastic
```

### Mechanics

| Decision | Choose one and record it |
| :--- | :--- |
| Capitalisation of buttons and headings | Sentence case (recommended) or Title Case |
| Person | "We" and "you", or third person |
| Contractions | Yes ("we'll") or no ("we will") |
| Numbers | Numerals for quantities and times ("3 left", "2 to 4 days") |
| Exclamation marks | Rationed: at most one per screen, never in errors |
| Emoji | Decide explicitly; never in errors, prices, or legal copy |
| Spelling locale | en-US, en-GB, etc. Be consistent ("colour" vs "color") |

---

## 3. Writing rules for interface copy

1. **Lead with the verb on buttons.** "Add to cart", "Choose size", "Track order". Not "Submit", "OK", "Click here".
2. **Button labels predict the result.** "Continue to shipping" beats "Next".
3. **Errors say what happened and how to fix it.** No blame, no codes as the headline.
4. **Specific beats clever.** A pun on a payment error is a broken promise.
5. **The visible label is in the accessible name.** WCAG 2.2 SC 2.5.3 Label in Name: if the button reads "Add to cart", its accessible name must contain "Add to cart" (for example, "Add to cart, Linen apron, size M").
6. **Do not rely on placeholder text as a label.** It disappears on input and often fails contrast.
7. **Write for scanning.** Front-load the important word: "Free returns within 30 days", not "We offer you the possibility of free returns...".
8. **Truth only.** Never invent reviews, ratings, counts, "people viewing", or timers.

---

## 4. Microcopy library for commerce moments

Three registers are given for each moment. Pick the column that matches the chosen direction, then adapt. Square brackets are variables, never invented data.

### Add to cart

| Moment | Warm craft | Editorial luxury | Crisp technical |
| :--- | :--- | :--- | :--- |
| Button | Add to cart | Add to bag | Add to cart |
| Variant not chosen | Choose a size first | Select a size | Select size to continue |
| Added (toast or drawer heading) | In your cart. Nice choice. | Added to your bag | Added: [product], [variant] |
| Added (secondary action) | Keep browsing | Continue shopping | Continue shopping |

### Stock

| Moment | Warm craft | Editorial luxury | Crisp technical |
| :--- | :--- | :--- | :--- |
| In stock | In stock, ready to ship | Available | In stock. Ships in [n] days |
| Low stock (true count only) | Only [n] left in this size | [n] remaining | [n] in stock |
| Out of stock (variant) | Sold out in [size]. Try [size]? | [Size] is unavailable | [Size]: out of stock |
| Back in stock alert | Tell me when it's back | Notify me | Email me when available |
| Alert confirmation | We'll email you once, when it's back. | You will be notified. | Alert set for [email] |

### Cart

| Moment | Warm craft | Editorial luxury | Crisp technical |
| :--- | :--- | :--- | :--- |
| Empty cart | Your cart is empty. Start with our [bestselling category]. | Your bag is empty. | Cart is empty. [Browse products] |
| Free-shipping progress (only if the threshold is real) | [amount] away from free shipping | Complimentary shipping from [amount] | Add [amount] for free shipping |
| Remove item | Remove | Remove | Remove |
| Remove confirmation | Removed. [Undo] | Item removed. [Undo] | Removed [product]. [Undo] |
| Checkout button | Checkout | Proceed to checkout | Checkout |

### Errors and validation

| Moment | Warm craft | Editorial luxury | Crisp technical |
| :--- | :--- | :--- | :--- |
| Card declined | Your card was declined. Check the details or try another card. Nothing was charged. | The payment did not go through. Please try another card. | Payment declined. Check card details or use another method. |
| Invalid email | That email looks incomplete. Try name@example.com | Please enter a valid email address. | Enter a valid email (name@example.com) |
| Required field | Please add your [field] | [Field] is required | [Field] required |
| Server error | Something went wrong on our side. Your cart is saved; please try again. | We could not complete this request. Please try again. | Request failed. Your cart is saved. Retry |
| Discount code invalid | That code didn't work. Check the spelling or its expiry date. | This code is not valid. | Code invalid or expired |

### Shipping and returns

| Moment | Warm craft | Editorial luxury | Crisp technical |
| :--- | :--- | :--- | :--- |
| Delivery estimate | Arrives [date range] | Delivered by [date] | Est. delivery: [date range] |
| Returns line | Free returns within [n] days. No fuss. | Complimentary returns within [n] days | Free returns, [n] days |
| Trust strip | Packed by hand in [city] | Gift-wrapped as standard | Tracked shipping on every order |

### Newsletter and account

| Moment | Warm craft | Editorial luxury | Crisp technical |
| :--- | :--- | :--- | :--- |
| Sign-up prompt | New pieces and studio notes, about once a month. | Private previews and new collections. | Product updates. No spam. Unsubscribe anytime. |
| Button | Sign me up | Subscribe | Subscribe |
| Success | You're in. Look out for our next note. | Thank you for subscribing. | Subscribed: [email] |
| Decline (pop-up) | No thanks | Close | Close |

Note the decline options. "No, I don't like saving money" style copy ("confirmshaming") is a deceptive pattern. Use a neutral "No thanks" or "Close".

---

## 5. Honest urgency

| Fake urgency (refuse) | Honest alternative |
| :--- | :--- |
| Countdown timer that resets on reload | A real end date: "Sale ends Sunday, 23:59 GMT" |
| "27 people are viewing this" (invented) | Omit, or show genuine data only if the platform provides it |
| "Only 2 left!" when stock is ample | Show low stock only below a real threshold, with the true count |
| Pre-ticked add-ons or insurance | Unticked, clearly priced options |
| "Last chance!" every week | Seasonal language only when the season is real |

Regulators treat several of these as deceptive; the US FTC's 2022 staff report *Bringing Dark Patterns to Light* documents many of them. Beyond compliance, fake urgency erodes trust that a brand identity is meant to build.

---

## 6. Banned phrases

Replace on sight. These read as template or generated copy.

| Banned | Why | Write instead |
| :--- | :--- | :--- |
| "Elevate your [anything]" | Generic AI-copy tell | Say what the product does: "Keeps coffee hot for 6 hours" (if true) |
| "Unlock", "Unleash", "Supercharge" | Hype verbs | Plain verbs: "Get", "Use", "Start" |
| "Seamless", "Effortless", "Next-level" | Empty adjectives | A concrete detail |
| "Curated for you" (when it isn't) | False personalisation | "Our bestsellers" or "New this week" |
| "Luxury" used to describe yourself | Telling, not showing | Material, origin, process details |
| "Submit", "Click here", "OK" | Says nothing about the outcome | Verb + object |
| "Oops!" / "Uh-oh!" on errors | Trivialises a real problem | State the problem and the fix |
| "We're sorry for any inconvenience" | Formulaic | Say what happened and what you did about it |
| "Trusted by thousands" (unverified) | Invented proof | Real, sourced proof or nothing |
| "In today's fast-paced world" | Filler | Delete the sentence |

---

## 7. Microcopy checklist

- [ ] Voice chart with 3 attributes, each with "we are not" and examples
- [ ] Tone sliders set; moments that may shift tone are listed
- [ ] Mechanics decided (case, person, contractions, numbers, emoji, locale)
- [ ] Every commerce moment in section 4 has approved copy
- [ ] No banned phrases; no fake urgency; decline options are neutral
- [ ] Button visible labels appear in their accessible names
