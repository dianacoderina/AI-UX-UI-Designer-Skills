# Changelog

All notable changes to Coderina Skills. Dates are ISO 8601.

## 1.1.0 — 2026-12-16

Every original skill was rebuilt in depth, with one shared anatomy: At a glance, explicit approval gates, Definition of done, Anti-patterns, a worked example, and progressive-disclosure reference files.

### Skills

- **brand-identity-system**
  - Phased workflow with a "just pick for me" path and direction cards.
  - Five new references: discovery, typography, colour, voice and microcopy, platform mapping.
  - Brief and direction-card templates.
  - Scripts: `contrast_check.py`, `type_scale.py`, `oklch_ramp.py`.
  - The token template is now two-layer, with dark mode, focus and motion tokens.
  - Fixed: the old template failed WCAG AA. Button text on the accent was 4.26:1 and the strong border was under 3:1. The new template passes every default pair in light and dark mode.
  - Breaking: `--status-success`, `--status-warning` and `--status-error` are replaced by `-ink` and `-surface` pairs.
- **design-process-pipeline**
  - Entry and exit criteria for every stage.
  - Full, Sprint and Rescue modes.
  - Resume protocol built on `Status:` lines.
  - Four references, five templates, and `pipeline_status.py`.
- **ecommerce-ux-auditor**
  - Upgraded to WCAG 2.2 AA.
  - Nine weighted dimensions with a written 0–10 rubric.
  - P0–P3 severities with required evidence.
  - Page checklists, slop-tell catalog, platform notes.
  - Read-only in-browser `audit-snippet.js`; `scorecard.py` and `contrast.py`.
- **competitor-design-research**
  - Scope gate and ethical capture protocol.
  - Ten scored lenses and flow checklists.
  - Synthesis methods and the Design Bet format.
  - Templates and `teardown_matrix.py`.
- **svg-cartoon-director**
  - Seven gated stages, including an animatic pass and export QA.
  - References for story, character design, cinematography, animation engine, Web Audio and export.
  - Design sheet, shot list and production log templates.
  - A working `assets/starter-template.html`, with debug, still-frame and frame-stepping modes.
  - `caption_timer.py` splits a script into timed captions.

### Repository

- Claude Code plugin and marketplace manifests in `.claude-plugin/`.
- `scripts/validate_skills.py` checks frontmatter, links, emoji, scripts and manifests; GitHub Actions runs it on every push and pull request.
- `CONTRIBUTING.md` and this changelog.
- README: install options, a skills workflow map and a repository map.
- Showcase page: updated cards.
- New prompts for resuming a pipeline, contrast checks and rescue mode.

## 1.0.0 — 2026-12-16

- Initial curated repository: five original skills, credited community showcase, guides, prompts and showcase page.
