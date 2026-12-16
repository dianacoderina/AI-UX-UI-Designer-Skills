# QA Review Protocol

*Stage 7 (and Rescue Stage 0) reference for the [design-process-pipeline](../SKILL.md).*

Read this when starting Stage 7, or when auditing an existing UI at the start of Rescue mode. The rule: **judge the rendered page, not the code you remember writing.** Output goes into `docs/qa-report.md` (or `docs/audit.md` in Rescue) using [templates/qa-report.md](../templates/qa-report.md).

---

## 1. Tooling

| Tool | Install (Claude Code) | Good for |
| :--- | :--- | :--- |
| **Playwright MCP** (`@playwright/mcp`, by Microsoft) | `claude mcp add playwright npx @playwright/mcp@latest` | Navigating, resizing, accessibility snapshots, screenshots, keyboard input, running page scripts |
| **Chrome DevTools MCP** (`chrome-devtools-mcp`, by the Chrome DevTools team) | `claude mcp add chrome-devtools npx chrome-devtools-mcp@latest` | Everything above plus console and network inspection, performance traces, CPU and network throttling |
| **No browser tools** | — | Ask the person for screenshots at each width and a short screen recording of a keyboard pass |

Tool names differ between versions; list the server's tools first. Typical Playwright MCP tools include `browser_navigate`, `browser_resize`, `browser_snapshot`, `browser_take_screenshot`, `browser_press_key`, `browser_click`, and `browser_evaluate`. Chrome DevTools MCP offers equivalents such as `navigate_page`, `resize_page`, `take_snapshot`, `take_screenshot`, and `evaluate_script`.

Run against the local dev server. Do not run QA scripts against third-party production sites without the owner's permission.

---

## 2. Widths

| Width | Represents | Must check |
| :--- | :--- | :--- |
| **320** | Small phones, zoomed browsers | No horizontal scroll, nothing clipped (SC 1.4.10 reflow) |
| **375** | Primary mobile design width | Priority stack from the IA is honored on first screen |
| **768** | Tablet portrait | Grids and PDP layout shift correctly |
| **1024** | Small laptop, tablet landscape | Top nav fits without wrapping |
| **1280** | Common laptop | Max content width, line lengths |
| **1440** | Large desktop | Extra space becomes margin, not stretched content |

For storefronts, also capture **480** and **1920**, matching the 8-width check in the [anti-slop playbook](../../../guides/anti-slop-playbook.md). Use a height of 800 unless testing a specific device. Capture a full-page screenshot and a first-screen screenshot at each width.

Name files predictably: `qa/<page>-<width>-<before|after>.png` (for example `qa/pdp-375-before.png`).

---

## 3. The passes

Run every pass on every key page from the IA. Record findings as you go.

### Pass 1: Layout and overflow

At each width, run this in the page (via `browser_evaluate` or `evaluate_script`):

```js
(() => {
  const vw = document.documentElement.clientWidth;
  const offenders = [...document.querySelectorAll('body *')]
    .filter((el) => {
      const r = el.getBoundingClientRect();
      return r.width > 0 && (r.right > vw + 1 || r.left < -1);
    })
    .slice(0, 25)
    .map((el) => ({
      el: el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
          (typeof el.className === 'string' && el.className ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : ''),
      left: Math.round(el.getBoundingClientRect().left),
      right: Math.round(el.getBoundingClientRect().right),
    }));
  return {
    viewport: vw,
    scrollWidth: document.documentElement.scrollWidth,
    horizontalScroll: document.documentElement.scrollWidth > vw,
    offenders,
  };
})();
```

Also check by eye: alignment to the spacing scale, consistent gutters, orphaned headings, text truncation that hides meaning (prices, variant names, lead times).

### Pass 2: Keyboard and focus

1. Reload, press Tab from the top. The first stop should be the skip link.
2. Tab through the whole page. After each press, record the focused element:

```js
(() => {
  const el = document.activeElement;
  const r = el.getBoundingClientRect();
  const cs = getComputedStyle(el);
  return {
    el: el.tagName.toLowerCase(),
    name: el.getAttribute('aria-label') || el.textContent.trim().slice(0, 40),
    outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor,
    boxShadow: cs.boxShadow,
    top: Math.round(r.top),
    inViewport: r.top >= 0 && r.bottom <= innerHeight,
  };
})();
```

3. Check: logical order matching visual order; visible focus on every stop (SC 2.4.7); focused element not hidden by sticky header, cookie banner, or drawer (SC 2.4.11); no keyboard traps.
4. Operate every control: Enter and Space on buttons, arrow keys in radio groups (variant swatches) and tabs, Escape closes dialogs and drawers, focus returns to the trigger.

### Pass 3: Contrast

Check every text style and every UI component boundary against WCAG 2.2 AA:

| Element | Minimum | SC |
| :--- | :--- | :--- |
| Body and small text | 4.5:1 | 1.4.3 |
| Large text (24px+, or 18.66px+ bold) | 3:1 | 1.4.3 |
| UI component boundaries, focus indicators, meaningful icons and graphics | 3:1 against adjacent colors | 1.4.11 |
| Disabled controls, pure decoration, logos | Exempt (still aim for legible) | — |

Quick sampler for text on solid backgrounds (it walks up to the first opaque background; verify gradients and images manually):

```js
(() => {
  const parse = (c) => (c.match(/[\d.]+/g) || []).map(Number);
  const lum = ([r, g, b]) => {
    const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
  };
  const bgOf = (el) => {
    while (el) {
      const c = parse(getComputedStyle(el).backgroundColor);
      if (c.length >= 3 && (c[3] === undefined || c[3] === 1)) return c;
      el = el.parentElement;
    }
    return [255, 255, 255];
  };
  const seen = new Set();
  return [...document.querySelectorAll('p, span, a, button, label, li, h1, h2, h3, h4, small, strong, td, th')]
    .filter((el) => el.offsetParent && el.textContent.trim())
    .map((el) => {
      const cs = getComputedStyle(el);
      const fg = parse(cs.color), bg = bgOf(el);
      const [l1, l2] = [lum(fg), lum(bg)].sort((a, b) => b - a);
      const ratio = (l1 + 0.05) / (l2 + 0.05);
      const size = parseFloat(cs.fontSize), bold = parseInt(cs.fontWeight, 10) >= 700;
      const large = size >= 24 || (bold && size >= 18.66);
      return { text: el.textContent.trim().slice(0, 30), ratio: +ratio.toFixed(2), need: large ? 3 : 4.5, key: cs.color + '|' + bg.join(',') + '|' + large };
    })
    .filter((r) => r.ratio < r.need && !seen.has(r.key) && seen.add(r.key))
    .slice(0, 30);
})();
```

Treat the sampler as a triage tool. Confirm borderline results manually.

### Pass 4: Target size

```js
[...document.querySelectorAll('a, button, input, select, textarea, [role="button"], [role="tab"], [role="radio"], [tabindex]:not([tabindex="-1"])')]
  .filter((el) => el.offsetParent)
  .map((el) => { const r = el.getBoundingClientRect(); return { el: el.tagName.toLowerCase(), name: (el.getAttribute('aria-label') || el.textContent).trim().slice(0, 30), w: Math.round(r.width), h: Math.round(r.height) }; })
  .filter((t) => t.w < 24 || t.h < 24);
```

Below 24x24 CSS px fails SC 2.5.8 unless an exception applies (inline links in a sentence, sufficient spacing, or an equivalent larger control). Flag primary actions, swatches, steppers, and nav items below 44x44 as P2 best-practice findings at mobile widths.

### Pass 5: States

Force and capture each state the IA and tasks promise: empty cart, zero search results, sold-out variant, form validation errors, loading (throttle the network in Chrome DevTools MCP or slow the API locally), failed request, long content (longest product name, longest price), missing image.

### Pass 6: Content honesty

- No invented reviews, ratings, counts, logos, testimonials, or statistics.
- Placeholders are labelled and listed in the report so the owner can supply real content.
- Prices, lead times, shipping, and returns copy match the brief and decision log.

### Pass 7: Slop-tell scan

| Tell | Look for |
| :--- | :--- |
| Generic hero | Gradient blob background, vague headline ("Elevate your experience"), two equal CTAs |
| Icon card trio | Three columns of icon + bold word + two lines of filler |
| Decorative emoji or sparkles | In headings, buttons, or feature lists |
| Filler copy | "Seamless", "unlock", "revolutionize", lorem ipsum, unnamed testimonials |
| Uniform rounded everything | Every element the same radius and shadow regardless of hierarchy |
| Purple-blue default palette | When the brief specified something else |
| Motion everywhere | Every section fading up on scroll instead of one focal moment |
| Stock imagery | Smiling-team photos, abstract 3D shapes unrelated to the product |
| Slop guard violations | Anything listed in the brief's slop guard section |

### Pass 8: Reduced motion and zoom

- Emulate `prefers-reduced-motion: reduce` (Playwright and Chrome DevTools both support media emulation) and confirm non-essential motion stops.
- Zoom text to 200% (or set root font size larger) and confirm nothing is lost or overlaps.

### Optional: Performance glance

With Chrome DevTools MCP, record a performance trace of the key page on mobile throttling and note the LCP element, layout shifts, and long tasks. Report what you observed; do not quote targets as achieved unless you measured them.

---

## 4. Severity

Consistent with [`ecommerce-ux-auditor`](../../ecommerce-ux-auditor/SKILL.md).

| Level | Meaning | Examples | Action in Stage 7 |
| :--- | :--- | :--- | :--- |
| **P0 (Blocker)** | A user cannot complete a core task, or content is inaccessible | Swatches not keyboard-operable, CTA invisible at 320px, focus trapped in drawer, invented reviews | Fix now, re-verify |
| **P1 (High)** | Significant friction, WCAG failure, or broken layout at a supported width | Contrast below 4.5:1 on body text, focus hidden under sticky header, lead time clipped | Fix now if within approved scope; otherwise propose |
| **P2 (Polish)** | Refinement that improves quality | Spacing off-scale, microcopy, 44x44 best practice on secondary controls | Log; fix if cheap and uncontroversial |

---

## 5. Logging findings

One row per finding, one ID per row. Before/after screenshots for every fix.

```markdown
| ID | Sev | Page | Width | Finding | Evidence | Fix | Status |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| QA-01 | P0 | PDP | all | Glaze swatches are divs; not reachable by Tab | qa/pdp-375-before.png | Rebuilt as radio group with fieldset + legend | Fixed |
| QA-02 | P1 | PDP | 320 | "Ships in 2 to 3 weeks" truncated with ellipsis | qa/pdp-320-before.png | Allowed wrap; removed fixed height | Fixed |
| QA-03 | P1 | All | 375 | Focused links hidden beneath sticky header | focus log step 14 | `scroll-padding-top: var(--header-height)` | Fixed |
| QA-04 | P2 | Home | 1440 | Collection grid gap 28px, off-scale | — | Proposal: use --space-6 | Open |
```

Status values: `Open`, `Fixed`, `Proposed` (needs an approved-decision change), `Won't fix` (with reason).

---

## 6. Fix loop

1. Fix P0s first, then P1s, one at a time.
2. After each fix, re-run the pass that found it at the width where it failed, plus 320 and 1280.
3. Capture the after screenshot with the same name pattern.
4. If a fix touches tokens, nav, IA, or scope, stop: log it as `Proposed` and ask.
5. When all P0s are fixed, re-run passes 1 to 3 on every key page once more to catch regressions.
6. Write the summary at the top of the report and present it at the gate.
