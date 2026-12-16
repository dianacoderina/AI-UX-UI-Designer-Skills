# Platform Notes — Where Storefront Issues Actually Live

*Part of [`ecommerce-ux-auditor`](../SKILL.md) · By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Read this in **Phase 1 (Scope)** once you know the platform, and again in **Phase 6 (Fix)** before editing code. A finding is only useful if the fix lands in the right file — or, just as often, in a settings panel or an app configuration rather than in code.

File paths below reflect common conventions at the time of writing. Themes and frameworks move: always confirm the path exists in *this* repo before citing it.

---

## How to tell what you are looking at

| Signal | Likely platform |
| :--- | :--- |
| `cdn.shopify.com` assets, `Shopify.theme` in the console, `/products/<handle>` and `/collections/<handle>` URLs | Shopify (Liquid theme) |
| `/wp-content/`, `woocommerce` body classes, `/product/<slug>/` URLs | WooCommerce on WordPress |
| `__NEXT_DATA__` or `/_next/` assets | Next.js (headless; check for Shopify Storefront API, BigCommerce, Medusa, Saleor, commercetools behind it) |
| `@shopify/hydrogen` in `package.json`, `app/routes/` with `products.$handle` | Shopify Hydrogen |
| `/stencil/` assets, `templates/pages/product.html` | BigCommerce Stencil |
| `static1.squarespace.com`, `wixstatic.com` | Hosted builder — audit findings mostly become settings changes and custom CSS |

---

## Shopify (Online Store 2.0 themes, Dawn-style)

### Theme map

| Area | Where to look |
| :--- | :--- |
| Global shell, `<html lang>`, viewport meta, skip link, `content_for_header` | `layout/theme.liquid` |
| Page composition (which sections, in which order) | `templates/*.json` (e.g. `product.json`, `collection.json`) — edited by the theme editor |
| PDP | `sections/main-product.liquid`, variant picker snippet (`snippets/product-variant-picker.liquid` or similar), `snippets/price.liquid`, buy buttons snippet |
| Product cards | `snippets/card-product.liquid` (or `product-card.liquid`) |
| Collection grid & filters | `sections/main-collection-product-grid.liquid`, `snippets/facets.liquid` |
| Search | `sections/main-search.liquid`, predictive search section/snippet |
| Cart drawer / cart page | `snippets/cart-drawer.liquid`, `sections/main-cart-items.liquid`, `sections/main-cart-footer.liquid` |
| Header / menu / announcement bar | `sections/header.liquid`, `sections/announcement-bar.liquid`, `snippets/header-drawer.liquid` |
| Global CSS tokens and focus styles | `assets/base.css` (or `theme.css`), plus colour schemes in `config/settings_data.json` |
| JS behaviour (drawers, variant change, focus trap) | `assets/global.js`, `assets/product-form.js`, `assets/cart-drawer.js`, custom elements per component |
| Theme settings (colours, type, badges) | `config/settings_schema.json` (definitions) and `config/settings_data.json` (values) — many "code" issues are one setting away |
| Microcopy, button labels, accessible strings | `locales/*.json` (e.g. `accessibility.close`, `products.product.sold_out`) |

### Shopify-specific issues to check

- **Colour schemes:** contrast failures usually come from a theme colour scheme, not a single element. Fix the scheme in the theme editor (or `settings_data.json`) and note every section that uses it.
- **Apps inject UI you cannot see in the theme code.** Popups, review widgets, chat, upsells, and "trust badges" arrive through app embeds (Theme editor → App embeds) or app blocks, and through scripts in `content_for_header`. Identify the app by script host in the snippet's `performance.resources.thirdPartyHosts` and the overlay selector. The fix is usually an app setting or disabling the embed — not editing Liquid.
- **Images:** use the `image_url` filter with explicit widths and `image_tag` with `widths`/`sizes`; make sure the first product image and the hero are not lazy-loaded and carry width/height.
- **Sold-out variants:** check how the variant picker renders unavailable combinations (disabled, crossed out, hidden) and whether the state is exposed to assistive technology.
- **Checkout:** Shopify's checkout is hosted. Branding and some content are changed in the checkout editor (Settings → Checkout) or via checkout extensions on eligible plans; you cannot edit its markup from the theme. Record checkout findings as "settings" or "owner decision".
- **Translations:** missing `accessibility.*` locale keys produce unnamed buttons in other languages; check non-default locales if the store sells internationally.

### Shopify tooling

```bash
shopify theme dev           # local preview with hot reload (prints a 127.0.0.1 URL)
shopify theme check         # Liquid linter; includes image and performance checks
shopify theme pull          # get the live theme files before editing
```

Edit a **duplicate** or development theme, never the live theme directly.

---

## WooCommerce (WordPress)

### Theme map

| Area | Where to look |
| :--- | :--- |
| Classic themes: template overrides | `wp-content/themes/<theme>/woocommerce/` — `single-product.php`, `content-product.php`, `single-product/add-to-cart/variable.php`, `cart/cart.php`, `checkout/form-checkout.php` |
| Block themes | `templates/single-product.html`, `templates/archive-product.html`, `parts/header.html`; WooCommerce blocks in the Site Editor |
| Cart & Checkout | Cart and Checkout **blocks** (the default on recent installs) or classic shortcodes `[woocommerce_cart]`, `[woocommerce_checkout]` — check which the store uses before proposing fixes |
| Hooks that inject content | `functions.php` or a site plugin: `woocommerce_before_add_to_cart_button`, `woocommerce_single_product_summary`, `woocommerce_after_shop_loop_item` |
| Global styles | `style.css`, `theme.json` (block themes: colour palette, typography, spacing presets) |

### WooCommerce-specific issues to check

- **Plugin sprawl:** popups, sliders, review, wishlist, and "sales notification" plugins each add scripts site-wide and are the most common source of fake-urgency tells, CLS, and unnamed buttons. List them; propose removing or scoping, not patching.
- **Variation selects:** default variable products use `<select>` elements; swatch plugins often replace them with unlabeled `<div>`s. Check the swatch plugin's output for names and keyboard support.
- **Child theme:** never edit the parent theme; put overrides in a child theme or a site plugin.
- **Caching/minification plugins** can reorder scripts and break focus traps — re-test after enabling them.

Local environment: `wp-env` or a LocalWP site; never test fixes on production first.

---

## Headless: Next.js and Shopify Hydrogen

### Next.js storefronts

| Area | Where to look |
| :--- | :--- |
| Routes | `app/(shop)/products/[handle]/page.tsx`, `app/collections/[handle]/page.tsx` (App Router) or `pages/products/[handle].tsx` (Pages Router) |
| Root layout: `<html lang>`, fonts, viewport | `app/layout.tsx` (viewport via the `viewport` export in recent versions) |
| Components | `components/product/*`, `components/cart/*`, `components/layout/*` |
| Images | `next/image` — check `sizes`, that the LCP image is marked as high priority (prop name varies by version), and that remote patterns are configured instead of `unoptimized` |
| Fonts | `next/font` with `display: swap` and fallback metrics to limit shift |
| Data | Storefront/commerce API client in `lib/` — prices and availability formatting often live here |

### Shopify Hydrogen

| Area | Where to look |
| :--- | :--- |
| Routes | `app/routes/products.$handle.tsx`, `app/routes/collections.$handle.tsx`, `app/routes/cart.tsx`, `app/routes/search.tsx` |
| Components | `app/components/` — `ProductForm`, `ProductImage`, `CartMain`, `Aside`/drawer, `Header` |
| Cart mutations and feedback | `CartForm` actions; check that the drawer announces updates (status region) |
| Images and money | `Image` and `Money` components from `@shopify/hydrogen` |

### Headless-specific issues to check

- **Client-side navigation and focus:** after route changes, focus and announcements are not automatic. Check that the new page's `<h1>` or main region receives focus or is announced.
- **Hydration shifts:** price, stock, or cart count rendered client-side after load causes CLS and "flash of wrong price". Prefer server-rendered prices.
- **Component libraries:** headless UI kits (Radix, Headless UI, React Aria) handle focus traps well when used correctly; hand-rolled drawers rarely do.
- **Analytics and tag managers:** often loaded eagerly in the root layout; check INP and third-party host counts.

---

## Other platforms (brief)

| Platform | Where fixes go |
| :--- | :--- |
| **BigCommerce Stencil** | `templates/pages/product.html`, `templates/components/products/`, `assets/scss/`; theme config in `config.json`. |
| **Squarespace / Wix** | Mostly settings, design panel, and custom CSS. Note findings you cannot fix without code injection, and say so. |
| **Medusa / Saleor / commercetools** | The storefront is usually Next.js — use the headless notes above; commerce logic lives in the backend. |

---

## Where each finding type is usually fixed

| Finding type | Shopify | WooCommerce | Headless |
| :--- | :--- | :--- | :--- |
| Contrast | Colour scheme setting | `theme.json` / `style.css` | Design tokens / Tailwind config |
| Unnamed icon buttons | Snippet + `locales/*.json` | Template override / plugin output | Component props |
| Popup / fake urgency | App embed settings | Plugin settings / removal | Component or third-party script |
| Image LCP / CLS | `image_tag` params in section | Theme image functions / lazy-load plugin | `next/image` or `Image` props |
| Late fees / checkout | Shipping & checkout settings | WooCommerce shipping & tax settings | Commerce backend + checkout provider |
| Focus trap in drawer | `assets/*.js` component | Theme / plugin JS | Drawer component |
