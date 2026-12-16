# Typography Reference

*Part of the `brand-identity-system` skill. Read this in Phase 2 (choosing pairings for direction cards) and Phase 4 (writing type tokens and font loading).*

Type carries more of a brand than colour does. A storefront can survive a timid palette; it cannot survive a type system with no hierarchy. Choose faces for the **reading experience first** (body, prices, buttons), then for the headline moment.

---

## 1. Pairing rules

| Rule | Why |
| :--- | :--- |
| Maximum two families, plus an optional mono | Every extra family costs a network request and dilutes the voice. |
| Contrast in structure, harmony in proportion | Pair a serif with a sans, or a wide grotesk with a narrow one. Two similar sans faces look like a mistake. |
| Body face is chosen first | Most reading happens in body copy, labels, and prices. The display face is the seasoning. |
| The display face earns its place above 28px | Below that, high-contrast serifs and quirky displays lose their character and some lose legibility. |
| Check the glyphs you actually sell with | Currency symbols, the `x` in `2 x 250ml`, fractions, accented names, and tabular figures. |
| Use variable fonts when available | One file covers every weight; fewer requests, finer control. |
| Self-host | Faster first render, no third-party request, and you control `font-display` and subsetting. |

---

## 2. Curated free pairings by personality

All faces below are free for commercial use at the time of writing. Google Fonts faces are licensed under the SIL Open Font License; Fontshare faces (by the Indian Type Foundry) use the ITF Free Font License. **Confirm the current license before shipping.**

### Editorial luxury
*Slow, confident, generous whitespace. Jewellery, fragrance, fashion, high-end home.*

| Display | Body / UI | Notes |
| :--- | :--- | :--- |
| Cormorant Garamond (Google) | Manrope (Google) | Classic high-contrast serif with a calm geometric sans. Keep Cormorant at 32px and above. |
| Instrument Serif (Google) | Instrument Sans (Google) | A designed family pair: condensed editorial serif, matching sans. |
| Bodoni Moda (Google) | Hanken Grotesk (Google) | Fashion-magazine contrast. Use the optical sizes; Bodoni at small sizes breaks down. |
| Gambetta (Fontshare) | Switzer (Fontshare) | Softer modern serif with a neutral Swiss-style sans. |

### Warm craft and artisan
*Human, tactile, a little imperfect. Ceramics, coffee, bakeries, natural skincare, slow fashion.*

| Display | Body / UI | Notes |
| :--- | :--- | :--- |
| Fraunces (Google) | DM Sans (Google) | Fraunces has a "soft" and "wonk" axis; dial in warmth without going cartoonish. |
| Young Serif (Google) | Figtree (Google) | Chunky, friendly serif headlines; very legible sans body. |
| Erode (Fontshare) | General Sans (Fontshare) | Warm serif with an approachable grotesk. |
| Instrument Serif (Google) | Plus Jakarta Sans (Google) | The template default: editorial warmth plus a soft, modern UI sans. |

### Crisp technical
*Precise, data-forward, trustworthy. Electronics, tools, B2B, outdoor gear with specs.*

| Display | Body / UI | Mono | Notes |
| :--- | :--- | :--- | :--- |
| Space Grotesk (Google) | IBM Plex Sans (Google) | IBM Plex Mono | Engineered feel; Plex has excellent tabular figures. |
| Geist (Google) | Geist | Geist Mono | One superfamily; hierarchy from weight and size only. |
| Satoshi (Fontshare) | Satoshi | JetBrains Mono (Google) | Clean geometric; mono for SKUs and specs. |
| Schibsted Grotesk (Google) | Schibsted Grotesk | JetBrains Mono | Newsroom-born grotesk; reads well at small sizes. |

### Playful and bold DTC
*Loud, friendly, memorable. Snacks, beverages, kids, pet goods, streetwear.*

| Display | Body / UI | Notes |
| :--- | :--- | :--- |
| Bricolage Grotesque (Google) | DM Sans (Google) | Expressive optical-size grotesk; tighten tracking at large sizes. |
| Clash Display (Fontshare) | Satoshi (Fontshare) | Sharp, high-energy display with a calm body. |
| Unbounded (Google) | Onest (Google) | Wide, rounded display; keep headlines short. |
| Caprasimo (Google) | Figtree (Google) | Retro, sticker-like headlines; body stays sensible. |

### Quiet modern
*Minimal, Scandinavian, gallery-like. Furniture, architecture, design objects.*

| Display | Body / UI | Notes |
| :--- | :--- | :--- |
| Hanken Grotesk (Google) | Hanken Grotesk | Single family; let weight and space do the work. |
| Newsreader (Google) | Schibsted Grotesk (Google) | Editorial serif for long reads, crisp sans for UI. |
| Switzer (Fontshare) | Switzer | Neutral, sturdy, unshowy. |

### Literary and publishing
*Reading-first. Bookshops, journals, course platforms, long-form content brands.*

| Display | Body / UI | Notes |
| :--- | :--- | :--- |
| Literata (Google) | Literata + Public Sans (Google) | Designed for long-form screen reading. |
| Source Serif 4 (Google) | Source Sans 3 (Google) | A designed superfamily pair with optical sizes. |
| Spectral (Google) | Work Sans (Google) | Elegant screen-first serif with a friendly sans. |

### Accessibility-first
*Public services, health, education, older audiences, low-vision readers.*

| Display | Body / UI | Notes |
| :--- | :--- | :--- |
| Atkinson Hyperlegible Next (Google) | Atkinson Hyperlegible Next | Designed by the Braille Institute for distinct letterforms (I / l / 1, O / 0). |
| Lexend (Google) | Lexend | Designed with reading fluency in mind; wider spacing. |

### Faces to avoid as a default

| Face | Problem | Better |
| :--- | :--- | :--- |
| Inter or Roboto everywhere, no display face | Reads as an unbranded template. Fine as body; never as the whole personality. | Pair with a display face from above, or pick Geist / Hanken Grotesk and commit to strong weight contrast. |
| Playfair Display + Montserrat | Over-used to the point of anonymity. | Bodoni Moda + Hanken Grotesk, or Instrument Serif + Instrument Sans. |
| Script faces for body or buttons | Illegible at UI sizes. | Use script only for a logo or a single hand-signed moment, rendered as SVG. |
| Lobster, Pacifico, Comic-style fonts | Instantly dated or unserious. | Caprasimo or Young Serif for warmth with control. |

---

## 3. Fluid type scale with `clamp()`

Generate the scale; do not hand-type it.

```bash
python3 scripts/type_scale.py --table
python3 scripts/type_scale.py --min-base 16 --max-base 19 --min-ratio 1.2 --max-ratio 1.333
```

### The math

For a size that is `min` px at viewport `vmin` and `max` px at viewport `vmax`:

```text
slope     = (max - min) / (vmax - vmin)
intercept = min - slope * vmin
value     = clamp(min/16 rem, intercept/16 rem + slope*100 vw, max/16 rem)
```

The `rem + vw` form matters: a pure `vw` value does not grow with browser zoom, which risks failing WCAG 2.2 SC 1.4.4 (Resize Text).

### Choosing ratios

| Ratio | Name | Feels | Use for |
| :--- | :--- | :--- | :--- |
| 1.125 | Major second | Dense, utilitarian | Dashboards, B2B catalogues |
| 1.2 | Minor third | Balanced | Mobile minimum for most stores |
| 1.25 | Major third | Confident | Desktop default |
| 1.333 | Perfect fourth | Editorial | Luxury, magazine-style landing pages |
| 1.5+ | Perfect fifth and up | Dramatic | Single hero moments only |

Interpolate a smaller ratio on mobile to a larger one on desktop. Mobile headlines that use the desktop ratio wrap into four lines and push the product below the fold.

---

## 4. Rhythm and measure

| Token | Value | Rule |
| :--- | :--- | :--- |
| `--leading-body` | 1.5 to 1.65 | Longer lines need more leading. |
| `--leading-snug` | 1.2 to 1.3 | Headings and card titles. |
| `--leading-tight` | 1.0 to 1.1 | Display sizes only; check descenders do not collide. |
| `--measure` | 45 to 75 characters (66ch is a comfortable target) | Product descriptions, policies, articles. |
| `--tracking-display` | -0.01em to -0.03em | Large sizes look loose at default tracking. |
| `--tracking-caps` | 0.05em to 0.12em | Uppercase labels always need positive tracking. |

Also:

- Body text is at least 16px on mobile. Prices and buttons are never smaller than body.
- Use `text-wrap: balance` on headings and `text-wrap: pretty` on short paragraphs (progressive enhancement; ignored where unsupported).
- WCAG 2.2 SC 1.4.12 (Text Spacing): layouts must survive users overriding line height to 1.5, paragraph spacing to 2x, letter spacing to 0.12em, word spacing to 0.16em. Avoid fixed-height text containers.
- Never set body in light (300) weights on warm or tinted backgrounds; perceived contrast drops even when the ratio passes.

---

## 5. Numerals: prices, totals, and SKUs

```css
.price,
.cart-line__total,
.order-summary {
  font-variant-numeric: tabular-nums lining-nums; /* columns align, digits same height */
}

.sku,
.order-number {
  font-family: var(--font-mono);
  font-variant-numeric: tabular-nums slashed-zero; /* 0 vs O is unambiguous */
}

.article-body {
  font-variant-numeric: oldstyle-nums proportional-nums; /* editorial prose only */
}
```

- Not every font ships `tnum`, `lnum`, or `zero`. Check the feature list on the specimen page or upload the file to Wakamai Fondue before promising it.
- Struck-through compare-at prices still need 4.5:1 contrast; the strike line reduces legibility further. Pair it with visually hidden text such as "Original price" for screen readers.
- Keep the currency symbol in the same face and weight as the number.

---

## 6. Font loading without layout shift

### Order of operations

1. **Self-host WOFF2.** Subset to the scripts you need (Latin, Latin Extended). Variable fonts where available.
2. **Preload only the one face that renders above the fold** (usually the body regular or the hero display).
3. **Choose `font-display` deliberately.**
4. **Declare a metric-matched fallback** so the swap does not shift layout (protects Cumulative Layout Shift).

```html
<link rel="preload" href="/fonts/plus-jakarta-sans-var.woff2"
      as="font" type="font/woff2" crossorigin>
```

`crossorigin` is required on font preloads, even for same-origin files, or the browser fetches the font twice.

### `font-display` choices

| Value | Behaviour | Use for |
| :--- | :--- | :--- |
| `swap` | Fallback shows immediately; brand font swaps in whenever it arrives. | Body text with a good metric-matched fallback. |
| `optional` | Brand font is used only if it arrives almost immediately; otherwise the fallback stays for that page view. | Performance-critical pages; zero late layout shift. |
| `fallback` | Short block, short swap window. | A middle ground for display faces. |
| `block` | Invisible text while loading. | Avoid; only icon fonts, and you should not be using icon fonts. |

### Metric-matched fallback pattern

```css
@font-face {
  font-family: "Plus Jakarta Sans";
  src: url("/fonts/plus-jakarta-sans-var.woff2") format("woff2");
  font-weight: 200 800;
  font-display: swap;
}

/* A local system font, reshaped to occupy the same space as the web font. */
@font-face {
  font-family: "Plus Jakarta Sans Fallback";
  src: local("Arial");
  size-adjust: 100%;        /* COMPUTE, do not guess */
  ascent-override: 100%;    /* COMPUTE */
  descent-override: 0%;     /* COMPUTE */
  line-gap-override: 0%;    /* COMPUTE */
}
```

The percentages above are placeholders. Generate real values with a tool that reads the font files:

- **Fontaine** (`unjs/fontaine`) generates fallback `@font-face` rules automatically in Vite, Nuxt, and similar build setups.
- **Capsize** (`seek-oss/capsize`) exposes font metrics and can create fallback overrides.
- **Next.js `next/font`** generates a size-adjusted fallback for Google and local fonts automatically.

If none of these is available, say so in the brief and use `font-display: optional` instead of guessing override values.

### Shopify note

Fonts from Shopify's font library load through the `font_face` Liquid filter (see `platform-mapping.md`). Custom brand fonts go in `assets/` with their own `@font-face`; confirm the license allows web embedding on a commercial store.

---

## 7. Type tokens checklist

- [ ] `--font-display`, `--font-sans`, optional `--font-mono`, each with a real fallback stack
- [ ] Fluid scale generated by `scripts/type_scale.py`, body at least 16px
- [ ] `--leading-*`, `--tracking-*`, `--measure` defined
- [ ] `--numeric-price` applied to every price, total, and quantity
- [ ] One preloaded WOFF2, `crossorigin` set
- [ ] Fallback metrics computed by a tool, or `font-display: optional` documented
- [ ] Licenses confirmed and noted in the brief
