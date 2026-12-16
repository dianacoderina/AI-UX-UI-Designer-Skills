# Build Standards

*Stage 6 reference for the [design-process-pipeline](../SKILL.md).*

Read this before writing the first component in Stage 6, and whenever you are unsure how a state, breakpoint, or image should behave. These standards are framework-agnostic; translate them into the project's stack (plain CSS, CSS modules, Tailwind with token-backed theme, styled components).

---

## 1. Component state matrix

Every interactive component implements every state that can occur. Fill this matrix for each component before you call it done.

| State | Trigger | Visual requirement | Behavior requirement |
| :--- | :--- | :--- | :--- |
| **Default** | Rest | Uses tokens only | Has an accessible name |
| **Hover** | Pointer over (`@media (hover: hover)`) | Subtle shift (surface, underline, or shadow token) | Never the only way to reveal content or actions |
| **Focus-visible** | Keyboard focus | Ring from `--focus-ring` token, 3:1 against adjacent colors (SC 1.4.11), at least 2px | Never fully obscured by sticky headers, drawers, or banners (SC 2.4.11) |
| **Active / pressed** | Pointer down or Enter/Space | Pressed feedback (scale or color shift via token) | `aria-pressed` for toggles |
| **Disabled** | Not available | Reduced emphasis; still legible | Explain why nearby ("Sold out"); prefer `aria-disabled` + explanation when the control should stay focusable |
| **Loading** | Async action in progress | Spinner or skeleton sized to final content, no layout shift | Prevent double submit; announce with `aria-busy` or a live region |
| **Empty** | No data or items | Helpful illustration-free message with a next action | Next action is a real link or button |
| **Error** | Validation or request failed | Error token color plus icon or text (never color alone) | Message next to the field, linked with `aria-describedby`; focus moves to the first error on submit |
| **Success** | Action completed | Success token, brief confirmation | Announced politely; does not steal focus unless it opens a new context |
| **Selected / current** | Chosen variant, current nav item | Distinct from hover and focus | `aria-current="page"`, `aria-selected`, or `aria-checked` as the pattern requires |

**Commerce-specific states:** sold out, low stock, on sale (with original price struck through and announced), price loading, added to cart, quantity at maximum.

---

## 2. Token consumption rules

| Rule | Allowed | Not allowed |
| :--- | :--- | :--- |
| Colors only via semantic tokens | `color: var(--ink-primary)` | `color: #2b2118`, `color: rgb(43 33 24)` |
| Components use semantic tokens, not raw palette tokens | `var(--surface-raised)` | `var(--clay-200)` inside a component |
| Font sizes from the type scale | `font-size: var(--text-lg)` | `font-size: 17px` |
| Spacing from the spacing scale | `gap: var(--space-4)` | `margin-top: 13px` |
| Radius, shadow, z-index, duration, easing from tokens | `transition: transform var(--duration-fast) var(--ease-out)` | `transition: all 0.3s ease` |
| New value needed | Add a token, log it in `docs/decision-log.md` | Inline the value "for now" |
| Exceptions | `0`, `1px` hairlines, `100%`, layout fractions, `currentColor` | Anything that encodes brand or rhythm |

**Verification grep** (run before Stage 7; adjust paths and the tokens file location):

```bash
# Raw colors outside the tokens file
grep -rnE '#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(' src --include='*.css' --include='*.scss' --include='*.tsx' --include='*.jsx' --include='*.vue' --include='*.svelte' | grep -v 'tokens.css'

# Pixel font sizes and arbitrary spacing
grep -rnE 'font-size:\s*[0-9.]+px|(margin|padding|gap)[a-z-]*:\s*[0-9]+px' src | grep -v 'tokens.css'

# Tailwind arbitrary values (if the project uses Tailwind)
grep -rnE '\[(#|[0-9]+px)' src
```

Each remaining hit is either fixed or justified in the decision log.

---

## 3. Semantic HTML

| Need | Use | Not |
| :--- | :--- | :--- |
| Navigate to a URL | `<a href>` | `<div onclick>`, `<button>` that changes location |
| Perform an action | `<button type="button">` | `<a href="#">` |
| Page regions | `<header>`, `<nav aria-label>`, `<main>`, `<footer>`, one `<h1>` | Div soup |
| Heading order | Sequential levels reflecting structure | Picking a level for its size (style with tokens instead) |
| Form fields | `<label for>` on every input; `<fieldset>` + `<legend>` for groups (variant swatches) | Placeholder as label |
| Variant swatches | Radio group (`<input type="radio">` styled) with visible label text | Clickable divs |
| Lists of products | `<ul>` / `<li>` with each card's title as a heading or link | Cards with the whole card as a nested-interactive link soup |
| Dialogs and drawers | `<dialog>` or an established accessible primitive; focus trapped, Escape closes, focus returns to trigger | Custom overlay without focus management |
| Skip link | "Skip to content" as the first focusable element | Omitted on pages with long headers |
| Images | Meaningful `alt` for content images; `alt=""` for decorative | Filenames or "image of" as alt |

Prefer native elements before ARIA. When ARIA is needed, follow the matching pattern in the WAI-ARIA Authoring Practices Guide.

---

## 4. Motion and reduced motion

- **One focal moving moment per page** (from the [anti-slop playbook](../../../guides/anti-slop-playbook.md)). Everything else is quiet feedback.
- Animate `transform` and `opacity`. Avoid animating layout properties (`width`, `height`, `top`, `left`).
- Durations and easings come from tokens. Typical UI feedback is short; entrances can be longer, exits shorter.
- No scroll-jacking, no autoplaying carousels. Any auto-moving content longer than five seconds needs a pause control (SC 2.2.2).

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

Use the blanket rule as a safety net, then design reduced variants deliberately (a fade instead of a slide) where motion carries meaning.

---

## 5. Responsive breakpoints

Build mobile-first. Use the project's existing breakpoints if they exist; otherwise start here and log the choice.

| Token | Min width | Typical shift |
| :--- | :--- | :--- |
| base | 0 | Single column, drawer nav, sticky add-to-cart if the PDP is long |
| `--bp-sm` | 480px | Two-column product grid |
| `--bp-md` | 768px | Side-by-side PDP gallery and buy box; filter sidebar may appear |
| `--bp-lg` | 1024px | Visible top nav; three-column grids |
| `--bp-xl` | 1280px | Max content width reached; extra space becomes margin, not stretched lines |

Rules:

- Break where the **content** breaks, not where a device lives. Add a breakpoint when a line gets too long or a row gets cramped.
- Body text line length around 45 to 75 characters (`max-width` in `ch`).
- Use container queries for components that live in different column widths (product cards in a grid versus a cart drawer).
- Test 320px: nothing overflows, nothing is clipped, text reflows without horizontal scrolling (SC 1.4.10).
- Touch targets: at least 24x24 CSS px (SC 2.5.8); use 44x44 for primary actions, quantity steppers, swatches, and nav.
- Support text zoom to 200% without loss of content (SC 1.4.4): size text in `rem`.

---

## 6. Image handling

| Rule | How |
| :--- | :--- |
| Reserve space to prevent layout shift | `aspect-ratio` on the container or `width` and `height` attributes on `<img>` |
| Serve appropriate sizes | `srcset` with width descriptors plus an honest `sizes` attribute |
| Modern formats | AVIF or WebP via `<picture>` or the platform's image CDN, with a fallback |
| Lazy-load below the fold | `loading="lazy"` and `decoding="async"` on below-the-fold images |
| Prioritize the hero / LCP image | No lazy loading on it; `fetchpriority="high"` |
| Consistent product grids | One aspect ratio for all cards, `object-fit: cover` with a sensible `object-position` |
| Broken or missing images | A neutral token-colored placeholder with the product name, not a broken icon |
| Real imagery only | No stock-photo filler, no generated faces posing as customers; mark placeholders clearly |

```html
<img
  src="/img/celadon-kyusu-800.jpg"
  srcset="/img/celadon-kyusu-400.jpg 400w,
          /img/celadon-kyusu-800.jpg 800w,
          /img/celadon-kyusu-1200.jpg 1200w"
  sizes="(min-width: 768px) 50vw, 100vw"
  width="1200" height="1500"
  alt="Celadon side-handle teapot, 350 ml, with bamboo lid knob"
  loading="lazy" decoding="async">
```

---

## 7. Content and copy in the build

- Use the brief's voice. Button labels say what happens ("Add to cart", "Save address"), not "Submit" or "Click here".
- Placeholder content is visibly marked: `[PRODUCT DESCRIPTION - client to supply]`.
- Never invent ratings, review counts, customer numbers, press logos, or testimonials.
- Prices use the platform's currency formatting; sale prices show the original price and announce both.
- Error messages say what went wrong and how to fix it.

---

## 8. Definition of done per component

- [ ] Consumes only tokens (grep clean)
- [ ] State matrix complete for every state that can occur
- [ ] Keyboard operable; focus visible and unobscured
- [ ] Semantic element or correct ARIA pattern
- [ ] Works at 320px and at the widest layout
- [ ] Respects reduced motion
- [ ] Real or clearly labelled placeholder content
- [ ] Task box ticked in `docs/tasks.md` with acceptance line met
