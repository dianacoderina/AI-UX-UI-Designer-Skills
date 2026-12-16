# Capture Protocol & Research Ethics

*Part of [competitor-design-research](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this **before Step 2 (Capture)**, and again whenever you switch capture method. It covers the ethics line, folder layout, naming, widths, and how to capture with Playwright MCP, Chrome DevTools MCP, Firecrawl MCP, or the user's own screenshots.

---

## 1. The ethics line

Competitor research studies what any member of the public can see. It is never access, extraction, or imitation.

| Always | Never |
| :--- | :--- |
| Visit publicly accessible pages as an anonymous visitor | Sign in to someone else's account, or use credentials found anywhere |
| Stop at the first checkout or sign-up form | Submit payment, personal data, contact, or newsletter forms |
| Respect `robots.txt`, rate limits, and the site's terms of use | Bulk-scrape catalogues, prices, or images |
| Keep captures private to the project as research notes | Publish competitor screenshots or ship them in the product |
| Paraphrase copy in the deliverable | Reuse competitors' copy, photography, illustrations, icons, or code |
| Extract the **principle** ("price updates with variant") | Recreate the **pixels** ("same layout, same type, our logo") |
| Record the capture date and URL | Present a capture as current months later without re-checking |
| Note competitors' proof as claims | Repeat their review counts or awards as verified facts |
| Decline non-essential cookies when a banner appears | Accept tracking to "see more", or bypass paywalls, CAPTCHAs, or bot checks |

If a page needs a login, a CAPTCHA, or an age/region gate you would have to misrepresent yourself to pass: **stop, log it, and ask the user** whether they have legitimate access and want to provide their own screenshots.

## 2. Folder layout

```text
research/
├── scope.md                      # approved Step 1 scope
├── capture-log.md                # from templates/capture-log.md
├── scores.csv                    # brand,lens,score,note
├── observations.md               # one observation per line (Step 4)
└── captures/
    ├── glazehouse/
    │   ├── home-01-hero-375.png
    │   ├── home-01-hero-1440.png
    │   ├── pdp-02-variant-375.png
    │   └── ...
    └── northbeam-linen/
        └── ...
docs/
└── competitor-research.md        # final deliverable (templates/competitor-research.md)
```

Keep `research/captures/` out of any public repo or deploy. Suggest adding it to `.gitignore` if the project is public; ask before editing that file.

## 3. Naming convention

```text
research/captures/<brand-slug>/<flow>-<step>-<state>-<width>.png
```

| Part | Rule | Examples |
| :--- | :--- | :--- |
| `brand-slug` | lowercase, hyphenated | `kiln-and-co`, `northbeam-linen` |
| `flow` | one of: `home`, `collection`, `search`, `pdp`, `cart`, `checkout`, `pricing`, `onboarding`, `editorial` | `pdp` |
| `step` | two-digit order within the flow | `01`, `02` |
| `state` | short, descriptive | `hero`, `filters-open`, `variant-selected`, `oos`, `empty` |
| `width` | viewport width in px | `375`, `1440` |

Full-page captures append `-full`: `home-00-page-375-full.png`.

## 4. Widths and devices

| Width | Role | Required? |
| :--- | :--- | :--- |
| **375** | Baseline phone | Always |
| **1440** | Baseline desktop | Always |
| 320 | Small phone stress test | When mobile ergonomics is in scope |
| 768 | Tablet / large phone landscape | When the audience skews tablet |
| 1920 | Large desktop | When visual system is the main question |

Use the same widths for every brand. Device priority from Step 1 decides which width gets the deeper walkthrough.

## 5. What to log at each step

Every capture gets a line in `research/capture-log.md`:

| Field | Example |
| :--- | :--- |
| Brand / flow / step | Glazehouse / pdp / 02 |
| URL (path only is fine) | `/products/speckled-mug` |
| Width | 375 |
| Action taken | Tapped "Oatmeal" glaze swatch |
| Steps so far in this flow | 4 |
| Scroll depth to key control | 1.5 screens |
| Observation | Price did not change; image did |
| File | `pdp-02-variant-selected-375.png` |
| Captured (date) | 2026-12-16 |

## 6. Capture methods

Pick the first one available. Say which you used in the final doc's method section.

### A. Playwright MCP (preferred for repeatable walkthroughs)

[microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) · install: `claude mcp add playwright npx @playwright/mcp@latest`

Pattern per brand and flow:

1. Resize the browser to 375 wide (and later 1440).
2. Navigate to the entry URL.
3. Take an accessibility snapshot first: it reveals nav structure, labels, and control names cheaply.
4. Dismiss cookie banners choosing the most privacy-preserving option; log it as an `interruption`.
5. Take a screenshot (viewport, then full page where useful) and save with the naming convention.
6. Perform the next action (click, select variant), count the step, snapshot, screenshot.
7. Stop at hard stops. Close the page.

Tool names differ between versions; use whatever the server exposes for navigate, resize, snapshot, click, and screenshot.

### B. Chrome DevTools MCP (when you need measurement)

[ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)

Use it in addition to (or instead of) Playwright when the lens needs numbers:

- Viewport and device emulation for consistent widths
- Inspecting computed styles to identify type sizes and colours for the visual system lens
- Checking contrast and focus visibility for the accessibility signals lens
- Emulating `prefers-reduced-motion` for the delight & motion lens
- Performance traces if load feel is in scope (report what the trace shows; do not extrapolate)

### C. Firecrawl MCP (content and IA only)

[firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) · requires the user's own API key

Useful for turning a handful of public pages into clean markdown to compare **structure and copy patterns** (section order, nav labels, PDP spec headings). It does not show visual design. Keep requests to the pages in scope; do not crawl whole catalogues.

### D. Built-in browser tools of your agent environment

If your environment provides its own browser control, follow the same protocol: fixed widths, naming convention, hard stops, log every step.

### E. The user's own screenshots (no browser available)

Ask the user for captures and give them the exact shot list:

```text
For each brand, please send at 375 (phone) and 1440 (desktop):
1. Homepage first screen + full page
2. One collection page with filters open
3. One product page, first screen + after choosing a variant
4. Cart after adding one item
Name them like: glazehouse-pdp-02-375.png
Tell me the date you took them.
```

Score only what the screenshots show. Mark lenses you could not observe (motion, search behaviour, step counts) as not observed rather than guessing.

### F. Inspiration links and existing mood boards

Treat a pasted mood board as **input to scope**, not as research. Ask which items are competitors, which are aspirational, and which are just pretty. Pretty-only items stay out of the matrix.

## 7. Session hygiene

- Capture all brands within the same few days so the comparison is fair; record the range.
- Use a clean browser profile: no personal sign-ins, no ad-blocker differences between brands.
- Note your location/region if the site localizes content or prices.
- If a site is down or blocks automated access, log it and fall back to method E. Do not work around blocks.
