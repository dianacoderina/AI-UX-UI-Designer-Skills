# Build Tasks - [Project name]

Status: Draft
Approved by: [Name, YYYY-MM-DD]

<!-- pipeline-status -->
Mode: [Full | Sprint | Rescue]
Current stage: 5 - Brief to Tasks
Next gate: Plan approval
Open P0/P1: 0
Last updated: [YYYY-MM-DD]
<!-- /pipeline-status -->

> Source of truth for pipeline progress. Update the status block after every section and every gate. Tick a box only when its acceptance line is met. Sources: `docs/design-brief.md`, `docs/information-architecture.md`, `styles/tokens.css`.

---

## Foundation

- [ ] **F1. Wire tokens.** Import `styles/tokens.css` globally; remove legacy variables.
  Accept: grep for raw hex/rgb outside tokens returns only logged exceptions. *(Tokens)*
- [ ] **F2. Base typography and global styles.** Body, headings, links, focus ring, reduced-motion rule.
  Accept: type scale renders at 375 and 1280; focus ring visible on links. *(Tokens: type, focus)*
- [ ] **F3. Layout shell.** Header, main, footer, skip link, max-width container.
  Accept: landmarks present; no overflow at 320. *(IA 2)*
- [ ] **F4. Navigation.** [Drawer < 1024px, top links >= 1024px].
  Accept: keyboard operable, Escape closes, focus returns to trigger. *(IA 2)*

**Checkpoint A** - show shell and nav at 375 and 1280. Wait for go-ahead.

## Core flows

- [ ] **C1. [Highest-priority page or component].**
  Accept: [priority stack from IA 4 visible on first screen at 375]. *(IA 4, Brief 3)*
- [ ] **C2. [Next].**
  Accept: [...]
- [ ] **C3. [Primary flow end to end].**
  Accept: [flow from IA 5 completes by keyboard and touch]. *(IA 5)*

**Checkpoint B** - demo the primary flow end to end. Wait for go-ahead.

## States and polish

- [ ] **S1. Loading states** for [components]. Accept: no layout shift; double submit prevented.
- [ ] **S2. Empty states** for [cart, search, lists]. Accept: each offers a next action.
- [ ] **S3. Error states** for [forms, requests]. Accept: specific message beside the control, announced.
- [ ] **S4. Component state matrices** complete (hover, focus-visible, active, disabled, selected).
- [ ] **S5. Breakpoint pass** at 320, 768, 1024, 1440. Accept: no overflow, no clipped content.
- [ ] **S6. Motion.** One focal moment; reduced-motion variant. *(Brief 4)*
- [ ] **S7. Content honesty.** All placeholders labelled and listed; no invented proof.

## Verification

- [ ] **V1. Layout and overflow pass** at all QA widths.
- [ ] **V2. Keyboard and focus pass** (SC 2.4.7, 2.4.11).
- [ ] **V3. Contrast pass** (SC 1.4.3, 1.4.11).
- [ ] **V4. Target size pass** (SC 2.5.8; 44x44 for primary actions).
- [ ] **V5. States pass** (forced empty, error, loading, sold out, long content).
- [ ] **V6. Slop-tell scan** against the brief's slop guard.
- [ ] **V7. `docs/qa-report.md` written** and presented at the gate.

---

## Deviations

| Task | Deviation | Logged as |
| :--- | :--- | :--- |
