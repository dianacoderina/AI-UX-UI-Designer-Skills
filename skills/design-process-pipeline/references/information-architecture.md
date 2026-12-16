# Information Architecture Reference

*Stage 3 reference for the [design-process-pipeline](../SKILL.md).*

Read this when starting Stage 3, when choosing a navigation pattern, or when documenting as-is and to-be structure in Rescue mode. Output goes into `docs/information-architecture.md` using [templates/information-architecture.md](../templates/information-architecture.md).

---

## 1. Sitemap notation

Use a plain-text tree. It diffs cleanly, renders everywhere, and an agent can read it back.

```text
/                          Home                         [P1] [nav]
├── /shop                  All products                 [P1] [nav]
│   ├── /shop/[collection] Collection (template)        [P1]
│   └── /search?q=         Search results (template)    [P2] [utility]
├── /products/[slug]       Product detail (template)    [P1]
├── /cart                  Cart page (drawer fallback)  [P1] [utility]
├── /about                 Studio story                 [P2] [nav]
├── /shipping-returns      Policy                       [P2] [footer]
├── /contact               Contact form                 [P3] [footer]
└── /404                   Not found                    [P2] [system]
```

| Marker | Meaning |
| :--- | :--- |
| `[P1]` `[P2]` `[P3]` | Build priority, which becomes task order in Stage 5 |
| `[nav]` | Appears in primary navigation |
| `[footer]` | Footer only |
| `[utility]` | Header utility area (search, account, cart) |
| `[system]` | Error, empty, maintenance, offline |
| `(template)` | One design, many instances. Design it once with real extreme content (longest title, missing image) |

Always include the system pages: 404, empty search, empty cart, and any error or offline state the platform can produce.

---

## 2. Navigation patterns

Cap top-level items at 5 to 7. If you need more, the grouping is wrong, not the nav.

| Pattern | Use when | Avoid when | Notes |
| :--- | :--- | :--- | :--- |
| **Bottom tab bar** (mobile) | App-like products with 3 to 5 frequent, peer destinations | Content sites and storefronts with deep catalogs | Labels under icons always. Respect safe-area insets. Targets 44x44 |
| **Drawer / off-canvas** (mobile) | Storefronts and content sites with more than 5 destinations | Fewer than 4 items: just show them | Trap focus while open, return focus to the trigger on close, close on Escape |
| **Visible top links** (desktop) | Up to ~6 items that fit at 1024px | Labels that wrap or truncate | Test at 1024, not just 1440 |
| **Mega menu** (desktop) | Catalogs with 2 levels of collections and real merchandising needs | Fewer than ~15 destinations total | Open on click or on hover-with-delay plus click; fully keyboard operable; no content hidden only on hover |
| **Tabs** | Switching views of the same object (PDP details, dashboard panels) | Navigating between unrelated pages | Use the ARIA tabs pattern or plain links, not a hybrid |
| **Sidebar** (desktop app) | Dashboards and tools with persistent sections | Marketing pages | Collapsible to icons only if every icon has a tooltip and accessible name |
| **Sticky header** | Storefronts where cart and search must stay reachable | Pages where vertical space is scarce on mobile | Keep it short; ensure focused elements are never hidden beneath it (SC 2.4.11), e.g. `scroll-padding-top` |

**Search placement.** For catalogs over ~50 products, search is a first-class header control, not hidden in a drawer.

**Cart placement.** Top right with a live item count; announce count changes politely to assistive tech (`aria-live="polite"`).

---

## 3. Content priority per page type

Write a priority stack for every key page: what must be visible on first load at 375px, then what follows.

| Page | First screen at 375px | Next | Progressive disclosure |
| :--- | :--- | :--- | :--- |
| **Home (store)** | Value proposition in one line, one hero product or collection, path into the catalog | Collections, signature products, real social proof if it exists | Story, press, newsletter |
| **Collection** | Title, product count, filter and sort triggers, first row of products | Grid with consistent aspect ratio, price, swatches | Collection description (below grid or collapsible) |
| **PDP** | Images, title, price, variant selector, availability or lead time, Add to cart | Delivery estimate, returns line, key details | Full description, care, specs, reviews, related |
| **Cart drawer** | Items, quantity controls, subtotal, checkout button | Shipping threshold progress, notes | One curated cross-sell row at most |
| **Landing page** | Headline matching the traffic source, sub-line, primary CTA, product visual | Proof, how it works, objection handling | FAQ, secondary CTA |
| **Dashboard** | The 3 key metrics with comparisons, the primary action | Supporting charts and tables | Settings, exports, history |
| **Onboarding step** | Step title, the one input or choice, continue | Progress indicator, skip | Help text, examples |
| **Portfolio** | Name, point of view, strongest project | Project grid | About, process, contact |

---

## 4. E-commerce funnel IA

```text
Discovery ──▶ Collection + filters ──▶ PDP ──▶ Cart drawer ──▶ Checkout handoff
  (home,        (facets, sort,          (variant,    (edit qty,      (platform-hosted
   search,       result count,           price,       subtotal,       checkout; do not
   social)       empty results)          lead time)   threshold)      redesign it)
```

For each step, document:

| Step | Must answer | Trust content | Unhappy paths |
| :--- | :--- | :--- | :--- |
| Discovery | "Is this shop for me?" | Real studio story, real photography | Slow hero image, no-JS |
| Collection | "Which one?" | Consistent pricing display, stock signals | Zero results for a filter combination; offer to clear filters |
| PDP | "Is this the right one, and when will it arrive?" | Returns line, delivery estimate, real reviews only | Sold-out variant, price changed, image fails to load |
| Cart | "What will I pay in total?" | Shipping cost or threshold, accepted payments | Item went out of stock, quantity limit, empty cart |
| Checkout handoff | "Is this safe?" | Platform checkout branding consistent with store | Session expired, payment declined (platform-owned) |

**Filter rules of thumb.** Show active filters as removable chips. Always show the result count. Apply filters without a full page jump on desktop; on mobile, use a sheet with an explicit "Show N results" button. Keep filter state in the URL.

---

## 5. Route and URL conventions

| Rule | Example |
| :--- | :--- |
| Lowercase, hyphenated, human-readable | `/shipping-returns`, not `/ShippingReturns` |
| Nouns for collections, slugs for items | `/shop/teapots`, `/products/celadon-kyusu` |
| One canonical URL per product | Variants as query params: `/products/celadon-kyusu?variant=small` |
| Filters and sort in the query string | `/shop/cups?glaze=celadon&sort=price-asc` |
| Keep existing URLs in a redesign | Or add 301 redirects, logged in the decision log |
| No dates or IDs in content URLs unless the platform requires them | `/journal/firing-a-kiln` |
| Mirror routes in the framework's file structure | Note the mapping in the IA doc |

---

## 6. Card sorting lite

When grouping is unclear (more than ~15 destinations, or stakeholders disagree), run a lightweight sort in chat:

1. List every content item or destination as a flat, numbered list (15 to 40 items).
2. Propose two alternative groupings: one by **user task** ("Find a gift", "Care for my pieces"), one by **object** ("Teapots", "Cups", "Sets").
3. Ask the person to pick one, or to move up to five items between groups.
4. Check each group label against the brief's audience language: would that user use this word?
5. Log the chosen grouping and the rejected one, with the reason, in the decision log.

If the person can recruit real users, suggest an open card sort with a handful of participants using an online card-sorting tool, and treat this in-chat version as the hypothesis to test.

---

## 7. Flow notation

Write flows as numbered steps with branches. Every primary flow gets at least one unhappy path.

```text
Flow: Buy a teapot (mobile)
1. Lands on / from Instagram link
2. Taps "Teapots" collection card
3. Filters glaze = celadon            → 0 results: show "Clear filters" and 3 nearest matches
4. Opens PDP, selects size "Small"    → sold out: disabled swatch, "Sold out, next batch in April"
5. Adds to cart → drawer opens, focus moves to drawer heading
6. Sees subtotal + "Ships in 2 to 3 weeks"
7. Taps Checkout → platform checkout   → session expired: return to cart with items intact
```

---

## 8. Rescue mode: as-is vs to-be

Document the current structure first, then the target, then the migration.

| As-is | Problem | To-be | Migration |
| :--- | :--- | :--- | :--- |
| `/collections/all-products-2` | Duplicate of `/shop` | `/shop` | 301 redirect |
| 9 top-level nav items | Exceeds 7, two are footer content | 5 items + footer | Move Policy and FAQ to footer |
| Cart as separate page only | Context lost on add | Drawer + page fallback | Keep `/cart` route |
