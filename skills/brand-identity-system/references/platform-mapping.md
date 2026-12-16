# Platform Mapping Reference

*Part of the `brand-identity-system` skill. Read this in Phase 4, after the token file passes the contrast matrix and you know the target stack.*

One source of truth, many outputs. `styles/tokens.css` owns the values; every platform below **references** those semantic tokens rather than copying hex values. If you must copy values (Shopify settings defaults, Figma), copy from the primitives and record where they came from.

---

## 1. Name mapping at a glance

| Semantic CSS token | Tailwind v4 utility | Shopify setting id | Figma variable |
| :--- | :--- | :--- | :--- |
| `--surface-canvas` | `bg-canvas` | `color_surface_canvas` | `surface/canvas` |
| `--surface-elevated` | `bg-elevated` | `color_surface_elevated` | `surface/elevated` |
| `--ink-primary` | `text-ink` | `color_ink_primary` | `ink/primary` |
| `--ink-muted` | `text-ink-muted` | `color_ink_muted` | `ink/muted` |
| `--accent-primary` | `bg-accent` | `color_accent_primary` | `accent/primary` |
| `--ink-on-accent` | `text-on-accent` | `color_ink_on_accent` | `ink/on-accent` |
| `--border-strong` | `border-strong` | `color_border_strong` | `border/strong` |
| `--focus-ring` | `outline-focus` | (derived, not merchant-editable) | `focus/ring` |
| `--font-display` | `font-display` | `type_display_font` | Text style `Display/*` |
| `--radius-card` | `rounded-card` | `radius_card` | `radius/card` |

Keep the mapping table in `docs/brand-identity.md` so designers and developers use the same words.

---

## 2. Plain CSS (any stack)

Import `tokens.css` once, before component styles. Components read semantic tokens only.

```css
@import url("./tokens.css");

.button-primary {
  min-height: var(--target-comfortable);
  padding-inline: var(--space-6);
  border-radius: var(--radius-control);
  background: var(--accent-primary);
  color: var(--ink-on-accent);
  font: var(--weight-semibold) var(--text-base) / 1 var(--font-sans);
  transition: background-color var(--duration-fast) var(--ease-out);
}
.button-primary:hover  { background: var(--accent-primary-hover); }
.button-primary:active { background: var(--accent-primary-press); }
```

Theme switch (apply before first paint, for example in an inline script in `<head>`):

```html
<script>
  (function () {
    var t = localStorage.getItem("theme");
    if (t === "light" || t === "dark") document.documentElement.dataset.theme = t;
  })();
</script>
```

---

## 3. Tailwind CSS v4 (`@theme`)

Tailwind v4 is configured in CSS. Variables declared in `@theme` create utilities by namespace: `--color-*` (bg, text, border, outline, fill), `--font-*`, `--text-*`, `--radius-*`, `--shadow-*`, `--ease-*`, `--breakpoint-*`, and `--spacing` (a single base unit that `p-4`, `gap-6`, and friends multiply).

Two things follow from that:

1. **Colours** use different names in Tailwind (`--color-canvas`) and in our tokens (`--surface-canvas`), so map them with `@theme inline`. `inline` makes utilities emit `var(--surface-canvas)` directly, which keeps runtime dark-mode remapping working.
2. **Type, radius, shadow, and easing** already share Tailwind's namespaces (`--font-display`, `--text-lg`, `--radius-card`). Never write `--font-sans: var(--font-sans)`: that is a circular reference and the value becomes invalid. Instead, in Tailwind projects, **move** those token declarations out of `tokens.css` and into a plain `@theme` block, with the same names and values. Tailwind then emits them on `:root` and generates the utilities.

```css
@import "tailwindcss";
@import "./tokens.css"; /* colours, dark mode, focus, layout, z-index, durations */

/* Point the dark: variant at our data-theme attribute */
@custom-variant dark (&:where([data-theme="dark"], [data-theme="dark"] *));

@theme {
  /* Remove Tailwind's default palette so nobody reaches for bg-indigo-500 */
  --color-*: initial;

  /* Moved here from tokens.css (delete them there) */
  --font-display: "Instrument Serif", "Instrument Serif Fallback", Georgia, serif;
  --font-sans: "Plus Jakarta Sans", "Plus Jakarta Sans Fallback", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;

  --text-sm: clamp(0.8333rem, 0.8072rem + 0.1159vw, 0.9rem);
  --text-base: clamp(1rem, 0.9511rem + 0.2174vw, 1.125rem);
  --text-lg: clamp(1.2rem, 1.1193rem + 0.3587vw, 1.4062rem);
  /* ...remaining steps from scripts/type_scale.py */

  --radius-control: 6px;
  --radius-card: 12px;
  --shadow-soft: 0 8px 24px rgba(92, 71, 56, 0.08);
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
}

@theme inline {
  --color-canvas: var(--surface-canvas);
  --color-elevated: var(--surface-elevated);
  --color-subtle: var(--surface-subtle);
  --color-inverse: var(--surface-inverse);
  --color-ink: var(--ink-primary);
  --color-ink-secondary: var(--ink-secondary);
  --color-ink-muted: var(--ink-muted);
  --color-on-accent: var(--ink-on-accent);
  --color-accent: var(--accent-primary);
  --color-accent-hover: var(--accent-primary-hover);
  --color-accent-soft: var(--accent-soft);
  --color-strong: var(--border-strong);
  --color-hairline: var(--border-subtle);
  --color-focus: var(--focus-ring);
  --color-sale: var(--price-sale-ink);
  --color-success: var(--status-success-ink);
  --color-warning: var(--status-warning-ink);
  --color-error: var(--status-error-ink);
}
```

Notes:

- Clearing `--color-*: initial` is deliberate. It removes the default colour scale and forces every colour through the brand tokens.
- Tailwind's default `--spacing` is already `0.25rem`, which matches the 4px base of `--space-*`.
- Shadows that change in dark mode should stay in `tokens.css` and be mapped through `@theme inline` under a different name (for example `--shadow-card: var(--shadow-soft)`), so the dark override still applies.
- Usage: `class="bg-canvas text-ink"`, `class="bg-accent text-on-accent hover:bg-accent-hover rounded-control"`, `class="border border-strong focus-visible:outline-2 focus-visible:outline-focus"`.
- Run `contrast_check.py` on `tokens.css` (colours live there), not on the Tailwind entry file.

---

## 4. Shopify (Online Store 2.0 themes)

Merchants edit colours and fonts in the theme editor, so tokens must flow **from settings into CSS variables**. The danger: a merchant can pick a failing colour combination. Document safe pairs and keep non-negotiable tokens (focus ring, status inks) out of the editor.

### `config/settings_schema.json` (excerpt)

```json
{
  "name": "Brand colours",
  "settings": [
    { "type": "header", "content": "Surfaces" },
    { "type": "color", "id": "color_surface_canvas", "label": "Page background", "default": "#f7efe8" },
    { "type": "color", "id": "color_surface_elevated", "label": "Cards and drawers", "default": "#fffdfb" },
    { "type": "header", "content": "Text" },
    { "type": "color", "id": "color_ink_primary", "label": "Main text", "default": "#2a2421" },
    { "type": "color", "id": "color_ink_muted", "label": "Secondary text", "default": "#6b5e56",
      "info": "Must stay at least 4.5:1 against the page background." },
    { "type": "header", "content": "Buttons" },
    { "type": "color", "id": "color_accent_primary", "label": "Primary button", "default": "#a0533a" },
    { "type": "color", "id": "color_ink_on_accent", "label": "Primary button text", "default": "#fffdfb" },
    { "type": "header", "content": "Typography" },
    { "type": "font_picker", "id": "type_display_font", "label": "Headings", "default": "assistant_n4" },
    { "type": "font_picker", "id": "type_body_font", "label": "Body", "default": "assistant_n4" }
  ]
}
```

`font_picker` defaults must be handles from Shopify's font library (the `family_style` form; `assistant_n4` is the handle Dawn ships with, used here as a placeholder). Replace it with the library handle of the chosen face if Shopify's library includes it. Brand fonts outside that library are uploaded to `assets/` and loaded with your own `@font-face`; they are then not merchant-editable.

### `snippets/brand-tokens.liquid`

Render this inside `<head>` in `layout/theme.liquid` with `{% render 'brand-tokens' %}`, before the main stylesheet.

```liquid
{%- liquid
  assign display_font = settings.type_display_font
  assign body_font = settings.type_body_font
  assign body_font_bold = body_font | font_modify: 'weight', 'bold'
-%}

{% style %}
  {{ display_font | font_face: font_display: 'swap' }}
  {{ body_font | font_face: font_display: 'swap' }}
  {{ body_font_bold | font_face: font_display: 'swap' }}

  :root {
    --surface-canvas: {{ settings.color_surface_canvas }};
    --surface-elevated: {{ settings.color_surface_elevated }};
    --ink-primary: {{ settings.color_ink_primary }};
    --ink-muted: {{ settings.color_ink_muted }};
    --accent-primary: {{ settings.color_accent_primary }};
    --accent-primary-hover: {{ settings.color_accent_primary | color_darken: 8 }};
    --ink-on-accent: {{ settings.color_ink_on_accent }};

    --font-display: {{ display_font.family }}, {{ display_font.fallback_families }};
    --font-sans: {{ body_font.family }}, {{ body_font.fallback_families }};
  }
{% endstyle %}
```

Then load `assets/tokens.css` for everything that is **not** merchant-editable (spacing, radius, motion, focus ring, status colours, dark mode).

### Guarding merchant choices

Liquid's `color_contrast` filter returns the contrast ratio between two colours. Use it to warn in the theme editor or to fall back safely:

```liquid
{%- assign cta_ratio = settings.color_ink_on_accent | color_contrast: settings.color_accent_primary -%}
{%- if cta_ratio < 4.5 -%}
  {%- comment -%} Merchant picked a failing pair: fall back to the brand-safe default {%- endcomment -%}
  <style>:root { --ink-on-accent: #fffdfb; --accent-primary: #a0533a; }</style>
{%- endif -%}
```

Shopify's reference themes (such as Dawn) also group colours into **colour schemes** with the `color_scheme_group` setting type. If the theme uses schemes, map each scheme's background, text, and button roles to the same semantic tokens and check every scheme with `contrast_check.py`.

---

## 5. Figma variables

| Collection | Modes | Contains | Scoped to |
| :--- | :--- | :--- | :--- |
| `Primitives` | One (Default) | `clay/600`, `sand/50`, ... | Hidden from publishing; never applied directly to layers |
| `Semantic` | `Light`, `Dark` | `surface/canvas`, `ink/primary`, `accent/primary`, ... aliased to primitives | Fill, stroke, text, as appropriate |
| `Layout` | One, or `Mobile` / `Desktop` | `space/4`, `radius/card`, `container/default` | Number variables bound to padding, gap, radius |

Conventions:

- Slash-separated names (`surface/canvas`) group variables in Figma's UI and map one-to-one to `--surface-canvas`.
- Semantic variables **alias** primitives; that is how a single mode switch re-themes a file.
- Set each variable's **code syntax** (Web) to the CSS token, for example `var(--surface-canvas)`, so Dev Mode shows the real token.
- Set **scopes** so `ink/*` only appears for text and `surface/*` only for fills. It prevents designers from using a text colour as a background.
- Typography: create text styles (`Display/5xl`, `Body/base`, `Label/sm`) and bind their family, size, and weight to string and number variables where useful.
- Keep the Figma file and `tokens.css` in sync by exporting tokens to JSON and transforming them (for example with Style Dictionary), or by treating `tokens.css` as the source and updating Figma by hand at each brand revision. Record which way the sync flows.

---

## 6. Design-token JSON (optional)

If a team uses Style Dictionary or another token pipeline, express the same layers in the W3C Design Tokens Community Group format (`$value`, `$type`, aliases in braces):

```json
{
  "clay": {
    "600": { "$type": "color", "$value": "#a0533a" }
  },
  "accent": {
    "primary": { "$type": "color", "$value": "{clay.600}" }
  }
}
```

Generate `tokens.css` from the JSON, not the other way round, once a pipeline exists. Re-run `contrast_check.py` on the generated CSS in CI.
