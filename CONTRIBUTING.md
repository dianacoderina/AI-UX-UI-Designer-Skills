# Contributing to Coderina Skills

Thank you for wanting to make agents better designers. This repo holds two kinds of work, and they have different rules.

| Area | What lives here | How to contribute |
| :--- | :--- | :--- |
| `skills/` | Original Coderina skills | Improvements welcome via pull request, following the skill anatomy below |
| `guides/credits-and-attributions.md`, `guides/ecosystem-55-tools.md` | Credited community tools, showcased as-is | Corrections to links, install lines or descriptions; authors may ask for changes at any time |
| `guides/`, `prompts/` | Playbooks and copy-paste prompts | Keep them short, practical and linked to a skill |

---

## Skill anatomy

Every skill follows the same shape so the collection reads as one system.

```text
skills/<skill-name>/
├── SKILL.md          # required: frontmatter + the workflow (aim for under 500 lines)
├── references/       # deep material, loaded only when SKILL.md says to
├── templates/        # skeletons for the documents the skill produces
├── scripts/          # deterministic helpers (Python 3.9+ stdlib only)
└── assets/           # files copied into the user's project (starter HTML, CSS)
```

`SKILL.md` sections, in order:

1. YAML frontmatter with `name` (matches the folder, kebab-case) and `description` (what it does and when to use it, written with the phrases a user would actually say; under 1024 characters).
2. Title, byline, and a one-paragraph promise.
3. **At a glance** table: input, output files, time, gates.
4. **When to use** and **When not to use**, pointing to sibling skills.
5. The workflow: numbered phases with a goal, steps, a deliverable and a `> **Gate —**` line that tells the agent exactly where to stop and wait for the user.
6. **Definition of done** checklist.
7. **Anti-patterns**, each paired with the better alternative.
8. A short worked example with a fictional brand.
9. **Pairs well with** and a **Reference files** index that says when to read each file.

## House rules

- **Ask, then wait.** Skills gate on user approval before generating anything expensive to undo.
- **No invented proof.** No made-up statistics, reviews, study results or conversion numbers, in skills or in their examples.
- **WCAG 2.2 AA** is the accessibility baseline.
- **No emoji** in skill or guide text.
- **Real tools only.** Every named tool, font, library or MCP server must exist; link to its source.
- **Credit generously.** If a skill adapts someone else's idea, name them and link their repository.
- **Scripts are stdlib-only** and print `--help`, so they run anywhere an agent does.

## Before you open a pull request

```bash
python3 scripts/validate_skills.py
```

The validator checks frontmatter, relative links, emoji, script compilation and the plugin manifests. CI runs the same command on every pull request.

If you change a skill's behavior, add a line to [`CHANGELOG.md`](CHANGELOG.md).
