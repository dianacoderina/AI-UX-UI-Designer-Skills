<p align="center">
  <img src="assets/hero-banner.svg" alt="Coderina Skills — Curated Agent Skills for UX/UI Designers & E-Commerce Builders" width="100%" />
</p>

<p align="center">
  <strong>Curated by <a href="https://diana.coderina.com">Diana Coderina</a> · <a href="https://coderina.com">coderina.com</a></strong><br/>
  <em>Process before pixels. Taste before templates.</em>
</p>

---

## Why This Repo Exists

AI coding agents are fast, but without a real design process they produce **AI slop**: purple gradients, generic 3-column icon cards, broken mobile touch targets, and e-commerce flows that hurt conversion.

**Coderina Skills** is a curated collection of agent skills, workflows, and credited community tools designed for **UX/UI designers, brand builders, and e-commerce teams**—helping you guide agents with real design discipline instead of *"prompt and pray."*

---

## 1. Original Coderina Skills

Ready-to-use `SKILL.md` packs you can drop into `.claude/skills/`, `.gemini/skills/`, Cursor, or Codex—or paste directly into a chat.

| Skill | What It Solves | Link |
| :--- | :--- | :--- |
| **Brand Identity & Design System** | Locks positioning, voice, typography, WCAG-checked 60/30/10 palette, and CSS tokens before any UI code is written. | [`skills/brand-identity-system`](skills/brand-identity-system/SKILL.md) |
| **7-Stage Design Process Pipeline** | Enforces a real studio workflow: Discovery Grill → Brief → IA → Tokens → Tasks → Build → Autonomous QA. | [`skills/design-process-pipeline`](skills/design-process-pipeline/SKILL.md) |
| **E-Commerce UX & A11y Auditor** | Audits PDPs, collection filters, cart drawers, mobile ergonomics, WCAG 2.1 AA contrast, and AI-slop tells. | [`skills/ecommerce-ux-auditor`](skills/ecommerce-ux-auditor/SKILL.md) |
| **Competitor Design Research** | Turns scattered inspiration screenshots and competitor storefronts into a structured teardown and 3 concrete design bets. | [`skills/competitor-design-research`](skills/competitor-design-research/SKILL.md) |
| **Short-Form SVG Cartoon Director** | Directs 60-second vertical (`1080x1920`) hand-inked SVG animated stories with Web Audio—zero stock art or raster slop. | [`skills/svg-cartoon-director`](skills/svg-cartoon-director/SKILL.md) |

---

## 2. Credited Community Legends *(Showcased As-Is)*

Great curation gives full credit to the builders who raised the bar. These established skills are showcased as they are, linked directly to their original repositories:

| Creator & Skill | Why It's Here | Repository & Install |
| :--- | :--- | :--- |
| **Garry Tan (YC)** — **`gstack`** | Turns your agent into a full review team (`/plan-design-review` scores dimensions 0–10, catches AI slop, and asks one question per choice; `/design-review`, `/review`, `/investigate`). | [garrytan/gstack](https://github.com/garrytan/gstack)<br>`/plugin marketplace add garrytan/gstack` |
| **Emil Kowalski** — **`emil-design-eng`** | Motion & interaction craft: tactile button presses, menus, toasts, drawers, and knowing *when not to animate*. | [emilkowalski/skills](https://github.com/emilkowalski/skills)<br>`npx skills@latest add emilkowalski/skills` |
| **Vercel Labs** — **`web-design-guidelines`** | Pre-launch UI & interaction review for missed details and usability gaps. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)<br>`npx skills add vercel-labs/agent-skills --skill web-design-guidelines` |
| **Together AI (`Nutlope`)** — **`Hallmark`** | 50 curated looks, real credited photography, zero invented metrics, and 8-width responsive checks. | [Nutlope/hallmark](https://github.com/Nutlope/hallmark)<br>`npx skills add nutlope/hallmark -g` |
| **Paul Bakaus** — **`Impeccable`** | Recognizes 68 AI-slop patterns and responds to real design critique words like *"bolder"* or *"quieter"*. | [pbakaus/impeccable](https://github.com/pbakaus/impeccable)<br>`npx impeccable install` |
| **Julian Oczkowski** — **`designer-skills`** | 7-step product design process for Claude Code + Playwright MCP (credited inspiration for our adapted pipeline). | [julianoczkowski/designer-skills](https://github.com/julianoczkowski/designer-skills)<br>`npx skills add julianoczkowski/designer-skills` |

See [`guides/credits-and-attributions.md`](guides/credits-and-attributions.md) for the complete list of credited creators.

---

## 3. Guides & Ready-to-Use Prompts

- **[The Anti-Slop Playbook](guides/anti-slop-playbook.md)** — The 3-role order (*Designer → Animator → Reviewer*) and e-commerce anti-slop checklist.
- **[55-Tool Agent Ecosystem Directory](guides/ecosystem-55-tools.md)** — 55 free plugins, skills, and MCP servers organized into 11 teams, with exact install lines.
- **[E-Commerce & UX Prompt Templates](prompts/ecommerce-storefront-prompts.md)** — Copy-paste prompts for brand discovery, PDPs, audits, and motion.
- **[Interactive Desktop Showcase](docs/index.html)** — Static showcase page in the `diana.coderina.com` aesthetic (ready for GitHub Pages).

---

## Quick Start

### Use without installing anything
Paste this into Claude, Cursor, or your agent chat:

```text
Read skills/brand-identity-system/SKILL.md from this repo and follow it step by step
to create a brand identity and CSS token system for [my store / project].
Ask your discovery questions first and wait for my answers.
```

### Or copy skills into your project
Copy any folder from `skills/` into your project's `.claude/skills/` or `.gemini/skills/` directory, and your agent will pick it up automatically.

---

<p align="center">
  Made with care by <a href="https://diana.coderina.com">Diana Coderina</a> · <a href="https://coderina.com">coderina.com</a> · MIT License
</p>
