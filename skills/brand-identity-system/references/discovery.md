# Discovery Reference

*Part of the `brand-identity-system` skill. Read this in Phase 0 (pre-fill from existing material) and Phase 1 (asking the five questions and their follow-ups).*

Discovery is where taste is negotiated, not assumed. The goal is five honest answers, not fifty polite ones.

---

## 1. Before asking: read what already exists

If the user points to a site, repo, logo, or brand deck, read it first and **pre-fill** the five answers. Then ask the user to confirm or correct, which is faster and more respectful than asking from zero.

### From a live site or screenshots

| Look at | Extract | Pre-fills |
| :--- | :--- | :--- |
| Home hero and one PDP | Product type, price points, photography style | Q1 audience and tier, art direction |
| Headings and body text | Typefaces in use (browser DevTools, Computed panel, `font-family`) | Constraints, current type |
| Buttons, links, badges | Current accent and its contrast | Constraints, palette baseline |
| About page, footer, emails | Existing voice: formal, playful, technical | Q2 feel words (as they are today) |
| Primary CTA on mobile | What the site wants people to do | Q4 primary action |
| Shipping and returns copy | Promises the brand already makes | Trust strip, microcopy |

### From a code repository

| Check | Where | Why |
| :--- | :--- | :--- |
| Existing tokens or variables | `**/*.css` for `--`, `tailwind.config.*`, `@theme`, `settings_schema.json`, `theme.json` | Extend, do not duplicate |
| Fonts loaded | `<link>` tags, `@font-face`, `next/font`, Shopify `font_picker` settings | Constraint or migration |
| Framework and theme | `package.json`, `layout/theme.liquid`, `config/` | Decides the platform mapping in Phase 4 |
| Hard-coded hex values in components | Search for `#[0-9a-fA-F]{3,8}` | Size of the refactor; list in the brief |
| Dark mode support | `prefers-color-scheme`, `data-theme`, `dark:` classes | Q5 constraint |

### From a logo or brand deck

- Sample the logo colours, but do not assume the logo colour can be the CTA colour (see `color.md`, section 1).
- Note whether the wordmark is serif, sans, script, or custom-drawn; the display face should converse with it, not copy it.
- Record anything the user calls non-negotiable.

Present the pre-fill as a short table: *what I found, what I infer, confirm or correct*.

---

## 2. The five questions, why we ask, and smart follow-ups

Ask all five in one message, numbered, so the user can answer in one reply. Ask follow-ups only where an answer is vague; at most one round.

### Q1. Who is it for, and what do they buy or do?

*Include price tier: everyday, mid-market, premium, editorial luxury, craft or artisan.*

| Why we ask | Follow-ups when the answer is thin |
| :--- | :--- |
| Price tier sets density, whitespace, and type contrast more than any mood word. | "What does a typical order cost?" |
| Audience sets legibility needs (age, device, context). | "Where are they when they shop: phone on a commute, desktop at work?" |
| | "Who is the customer you'd love more of?" |

### Q2. Three words for how it should feel

*For example: warm, tactile, unhurried; or crisp, technical, high-contrast.*

| Why we ask | Follow-ups |
| :--- | :--- |
| These words become the direction-card names, the voice chart, and the test for every later choice. | If they give "modern, clean, premium" (they usually do): "Modern like a gallery or modern like a tech product? Clean like a pharmacy or clean like linen?" |
| | "Name one word it must never feel like." |

### Q3. One or two real-world references

*Brands, magazines, physical spaces, packaging, or screenshots. Not "like Apple".*

| Why we ask | Follow-ups |
| :--- | :--- |
| Specific references are compressed taste; they save rounds of guessing. | "What exactly do you like about it: the type, the colours, the photography, the calm?" |
| Physical references (a shop, a hotel, a book) often reveal more than websites. | "Is there a reference you like but that would be wrong for this brand?" |

If the user offers only competitors, suggest running `competitor-design-research` for a structured teardown.

### Q4. Primary conversion or action

*Add to cart on mobile, book a consultation, join a waitlist, explore a catalogue.*

| Why we ask | Follow-ups |
| :--- | :--- |
| The accent colour exists for this action; the type scale must keep it above the fold on a 375px screen. | "What is the second most important action?" |
| | "Is this mostly first-time visitors or returning customers?" |

### Q5. Hard constraints

*Existing logo, required colours, dark mode, platform (Shopify, Next.js, static), fonts already licensed, accessibility commitments.*

| Why we ask | Follow-ups |
| :--- | :--- |
| Constraints prune the direction space early; better now than after approval. | "Is dark mode required at launch, nice-to-have, or not wanted?" |
| Platform decides the token mapping in Phase 4. | "Any fonts you already pay for?" |
| | "Any markets or languages beyond English?" (affects glyph coverage) |

---

## 3. Handling common discovery situations

| Situation | Response |
| :--- | :--- |
| "Just pick for me." | Respect it, but still show three directions: one that matches what you inferred, one safer, one bolder. The user's reaction to concrete options is the discovery. Say so: "I'll pick, but reacting to three options takes you 30 seconds and saves us a redesign." |
| User answers only some questions | Pre-fill the rest with stated assumptions, marked **Assumed**, and proceed to direction cards. Ask them to flag any wrong assumption. |
| User sends a moodboard of ten conflicting references | Cluster them into two or three families, name each, and ask which family is closest. |
| "Make it like [famous brand]." | Ask what quality they admire, then translate that quality. Never clone a brand's palette, typeface, or layout. |
| Existing brand guidelines are provided | Switch to **extension mode**: audit the guidelines against WCAG 2.2 AA and the token structure, then propose only the missing pieces. Do not invent a new identity. |
| User wants a logo | This skill defines the system around a logo; it does not draw production logos. Offer a wordmark direction (typeface + spacing + case) and recommend a human designer for a mark. |
| User is in a hurry | Compress Phase 1 and 2 into one message: pre-filled answers plus three direction cards. Keep the gate. |

---

## 4. Discovery summary format

After answers arrive, restate them in one table before the direction cards. This is the contract.

| # | Question | Answer | Source |
| :--- | :--- | :--- | :--- |
| 1 | Audience and tier | Home cooks, mid-market, typical order around [amount] | User |
| 2 | Feel | Warm, tactile, unhurried. Never: precious | User |
| 3 | References | A ceramics studio's printed catalogue; a neighbourhood bakery | User |
| 4 | Primary action | Add to cart on mobile | User |
| 5 | Constraints | Shopify, existing wordmark in terracotta, light mode only at launch | User + site audit |
