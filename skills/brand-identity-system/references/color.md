# Color Reference

*Part of the `brand-identity-system` skill. Read this in Phase 2 (palette swatches for direction cards) and Phase 3 (building ramps, semantic tokens, dark mode, and the contrast matrix).*

A good palette is mostly quiet. The brand colour appears rarely and means something every time it does: *this is the thing to press*.

---

## 1. The 60 / 30 / 10 architecture

| Share | Role | Tokens | What goes wrong when ignored |
| :--- | :--- | :--- | :--- |
| **60%** | Canvas and surfaces | `--surface-canvas`, `--surface-elevated`, `--surface-subtle`, `--border-*` | Busy, tinted, or gradient backgrounds compete with product photography. |
| **30%** | Ink and secondary | `--ink-primary`, `--ink-secondary`, `--ink-muted` | Too many greys; metadata becomes illegible. |
| **10%** | Accent and semantic | `--accent-primary`, `--status-*`, `--badge-*`, `--price-sale-ink` | Accent everywhere means accent nowhere; the CTA stops standing out. |

The split describes **visual weight on a typical page**, not a pixel count. Product photography sits outside the system; the 60% surfaces exist to frame it.

### Separate the brand colour from the action colour

The logo colour often fails as a button fill or text colour. That is normal. Keep both:

| Token | Purpose | Contrast requirement |
| :--- | :--- | :--- |
| `--clay-500` (brand seed) | Logo, illustration, large decorative shapes | None if purely decorative |
| `--accent-primary` (one or two steps darker) | CTA fill | Label on it at least 4.5:1; shape against canvas at least 3:1 |
| `--accent-ink` / `--link` (darker still) | Accent text and links on light surfaces | At least 4.5:1 |

In the template, the seed `#b5654b` gives white text only 4.26:1, so the CTA uses `#a0533a` (5.46:1) and links use `#8a4530`. Customers see one brand colour; the system quietly uses three steps of it.

---

## 2. Primitive and semantic tokens

```text
PRIMITIVE (what it is)        SEMANTIC (what it does)          COMPONENT (optional, where)
--clay-600: #a0533a     -->   --accent-primary            -->  --button-primary-bg
--sand-50:  #f7efe8     -->   --surface-canvas            -->  --page-bg
--sand-900: #2a2421     -->   --ink-primary / --focus-ring
```

| Layer | Named after | Changes when | Used by |
| :--- | :--- | :--- | :--- |
| Primitive | Hue family and lightness step (`--clay-600`) | The brand palette changes | Semantic tokens only |
| Semantic | Role (`--surface-canvas`, `--ink-muted`) | The theme or mode changes | Components |
| Component (optional) | Component and part (`--button-primary-bg`) | A single component needs an exception | That component |

Rules:

- Components never reference primitives or raw hex.
- Dark mode remaps **semantic** tokens. Primitives never change between modes.
- Name semantic tokens by role, never by colour: `--accent-primary`, not `--terracotta-button`. The colour will change; the role will not.
- Add a component token only when a component genuinely diverges. Most stores need none.

---

## 3. Building ramps in OKLCH

OKLCH describes colour as **L**ightness (0 to 1), **C**hroma (colourfulness), and **H**ue (degrees). Equal lightness steps look evenly spaced to the eye, which HSL does not deliver: an HSL yellow and blue at "50% lightness" look nothing alike.

```bash
python3 scripts/oklch_ramp.py "#b5654b" --name clay
python3 scripts/oklch_ramp.py "#5e524b" --name sand --chroma-scale 0.6 --css
```

### Ramp recipe

| Step | Approx. L | Typical role |
| :--- | :--- | :--- |
| 50 to 100 | 0.95 to 0.98 | Canvas, tinted surfaces, badge backgrounds |
| 200 to 300 | 0.82 to 0.89 | Borders (decorative), soft accent fills |
| 400 to 500 | 0.64 to 0.73 | Brand seed, illustration, dark-mode accent |
| 600 to 700 | 0.48 to 0.56 | CTA fill, links, accent text on light |
| 800 to 950 | 0.24 to 0.40 | Ink, dark-mode surfaces |

- **Taper chroma at both ends.** Very light and very dark steps with full chroma look neon or muddy.
- **Shift hue slightly in the shadows** for warm brands (a few degrees toward red or brown) so dark steps do not turn grey-green.
- **Neutrals are tinted, not grey.** Give the neutral ramp a whisper of the brand hue (low chroma). Pure `#808080` greys look cold next to warm photography.
- **Store final values as hex** in primitives for Figma, Shopify settings, and email. You can additionally author in `oklch()` in CSS; all current evergreen browsers support it.
- The script is a starting point. Adjust by eye, then lock values and run the contrast matrix.

---

## 4. Contrast requirements (WCAG 2.2 AA)

| Content | Success criterion | Minimum ratio |
| :--- | :--- | :--- |
| Body text, labels, prices, button labels | 1.4.3 Contrast (Minimum) | 4.5:1 |
| Large text (at least 24px regular, or 18.66px bold) | 1.4.3 | 3:1 |
| Input borders, checkbox outlines, focus indicators, meaningful icons, chart marks | 1.4.11 Non-text Contrast | 3:1 against adjacent colours |
| Enhanced (optional target) | 1.4.6 Contrast (Enhanced, AAA) | 7:1 text, 4.5:1 large |

Exempt: logos, purely decorative elements, disabled controls, and text that is part of a photograph. "Exempt" does not mean "ignore": disabled text that is unreadable still confuses people.

### The required contrast matrix

Run `python3 scripts/contrast_check.py styles/tokens.css`. It checks these pairs in every theme by default:

| Foreground | Backgrounds | Type |
| :--- | :--- | :--- |
| `--ink-primary`, `--ink-secondary`, `--ink-muted` | canvas, elevated, subtle | text |
| `--ink-on-accent` | accent-primary, accent-primary-hover | text |
| `--accent-ink` | canvas, accent-soft | text |
| `--link` | canvas, elevated | text |
| `--price-ink`, `--price-compare-ink`, `--price-sale-ink`, `--stock-*` | elevated | text |
| `--badge-*-ink` | its own `--badge-*-bg` | text |
| `--status-*-ink` | its own `--status-*-surface` | text |
| `--border-strong`, `--focus-ring`, `--accent-primary` | canvas, elevated, subtle | ui |

Add brand-specific pairs with `--pair`, `--large-pair`, or `--ui-pair` (for example, text over a hero image scrim).

### Text on photography

Measure against the **lightest** area behind the text, not the average. Use a scrim token (`--surface-overlay`) or a solid panel. Never rely on a text shadow alone.

---

## 5. State colours

| State | Rule | Token pattern |
| :--- | :--- | :--- |
| Hover | One step darker (light mode) or lighter (dark mode). Label still passes 4.5:1. | `--accent-primary-hover` |
| Pressed / active | One further step. | `--accent-primary-press` |
| Selected (variant swatch, filter chip) | Change at least two things: border weight plus a checkmark or fill. | `--border-strong` + icon |
| Disabled | Lower contrast is permitted, but pair it with `aria-disabled` and an explanation ("Sold out in this size"). | `--ink-disabled` |
| Visited links | Usually unnecessary on storefronts; useful on content-heavy sites. | Optional `--link-visited` |
| Error | Ink colour, icon, and text message together. | `--status-error-ink` |

---

## 6. Focus ring

```css
:where(a, button, input, select, textarea, summary, [tabindex]):focus-visible {
  outline: var(--focus-ring-width) solid var(--focus-ring);
  outline-offset: var(--focus-ring-offset);
}
```

- SC 2.4.7 Focus Visible (AA): every keyboard-operable element shows focus.
- SC 2.4.11 Focus Not Obscured (Minimum, AA, new in 2.2): a sticky header, sticky add-to-cart bar, cookie banner, or chat bubble must not completely hide the focused element. Use `scroll-padding-top: var(--header-height)` and test by tabbing through the PDP.
- SC 1.4.11: the ring needs 3:1 against the surface around it. The template uses `--ink-primary` as the ring colour with a 2px offset, so it reads on canvas, cards, and the CTA alike.
- Never remove `outline` without a replacement. `outline: none` on `:focus` is a defect, not a style choice.
- Windows High Contrast / forced-colors mode replaces custom colours; outlines survive, box-shadow rings do not. Prefer `outline`.

---

## 7. Dark mode: remap, do not invert

| Concern | Light | Dark | Why |
| :--- | :--- | :--- | :--- |
| Canvas | Lightest neutral | Darkest neutral, slightly warm (not `#000`) | Bright text on pure black can appear to glow or smear for some readers, notably people with astigmatism. |
| Elevation | Shadows | Lighter surfaces (`--surface-elevated` lighter than canvas) | Shadows disappear on dark backgrounds. |
| Ink primary | Near-black | Off-white (not `#fff`) | Reduces glare. |
| Accent | Darker step (600) | Lighter step (300 to 400) | Same perceived weight on the opposite background. |
| Label on CTA | White | Dark ink | The accent is now light. |
| Status inks | 700 steps on 100 tints | 300 steps on 900 tints | Keep the tint-and-ink pairing; flip the ends. |
| Badges | Pastel bg, dark ink | Deep bg, pastel ink | Same identity, readable. |
| Photography | As shot | Consider a subtle `--surface-subtle` mat behind cut-out product shots | White-background packshots glare on dark canvases. |

Implementation:

- `[data-theme="dark"]` for an explicit toggle, and `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { ... } }` to follow the OS. Keep the two blocks identical; `contrast_check.py` warns when they drift.
- Set `color-scheme: light` / `dark` so native form controls and scrollbars match.
- Persist the visitor's explicit choice; apply it before first paint to avoid a flash.
- Dark mode is optional. A store that ships light-only with excellent contrast beats a store with a careless dark theme. Decide in discovery.

---

## 8. Never colour alone (SC 1.4.1 Use of Color)

Colour vision deficiencies are common, and red/green confusions are the most frequent. Commerce leans on exactly those colours for sale, stock, and validation.

| Signal | Colour-only version (fails) | Robust version |
| :--- | :--- | :--- |
| Sale | Red price | Red price **plus** struck-through original **plus** "Sale" badge text |
| In stock / out of stock | Green dot / red dot | Dot **plus** "In stock" / "Sold out" text |
| Low stock | Amber text | "Only 3 left" text with an icon; true numbers only |
| Selected variant | Accent border | Thicker border **plus** check icon **plus** `aria-pressed` or `aria-checked` |
| Form error | Red border | Red border **plus** icon **plus** message linked via `aria-describedby` |
| Links in body copy | Accent colour | Accent colour **plus** underline |

Test with Chrome DevTools: *Rendering* panel, *Emulate vision deficiencies*. On macOS, Sim Daltonism previews any window.

Pair rules for badges:

- Never put "Sale" (red family) and "New" (green family) badges side by side with colour as the only difference. Different words already help; differ in lightness too.
- Avoid red text on green backgrounds and the reverse.

---

## 9. Palette anti-patterns

| Pattern | Better |
| :--- | :--- |
| Purple-to-indigo hero gradient | A solid canvas and one confident photograph. |
| `#999` or `#aaa` grey body text | `--ink-muted` at 4.5:1 or better. "Muted" is a hierarchy level, not permission to fail. |
| Five accent colours "for variety" | One accent, plus status colours that only appear when they mean something. |
| Pure `#000` on pure `#fff` for long reads | Near-black ink on a warm or neutral off-white. |
| Brand colour used for text, borders, icons, and fills at once | Brand on the CTA and one or two key moments only. |
| Colour names in token names (`--blue-button`) | Role names (`--accent-primary`). |
| Dark mode by `filter: invert(1)` | A remapped semantic layer. |
