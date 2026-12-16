---
name: brand-identity-system
description: Create a complete, production-ready brand identity and CSS design token system before writing UI code. Use when launching a new brand, redesigning an e-commerce storefront, or establishing cohesive visual direction, typography, color contrast, voice, and component tokens.
---

# Brand Identity & Design System

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Never let an agent guess fonts, colors, or tone mid-component. This skill establishes an intentional brand identity and translates it directly into accessible CSS design tokens before a single page is built.

## When to Use

- Starting a new product, portfolio, or e-commerce storefront
- Redesigning an existing site that feels generic or visually inconsistent
- Translating brand moodboards or reference screenshots into code-ready tokens

## Phase 1: Brand Discovery (Ask First, Wait for Answers)

Ask these 5 concise questions before proposing any visual direction:

1. **Who is the brand for, and what do they buy or do?** (Include price tier: everyday, mid-market, editorial luxury, craft/artisan.)
2. **Three words for how it should feel** (e.g., *warm, tactile, unhurried* or *crisp, technical, high-contrast*).
3. **One or two real-world references** (brands, magazines, physical spaces, or screenshots—not "like Apple").
4. **Primary conversion or action** (e.g., add-to-cart on mobile, book a consultation, explore a catalog).
5. **Hard constraints** (existing logo, required brand colors, dark/light mode, Shopify/Next.js/static stack).

Do not generate palettes or code until the user answers.

## Phase 2: Visual & Verbal Identity Direction

Deliver a concise **Brand Identity Brief** (`docs/brand-identity.md`) with:

- **Positioning & Audience Promise**: 2 sentences max.
- **Voice & Microcopy Rules**: How buttons, empty states, cart drawers, and error messages sound (e.g., *warm & direct*, never robotic SaaS filler or fake urgency).
- **Art Direction**:
  - Surface personality (warm paper/cream, crisp gallery white, deep editorial charcoal, etc.)
  - Photography/imagery style (natural light, macro texture, editorial crop ratios—never stock-looking AI gradients)
  - Shape language (sharp 0–2px editorial corners vs. tactile 12–20px rounded cards)
- **Typography Pairing**:
  - 1 Display/Editorial face + 1 UI/Body face (plus optional monospace for prices/SKUs/code)
  - Explicit type scale (`clamp()` fluid headings, body >= 16px, line-height 1.5–1.65 for body, tight tracking on display)
- **Color Architecture (60 / 30 / 10 Rule)**:
  - **60% Canvas & Surfaces**: Background, elevated card, subtle divider
  - **30% Ink & Secondary**: Primary text, muted metadata, secondary surface
  - **10% Accent & Semantic**: Primary CTA, hover state, success/warning/error
  - Verify **WCAG AA contrast** (`>= 4.5:1` body text, `>= 3:1` large text & UI controls) for every text/background pair.

Offer **2–3 distinct directions** briefly if the user hasn't locked one, and wait for their pick.

## Phase 3: Production Design Tokens

Once approved, generate `styles/tokens.css` using the structure in [references/tokens-template.css](references/tokens-template.css):

- Semantic CSS custom properties (`--surface-canvas`, `--ink-primary`, `--accent-cta`, etc.)—never raw hex values inside components.
- E-commerce specific tokens when relevant: `--badge-sale`, `--badge-new`, `--stock-low`, `--trust-surface`, `--price-ink`.
- Spacing scale (4px/8px rhythm), radius scale, elevation shadows, and motion timing curves (`--ease-out-expo`, `--duration-fast`, `--duration-base`).

## Phase 4: Anti-Slop Guardrails

Reject these default AI habits:
- Purple/indigo hero gradients and glowing SaaS bento cards
- Generic Inter/Roboto everywhere with no typographic hierarchy
- Emoji-stuffed feature grids or sparkle icons
- Fake social proof, invented review counts, or unverified metrics
- Low-contrast gray text (`#999` on `#fff`) on product descriptions or prices
