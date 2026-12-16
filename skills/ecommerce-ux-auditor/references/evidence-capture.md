# Evidence Capture — Screens, Snippet, Code

*Part of [`ecommerce-ux-auditor`](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this at the start of **Phase 2 (Evidence capture)**, and in **Phase 7 (Re-verify)** to repeat the exact same capture for before/after. The rule: **capture first, judge second.** Collect screenshots and snippet output for every page and width in scope before writing a single finding.

---

## 1. Folder layout

Keep evidence next to the report so every finding can cite a file.

```text
audit/
├── report.md                 # from templates/audit-report.md
├── scores.json               # from templates/scores.example.json → scripts/scorecard.py
├── screens/
│   ├── home-375.png
│   ├── pdp-375-size-open.png
│   └── cart-375-drawer.png
├── snippet/
│   ├── home-375.json
│   └── pdp-1280.json
└── after/                    # Phase 7: same names, captured after fixes
```

**Naming:** `<page>-<width>[-<state>].png` — for example `plp-768-filters-open.png`. The same name in `after/` makes the before/after pair obvious.

## 2. Widths

| Tier | Widths (CSS px) | When |
| :--- | :--- | :--- |
| **Core (always)** | `375`, `768`, `1280` | Every audit |
| **Reflow** | `320` | Accessibility pass (WCAG 1.4.10) on at least home, PLP, PDP, cart |
| **Full sweep** | `320, 375, 480, 768, 1024, 1280, 1440, 1920` | Pre-launch audits, or when the owner asks for it |

Use the device priority agreed in Phase 1: if most traffic is mobile, capture mobile states (drawers, menus, sticky bars) first and in more depth.

## 3. States to capture per page

| Page | States |
| :--- | :--- |
| Home | First screen (before scrolling), after any popup appears, menu open |
| PLP | Default, filters open (mobile), one filter applied, zero results |
| Search | Predictive open with a query, results, zero results |
| PDP | First screen, variant selected, unavailable variant tapped, size guide open, after add-to-cart |
| Cart | Drawer with 1 item, quantity changed, empty |
| Checkout handoff | First checkout screen (do not submit orders unless on a test store and asked) |

Never enter real personal or payment details. On a development or test store, use the platform's test mode only when the owner asks.

## 4. Running `scripts/audit-snippet.js`

The snippet is a read-only, self-contained async IIFE. It returns one JSON object and also stores it on `window.__UX_AUDIT_LAST__`.

### In Chrome / Edge / Firefox DevTools

1. Open the page at the target width (device toolbar for mobile widths).
2. Paste the whole file into the Console and press Enter.
3. Copy the result:

```js
copy(JSON.stringify(window.__UX_AUDIT_LAST__, null, 2))
```

4. Save it as `audit/snippet/<page>-<width>.json`.

> Click into the page once before running so it has focus; otherwise the focus sample is marked `reliable: false`.

### With an agent browser tool

| Tool | How |
| :--- | :--- |
| **Playwright MCP** | `browser_resize` to the width, `browser_navigate`, then `browser_evaluate` with the file contents as the function body (wrap as `() => { return <file contents> }` if the tool expects a function). |
| **Chrome DevTools MCP** | `resize_page` / `emulate`, `navigate_page`, then `evaluate_script` with the file contents wrapped in a function that returns the promise. |
| **Any "run JS in page" tool** | Pass the file contents; most tools await the returned promise. |

Optional knobs, set before running:

```js
window.__UX_AUDIT_OPTS__ = { maxItems: 40, maxTextElements: 4000, focusSample: 25, skipFocus: false };
```

### What the snippet checks

| Section | Signals | Maps to |
| :--- | :--- | :--- |
| `meta` | URL, width, DPR, `lang`, page focus, "zoomed out to fit wide content" | Responsive |
| `viewportMeta` | Missing tag, non-device width, zoom blocking | 1.4.4, Responsive |
| `overflow` | `scrollWidth > clientWidth`, outermost offending elements (ignores scroll containers) | 1.4.10 |
| `images` | Missing `alt`, filename-like `alt`, missing dimensions, lazy above the fold, oversized, large without `srcset` | 1.1.1, Performance |
| `forms` | Unlabeled, placeholder-only, font-size under 16px, missing `autocomplete` | 3.3.2, 1.3.5, Mobile |
| `names` | Buttons/links with no accessible name, generic link text | 4.1.2, 2.4.4 |
| `targets` | Under 24x24 (AA), 24–44 (best practice); inline links and labelled checkboxes excluded | 2.5.8 |
| `structure` | `h1` count, level skips, outline, landmarks, skip link | 1.3.1, 2.4.1 |
| `contrast` | Failing text with ratio, colours, size; "needs manual check" for text over images, gradients, opacity, filters | 1.4.3 |
| `focus` | Stylesheet `:focus-visible` rules, `outline: none` without replacement, sampled elements with no visible change | 2.4.7 |
| `overlays` | Fixed/sticky layers, viewport coverage, top/bottom anchoring | 2.4.11, Trust (popups) |
| `performance` | Lab LCP element and time, approximate CLS and shift sources, resource counts, third-party hosts | Performance |

### Reading the output honestly

- **Signals are not findings.** Open each flagged selector, look at it at that width, and decide. Drop false positives silently; keep a count if a whole category was noise.
- **Group by root cause.** Twelve contrast failures sharing `#9ca3af` are one finding about the muted-text token.
- **`needsManualCheck`** items need a colour picker on the screenshot (sample the lightest background pixel behind the text) and `scripts/contrast.py`.
- **INP cannot be measured from a snapshot.** Use field data (PageSpeed Insights / CrUX) if the store has enough traffic, or record an interaction in the Performance panel. Label lab numbers as lab.

## 5. Contrast spot checks with `scripts/contrast.py`

```bash
python3 scripts/contrast.py "#e07a5f" "#ffffff"
python3 scripts/contrast.py "rgb(255 255 255 / 0.8)" "#6b7280"   # translucent text is composited
python3 scripts/contrast.py --pairs audit/colour-pairs.txt --json
```

Exit code is `1` if any pair fails 4.5:1, so it also works as a CI check on design tokens.

## 6. Keyboard and screen reader passes

Automated checks catch a minority of accessibility problems. Always add:

- The 10-minute keyboard pass from [wcag-22-checklist.md](wcag-22-checklist.md).
- A 15-minute screen reader spot-check on PDP and cart.
- One pass at 200% browser zoom on PDP and cart.

Record what you did ("Keyboard pass: home → checkout, Chrome, 1280px") in the report's Method section.

## 7. Code audit mode (no live URL, or alongside one)

When the input is a repository, read code with intent rather than top to bottom:

```bash
# Zoom blocking and viewport
grep -rn "maximum-scale\|user-scalable" --include=*.liquid --include=*.html --include=*.tsx --include=*.php .

# Focus outlines removed
grep -rn "outline:\s*none\|outline:\s*0" --include=*.css --include=*.scss --include=*.liquid .

# Images without alt or dimensions (rough)
grep -rn "<img" --include=*.liquid --include=*.tsx --include=*.php . | grep -v "alt="

# Fake urgency and invented proof
grep -rni "countdown\|people are viewing\|only [0-9]* left\|hurry" .

# Clickable divs
grep -rn "<div[^>]*onclick\|<div[^>]*@click\|<div[^>]*onClick" .
```

Then run the store locally (see [platform-notes.md](platform-notes.md)) and capture screens and snippet output as for a live URL. A code-only finding cites `file:line`; mark it "not verified in browser" until you have seen it rendered.

## 8. Screenshots-only mode

If all you have are screenshots or a Figma export:

- Audit visual hierarchy, copy, slop tells, trust, and obvious contrast (sample pixels; use `contrast.py`).
- Do **not** score Accessibility or Performance beyond "visual signals only"; mark them `n/a` or caveat clearly.
- Every finding carries "visual only — not verified in DOM".
