# Storefront Slop Tells — Catalogue & Replacements

*Part of [`ecommerce-ux-auditor`](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this when scoring **Dimension 1 (First impression)** and **Dimension 6 (Trust & honesty)**, and before writing any fix that touches copy or visuals. "Slop" is what happens when a template or a model fills space with the statistically average answer. It is not a moral failing; it is a missing decision. Every tell below names the decision that was skipped.

**How to use:** count tells per page. One or two is normal. Five or more on the home page caps Dimension 1 at 3. Any tell in the **Honesty** group is also a Trust finding (P1 minimum — see [severity-and-evidence.md](severity-and-evidence.md)).

---

## Visual tells

| Tell | Why it hurts | Replace with |
| :--- | :--- | :--- |
| Purple-to-indigo gradient blobs, glassmorphism cards, mesh gradients behind everything | Signals "AI startup", not "this brand". Fights product photography for attention and often breaks text contrast. | The brand's own 60/30/10 palette from real materials and packaging; flat surfaces that let product photos carry colour. |
| Three identical icon cards ("Fast shipping / Quality / Support") | Says nothing a customer can verify; every store has them. | Specific facts in a quiet row: "Ships in 2 business days from Leeds · 60-day returns · Organic linen, OEKO-TEX certified". |
| Emoji or sparkle icons as section markers | Reads as placeholder; inconsistent rendering across devices. | Typography hierarchy, a single custom mark, or nothing. |
| Stock lifestyle photos with no product in frame | Customer cannot see what they are buying; feels borrowed. | Real product in use, consistent lighting and crop ratio; credited if photographed by others. |
| AI-generated product or model images presented as real | Misrepresents the product (fit, colour, texture) and invites returns and distrust. | Real photography. If AI imagery is used for mood, label it and never use it for the product itself. |
| Mixed aspect ratios in a product grid | Grid jitters; looks unedited. | One ratio per grid (4:5 or 3:4 for apparel, 1:1 for objects) with `object-fit` and art-directed crops. |
| Every section a full-width hero with centred headline and button | No rhythm; page feels like slides. | Vary density: a full-bleed moment, then a tighter editorial grid, then a dense product row. |
| Inter/Poppins + rounded-2xl + drop shadow on everything | Default-kit look; nothing ownable. | A deliberate type pairing and radius/shadow scale from the brand system. |
| Scroll-triggered fade-up on every element | Delays reading, causes layout and focus issues, tires people. | One focal motion moment per page; respect `prefers-reduced-motion`. |
| Dark mode with low-contrast grey on charcoal | Fails 1.4.3; product colours look wrong. | Tested dark palette or none. |

## Copy tells

| Tell | Why it hurts | Replace with |
| :--- | :--- | :--- |
| "Elevate your everyday", "Unleash", "Discover the difference", "Crafted with passion" | Interchangeable with any competitor; zero information. | A specific claim only this store can make: material, maker, place, process, fit. |
| "Premium quality", "eco-friendly", "sustainable" with no evidence | Vague claims erode trust and may be legally risky in some markets. | Named materials, certifications, percentages the owner can prove, or remove. |
| Lorem-ipsum-shaped product descriptions (three adjectives, one benefit, repeat) | Customers cannot answer "will this fit / last / suit me?". | Size, fit, fabric weight, care, dimensions, what it pairs with — in plain sentences. |
| Every heading in Title Case With A Colon: The Subtitle | Template rhythm; hard to scan. | Sentence case, short headings that name the section. |
| Generic CTAs repeated ("Shop now" ×6) | Ambiguous for screen reader users (2.4.4) and for everyone else. | Specific labels: "Shop linen shirts", "See all sale knitwear". |
| Exclamation marks and "Hurry!" | Cheapens the brand; reads as pressure. | Calm, confident microcopy. |

## Honesty tells (also Trust findings)

| Tell | Why it hurts | Replace with |
| :--- | :--- | :--- |
| Invented ratings ("4.9 ★ from 1,240 reviews") with no review provider | Deceptive; may breach consumer-protection rules in many markets. | Real reviews from a named provider with dates — or no rating at all until there are reviews. |
| Fake testimonials with stock headshots or first-name-only quotes | Recognisable as fake; poisons every other claim. | Attributed quotes with permission, or none. |
| Countdown timers that reset on reload | Fake urgency; people notice. | Real end dates for real sales, stated as a date. |
| "17 people are viewing this", "Only 2 left!" computed randomly | Deceptive pattern. | Real low-stock messaging from inventory, or nothing. |
| "As seen in" logo walls with no actual coverage | Easy to check; damaging when caught. | Link to the actual article, or remove. |
| Pre-ticked add-ons (protection plans, donations) | Deceptive; adds cost without consent. | Unticked, clearly priced options. |
| Strike-through "original" prices that were never charged | Misleading pricing. | Strike-through only for genuine previous prices. |
| Invented statistics in copy ("Customers save 40%", "3x longer lasting") | Unverifiable; a model will happily make these up. | Remove, or replace with a sourced fact the owner confirms. |
| "Secure checkout" shield badges that are just images | Theatre; real security is the payment provider. | Accepted payment logos and a visible contact route. |

## Structure tells

| Tell | Why it hurts | Replace with |
| :--- | :--- | :--- |
| Popup on first load, then a cookie banner, then a chat bubble | Three dismissals before seeing a product; covers mobile CTAs. | One overlay at a time; delay marketing popups; keep chat off the PDP decision zone on mobile. |
| Mega-menu with 40 links and brand-poetry labels | Choice overload; customers cannot predict where things are. | 5–7 plain categories, sub-levels grouped by how people shop. |
| Infinite scroll on collections with the footer unreachable | Policies and contact become unreachable. | "Load more" button or pagination. |
| FAQ that answers questions no one asked | Filler that buries real answers (shipping, returns, sizing). | FAQ built from real support tickets. |
| Newsletter block on every section | Nagging; dilutes the one primary action. | One well-placed signup with a clear promise. |

---

## Quick self-test (30 seconds per page)

1. **Swap test** — replace the brand name with a competitor's. Still true? Generic.
2. **Proof test** — point at every number and claim. Who said it, where is the source? If no one knows, remove it.
3. **Squint test** — blur your eyes at 375px. Is the product and the primary action what stands out?
4. **Thumb test** — on a phone, can you reach "Add to cart" with one thumb before any overlay asks for something?

## Credits

The anti-slop vocabulary here builds on the community work credited in [guides/credits-and-attributions.md](../../../guides/credits-and-attributions.md), especially [Impeccable](https://github.com/pbakaus/impeccable) by Paul Bakaus, [Hallmark](https://github.com/Nutlope/hallmark) by Together AI, and [unslop-anything](https://github.com/erkamyaman/unslop-anything) by Erkam Yaman. The storefront-specific catalogue above is original to this skill.
