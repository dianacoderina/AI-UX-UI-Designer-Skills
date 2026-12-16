---
name: design-process-pipeline
description: Run a structured 7-stage UX/UI design process from vague idea to reviewed frontend—discovery grill, design brief, information architecture, design tokens, task breakdown, intentional build, and design QA review. Use when building a real product, dashboard, or e-commerce experience instead of "prompt and pray".
---

# Real Design Process Pipeline (7 Stages)

*Adapted for UX/UI & E-Commerce workflows by Diana Coderina ([diana.coderina.com](https://diana.coderina.com)) — inspired by real-world studio process and Julian Oczkowski's 7-skill design pipeline.*

"Prompt and pray" produces fast chaos. Follow these 7 stages in order so every layout, token, and interaction has a reason to exist.

## Stage 1: Discovery Grill (Stress-Test Requirements)

Before proposing any UI, interrogate the problem:
- **User & Context**: Who is using this, on what device, and in what state of mind?
- **Core Job**: What is the single most important task they must complete?
- **E-Commerce / Product Reality**: Catalog size, variants, shipping/returns clarity, empty states, error states, and edge cases.
- **Success Metric**: How do we know the design works?

Ask clarifying questions in small batches and wait for answers. Do not write application code yet.

## Stage 2: Design & Brand Brief

Inspect the existing repository first (frameworks, components, existing styles). Then write `docs/design-brief.md` covering:
- Problem statement & user mental model
- Emotional tone & visual references
- Responsive priorities (mobile-first vs. desktop workspace)
- Explicit non-goals (what we are *not* building in v1)

## Stage 3: Information Architecture (IA)

Map the structure before styling:
- Sitemap / route hierarchy
- Primary navigation (max 5–7 top-level items) & mobile nav pattern
- Page-by-page content hierarchy (above-the-fold priority, progressive disclosure)
- For e-commerce: Discovery → Collection/Filter → PDP → Cart Drawer → Checkout handoff

## Stage 4: Design Tokens

If the repo does not already have a design system, generate CSS custom properties (surfaces, ink, accent, typography scale, spacing, radius, motion). Use the `brand-identity-system` skill if starting from scratch.

## Stage 5: Brief to Tasks

Break the brief into an ordered checklist in `docs/tasks.md`:
1. Foundation (tokens, typography, layout shell, navigation)
2. Core flows (primary screens, product cards/PDP or core workspace)
3. States & polish (loading, empty, error, hover/focus, mobile breakpoints)
4. Verification (accessibility, responsive widths, visual review)

## Stage 6: Intentional Frontend Build

Execute `docs/tasks.md` step by step. Every component must:
- Consume design tokens (no hardcoded one-off colors or arbitrary font sizes)
- Include real states (hover, focus-visible, disabled, empty, error)
- Respect `prefers-reduced-motion`

## Stage 7: Autonomous Design & UX Review

After building, review the live rendered output (via screenshots, Playwright MCP, or browser inspection) across mobile (375px), tablet (768px), and desktop (1280px+):
- Check visual hierarchy, spacing rhythm, and alignment
- Verify keyboard navigation, focus rings, and contrast
- Remove any AI-slop tells (generic cards, filler copy, decorative clutter)
- Fix issues directly and summarize before/after improvements.
