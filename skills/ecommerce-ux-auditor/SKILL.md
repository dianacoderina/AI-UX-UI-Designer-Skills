---
name: ecommerce-ux-auditor
description: Audit a website or e-commerce storefront for UX heuristics, conversion friction, WCAG accessibility, mobile ergonomics, and AI-slop tells. Use before launch, during redesigns, or when reviewing product pages, collections, cart drawers, and checkout flows.
---

# E-Commerce UX, Accessibility & Anti-Slop Auditor

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Beautiful sites fail when users can't find their size, read the price contrast, or tap the checkout button with one thumb. Use this skill to audit any web app or storefront systematically.

## Audit Dimensions (Score 0–10 Each)

### 1. First Impression & Anti-Slop Check
- Is there a clear value proposition above the fold without generic SaaS/AI clichés?
- Flag and remove: purple/indigo gradient blobs, sparkle/rocket emoji tiles, fake testimonials, invented numbers, and walls of identical 3-column icon cards.
- Check imagery: real product/brand visuals with intentional aspect ratios, proper `alt` text, and zero stretched or blurry crops.

### 2. E-Commerce Merchandising & Conversion Flow
- **Navigation & Search**: Clear categories, visible search, predictable breadcrumbs.
- **Collection / PLPs**: Useful filters (size, color, price, availability), clear product titles, visible pricing, hover/secondary image or swatch clarity, honest stock/badge labels.
- **Product Detail Page (PDP)**:
  - High-clarity gallery + variant selector (disabled states for out-of-stock!)
  - Primary CTA ("Add to Bag / Cart") high-contrast and reachable without hunting
  - Shipping, returns, and sizing info near the decision point—not buried in the footer
- **Cart & Checkout**: Slide-over cart or clear feedback on add, easy quantity +/- and remove, transparent shipping/tax expectations, zero surprise fees.

### 3. UX Heuristics (Nielsen-Grounded)
- **Visibility of system status**: Loading skeletons, active filter pills, "Added to cart" confirmation.
- **Error prevention & recovery**: Inline form validation with human-friendly messages (e.g., *"Enter a valid email like name@domain.com"* instead of *"Invalid input"*).
- **Consistency & standards**: Buttons look like buttons, links look like links, spacing follows a consistent rhythm.

### 4. Accessibility (WCAG 2.1 AA)
- **Contrast**: `>= 4.5:1` for body text, `>= 3:1` for large text, icons, and form borders.
- **Keyboard & Focus**: Tab order matches visual order; every interactive element has a clear `:focus-visible` ring; modals/drawers trap focus and close on `Esc`.
- **Semantics & Labels**: One `<h1>` per page, logical heading levels, `<button>` for actions, `<a href>` for navigation, explicit `<label>` on every input.
- **Touch Targets**: Minimum `44x44px` tap targets on mobile, especially for swatches, quantity steppers, and close buttons.

### 5. Responsive & Mobile Ergonomics
Test at `320px`, `375px`, `768px`, `1024px`, and `1440px`:
- Zero horizontal overflow (`scrollWidth <= innerWidth`)
- Sticky or easily reachable primary CTA on mobile PDPs
- Readable typography without pinch-zooming (`>= 16px` on inputs to prevent iOS auto-zoom).

## Output Format

Deliver the audit in three parts:
1. **Scorecard**: Scores (0–10) per dimension + top 3 highest-impact fixes.
2. **Prioritized Issues**:
   - `P0 (Blocker)`: Broken flows, inaccessible controls, invisible CTAs
   - `P1 (High)`: Friction in PDP/cart, contrast failures, mobile layout issues
   - `P2 (Polish)`: Microcopy, spacing rhythm, subtle visual refinements
3. **Actionable Fixes**: Offer to apply the fixes directly in code, then re-verify.
