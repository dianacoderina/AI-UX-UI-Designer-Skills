<p align="center">
  <img src="assets/hero-banner.svg" alt="Coderina Skills — Curated Agent Skills for UX/UI Designers & E-Commerce Builders" width="100%" />
</p>

<p align="center">
  <strong>Curated by <a href="https://diana.coderina.com">Diana Coderina</a> · <a href="https://coderina.com">coderina.com</a></strong><br/>
  <em>Process before pixels. Taste before templates.</em>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#1-original-coderina-skills">Skills</a> ·
  <a href="#how-the-skills-fit-together">Workflow</a> ·
  <a href="#2-credited-community-legends-showcased-as-is">Credits</a> ·
  <a href="#3-guides--ready-to-use-prompts">Guides</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

---

## Why this repo exists

AI coding agents are fast, but without a real design process they produce **AI slop**: purple gradients, generic 3-column icon cards, broken mobile touch targets, invented reviews, and e-commerce flows that hurt conversion.

**Coderina Skills** is a collection of agent skills, workflows and credited community tools for **UX/UI designers, brand builders and e-commerce teams**. Each skill gives your agent a studio discipline: ask first, decide on paper, stop at gates for your approval, build from tokens, and prove the result with evidence.

---

## Install

**Claude Code: the whole pack as a plugin**

```text
/plugin marketplace add dianacoderina/coderina-skills
/plugin install coderina-skills@coderina-skills
```

**Any agent: copy individual skills**

Copy any folder from [`skills/`](skills) into your project's `.claude/skills/`, `.gemini/skills/`, Cursor rules, or Codex skills folder. Keep the whole folder: `SKILL.md` links to its `references/`, `templates/` and `scripts/`.

**No install: paste into a chat**

```text
Read skills/brand-identity-system/SKILL.md from this repo and follow it step by step
to create a brand identity and CSS token system for [my store / project].
Ask your discovery questions first and wait for my answers.
```

---

## 1. Original Coderina skills

Every skill follows the same anatomy: an **At a glance** table, explicit **Gates** where the agent stops for your approval, a **Definition of done**, **Anti-patterns**, a worked example, and deep reference files loaded only when needed.

| Skill | What it does | What's inside |
| :--- | :--- | :--- |
| **[Brand Identity & Design System](skills/brand-identity-system/SKILL.md)** | Discovery, 2–3 direction cards, then `docs/brand-identity.md` and a two-layer `styles/tokens.css` with dark mode, verified against WCAG 2.2 AA before any UI is built. | 6 references (typography, colour, voice and microcopy, platform mapping for Tailwind v4, Shopify, and Figma) · 2 templates · 3 scripts: contrast matrix, fluid type scale, OKLCH ramp |
| **[7-Stage Design Process Pipeline](skills/design-process-pipeline/SKILL.md)** | Discovery Grill → Brief → IA → Tokens → Tasks → Build → Autonomous QA, gated at every stage. Full, Sprint and Rescue modes; resumes mid-project. | 4 references (question bank, IA patterns, build standards, QA protocol) · 5 templates · `pipeline_status.py` reports where a project is and what comes next |
| **[E-Commerce UX & A11y Auditor](skills/ecommerce-ux-auditor/SKILL.md)** | Scores 9 dimensions against a written rubric, ranks P0–P3 findings with selector or `file:line` evidence, then fixes and re-verifies with before/after proof. | 7 references (rubric, severity, page checklists, WCAG 2.2 checklist, slop tells, Shopify, WooCommerce, and headless notes) · report template · in-browser `audit-snippet.js` · scorecard and contrast scripts |
| **[Competitor Design Research](skills/competitor-design-research/SKILL.md)** | Scoped, ethical capture of public competitor sites, a 1–5 scored teardown across consistent lenses, pattern synthesis, and three evidence-backed design bets. | 4 references (lenses, flow checklists, synthesis methods, capture protocol) · 3 templates · `teardown_matrix.py` finds leaders, table stakes and shared blind spots |
| **[Short-Form SVG Cartoon Director](skills/svg-cartoon-director/SKILL.md)** | Directs 10–60 second vertical (`1080x1920`) SVG stories: script, design sheet, storyboard, animatic, final build, export QA. Original characters only. | 6 references (story, character design, cinematography, animation engine, Web Audio cookbook, export) · 3 templates · a working `starter-template.html` · `caption_timer.py` times 2–4 word captions |

### How the skills fit together

```text
 competitor-design-research ──► brand-identity-system ──► design-process-pipeline ──► ecommerce-ux-auditor
   what others do, and the        positioning, voice,       brief, IA, tasks,            score, prioritize,
   gaps worth betting on          type, colour, tokens      build, autonomous QA         fix, re-verify
                                                     │
                                                     └──► svg-cartoon-director   (brand stories in motion)
```

Use them in sequence for a new storefront, or on their own: an audit before launch, tokens for an existing site, a teardown before a redesign.

### Helper scripts at a glance

All scripts use only the Python 3.9+ standard library and print `--help`.

```bash
python3 skills/brand-identity-system/scripts/contrast_check.py styles/tokens.css
python3 skills/brand-identity-system/scripts/oklch_ramp.py "#b5654b"
python3 skills/design-process-pipeline/scripts/pipeline_status.py .
python3 skills/competitor-design-research/scripts/teardown_matrix.py research/scores.csv
python3 skills/ecommerce-ux-auditor/scripts/scorecard.py audit/scores.json
python3 skills/svg-cartoon-director/scripts/caption_timer.py script.txt
```

---

## 2. Credited community legends *(showcased as-is)*

Great curation gives full credit to the builders who raised the bar. These established skills are linked directly to their original repositories:

| Creator & skill | Why it's here | Repository & install |
| :--- | :--- | :--- |
| **Garry Tan (YC)** — **`gstack`** | Turns your agent into a full review team (`/plan-design-review` scores dimensions 0–10, catches AI slop, and asks one question per choice; `/design-review`, `/review`, `/investigate`). | [garrytan/gstack](https://github.com/garrytan/gstack)<br>`/plugin marketplace add garrytan/gstack` |
| **Emil Kowalski** — **`emil-design-eng`** | Motion and interaction craft: tactile button presses, menus, toasts, drawers, and knowing *when not to animate*. | [emilkowalski/skills](https://github.com/emilkowalski/skills)<br>`npx skills@latest add emilkowalski/skills` |
| **Vercel Labs** — **`web-design-guidelines`** | Pre-launch UI and interaction review for missed details and usability gaps. | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)<br>`npx skills add vercel-labs/agent-skills --skill web-design-guidelines` |
| **Together AI (`Nutlope`)** — **`Hallmark`** | 50 curated looks, real credited photography, zero invented metrics, and 8-width responsive checks. | [Nutlope/hallmark](https://github.com/Nutlope/hallmark)<br>`npx skills add nutlope/hallmark -g` |
| **Paul Bakaus** — **`Impeccable`** | Recognizes 68 AI-slop patterns and responds to real design critique words like *"bolder"* or *"quieter"*. | [pbakaus/impeccable](https://github.com/pbakaus/impeccable)<br>`npx impeccable install` |
| **Julian Oczkowski** — **`designer-skills`** | 7-step product design process for Claude Code + Playwright MCP (credited inspiration for our adapted pipeline). | [julianoczkowski/designer-skills](https://github.com/julianoczkowski/designer-skills)<br>`npx skills add julianoczkowski/designer-skills` |

See [`guides/credits-and-attributions.md`](guides/credits-and-attributions.md) for the complete list of credited creators.

---

## 3. Guides & ready-to-use prompts

- **[The Anti-Slop Playbook](guides/anti-slop-playbook.md)** — The 3-role order (*Designer → Animator → Reviewer*) and an e-commerce anti-slop checklist.
- **[55-Tool Agent Ecosystem Directory](guides/ecosystem-55-tools.md)** — 55 free plugins, skills and MCP servers organized into 11 teams, with exact install lines.
- **[E-Commerce & UX Prompt Templates](prompts/ecommerce-storefront-prompts.md)** — Copy-paste prompts for brand discovery, PDPs, audits, research and motion.
- **[Interactive Desktop Showcase](docs/index.html)** — Static showcase page in the `diana.coderina.com` aesthetic (ready for GitHub Pages).

---

## Repository map

```text
coderina-skills/
├── .claude-plugin/        plugin + marketplace manifests (Claude Code)
├── skills/                five original skills, each with references/, templates/, scripts/
├── guides/                playbook, ecosystem directory, credits
├── prompts/               copy-paste prompts
├── docs/                  showcase page (GitHub Pages)
├── scripts/               validate_skills.py — repo-wide checks, also run in CI
└── assets/                banner and diagrams
```

Contributions are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md) and the [CHANGELOG](CHANGELOG.md).

---

<p align="center">
  Made with care by <a href="https://diana.coderina.com">Diana Coderina</a> · <a href="https://coderina.com">coderina.com</a> · MIT License
</p>
