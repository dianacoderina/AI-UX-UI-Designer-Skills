# Capture Log: [Project name]

> Save as `research/capture-log.md`. One row per capture. Fill as you go, never from memory afterwards.
> Protocol: `references/capture-protocol.md` · Flow checklists: `references/flow-checklists.md`

| | |
| :--- | :--- |
| **Capture window** | YYYY-MM-DD to YYYY-MM-DD |
| **Method** | Playwright MCP / Chrome DevTools MCP / Firecrawl MCP / user screenshots |
| **Widths** | 375, 1440 (+ any extras from scope) |
| **Browser profile** | Clean, signed out, non-essential cookies declined |
| **Region / currency** | e.g. EU / EUR |

---

## Brand: [Brand name] · `[brand-slug]` · [direct / indirect / aspirational / analog]

Entry URL: `https://...`

### Flow: [home / collection / search / pdp / cart / checkout / pricing / onboarding / editorial]

| # | Width | Path | Action | Steps | Scroll to key control | Observation | File |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| 01 | 375 | `/` | Landed; declined cookies (interruption) | 1 | - | Hero promise generic; 2 CTAs | `home-01-hero-375.png` |
| 02 | 375 | `/collections/mugs` | Tapped "Shop mugs" | 2 | - | 2 per row; filter in drawer | `collection-01-default-375.png` |
| 03 | 375 | `/products/...` | Tapped first product | 3 | 1.5 screens | Swatches below fold | `pdp-01-first-screen-375.png` |
| 04 | 375 | `/products/...` | Selected variant | 4 | - | Image changed, price did not | `pdp-02-variant-selected-375.png` |
| 05 | 375 | `/cart` | Added to cart | 5 | - | Drawer opens, threshold bar | `cart-01-drawer-375.png` |
| 06 | 375 | `/checkout` | Opened checkout | 6 | - | STOP: checkout entry, no data entered | `checkout-01-entry-375.png` |

**Flow summary (375):** steps to cart: __ · steps to checkout entry: __ · interruptions: __

**Flow summary (1440):** steps to cart: __ · steps to checkout entry: __ · interruptions: __

### Not observed / blocked

| Item | Reason |
| :--- | :--- |
| e.g. Search typo handling | Search requires login |

---

<!-- Copy the Brand block for each competitor. -->

## Stops and exceptions log

| Date | Brand | What happened | What we did |
| :--- | :--- | :--- | :--- |
| | | e.g. Bot check on PDP | Stopped; asked user for screenshots |
