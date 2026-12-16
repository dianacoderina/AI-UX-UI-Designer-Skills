# Ready-to-Paste Prompts for UX/UI & E-Commerce Teams

*By Diana Coderina ([diana.coderina.com](https://diana.coderina.com) · [coderina.com](https://coderina.com))*

Copy, swap the bracketed `[details]`, and paste into Claude Code, Antigravity, Cursor, or Codex.

---

## 1. Brand Identity & Design Tokens (Before Any Code)

```text
Read skills/brand-identity-system/SKILL.md and follow it for [my e-commerce brand].
Ask me the discovery questions first and wait for my answers before proposing
colors, typography, or tokens.
```

## 2. Full 7-Stage Product or Storefront Build

```text
Follow skills/design-process-pipeline/SKILL.md to design and build [a mobile-first
product detail page and slide-over cart drawer for a ceramic studio].
Start at Stage 1 (Discovery Grill) and wait for my answers before writing code.
```

## 3. E-Commerce UX & Accessibility Audit

```text
Run skills/ecommerce-ux-auditor/SKILL.md on this codebase / URL: [path or URL].
Score all 9 dimensions from 0–10 against the rubric, list P0–P3 findings with
selector or file:line evidence, and wait for my confirmation before applying fixes.
```

## 4. Competitor Storefront Teardown

```text
Use skills/competitor-design-research/SKILL.md to compare these 3 storefronts:
[Brand A], [Brand B], and [Brand C] on their [collection filtering and PDP flow].
Confirm the scope with me first, capture at 375px and 1440px, then synthesize
table stakes, shared blind spots, and 3 evidence-backed design bets for our site.
```

## 5. Tactile Motion with Emil Kowalski's Skill *(Credited)*

```text
Use Emil Kowalski's emil-design-eng skill (github.com/emilkowalski/skills) to build
a slide-over cart drawer and variant selector that feel physical, responsive, and
respect prefers-reduced-motion. Explain what moves and why before writing code.
```

## 6. Design Review with Garry Tan's `gstack` *(Credited)*

```text
Run gstack /plan-design-review (github.com/garrytan/gstack) on our current UI plan.
Rate each design dimension 0–10, flag any AI slop, and ask one question at a time
for every design decision.
```

## 7. Short-Form SVG Brand Story Video

```text
Follow skills/svg-cartoon-director/SKILL.md to create a 60-second vertical
(1080x1920) hand-inked SVG story for [my brand / story topic].
Ask the discovery questions first and wait for my answers at every stage gate.
```

## 8. Resume a Design Project Mid-Way

```text
Run skills/design-process-pipeline/scripts/pipeline_status.py on this repo, tell me
which stage we are in and what is approved, then continue from the next gate.
```

## 9. Contrast-Check Existing Tokens

```text
Run skills/brand-identity-system/scripts/contrast_check.py on [styles/tokens.css].
Explain every failing pair and propose the smallest colour change that passes
WCAG 2.2 AA in both light and dark themes. Wait for my approval before editing.
```

## 10. Rescue a Messy Page

```text
Use skills/design-process-pipeline/SKILL.md in Rescue mode on [page or route].
Start with the audit, backfill the brief and tokens from what exists, and show me
the plan before rebuilding anything.
```
