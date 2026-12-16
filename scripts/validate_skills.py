#!/usr/bin/env python3
"""Validate every skill in this repository.

Checks, per skill folder in skills/:
  - SKILL.md exists and starts with YAML frontmatter
  - frontmatter has `name` (matching the folder, kebab-case, <= 64 chars)
    and `description` (non-empty, <= 1024 chars)
  - SKILL.md body length (warns above 500 lines)
  - Python scripts compile

Checks, across every Markdown file in the repo:
  - relative links and images point at files that exist
  - no emoji (the house style is emoji-free)

Also checks that .claude-plugin/*.json parse.

Usage:
  python3 scripts/validate_skills.py            # validate the repo this script lives in
  python3 scripts/validate_skills.py --root DIR # validate another checkout
  python3 scripts/validate_skills.py --strict   # treat warnings as errors

Exit code is 0 when there are no errors, 1 otherwise. Stdlib only (Python 3.9+).
"""

import argparse
import json
import py_compile
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"^(```|~~~)")
# Pictographic emoji ranges. Deliberately allows arrows, box drawing, math symbols,
# rating stars (U+2605/2606) and check/cross marks (U+2713-2717).
EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U0001F000-\U0001F2FF"
    "☀-☄☇-✒✘-➿]"
)
SKIP_DIRS = {".git", "node_modules"}


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"{where}: {msg}")


def parse_frontmatter(text):
    """Return (dict, body_start_line) for simple `key: value` YAML frontmatter."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0
    data = {}
    key = None
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return data, i + 1
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if m:
            key = m.group(1)
            data[key] = m.group(2).strip().strip('"').strip("'")
        elif key and line.startswith((" ", "\t")):
            data[key] = (data[key] + " " + line.strip()).strip()
    return None, 0


def check_skill(skill_dir, root, report):
    rel = skill_dir.relative_to(root)
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        report.error(rel, "missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    fm, body_start = parse_frontmatter(text)
    where = skill_md.relative_to(root)
    if fm is None:
        report.error(where, "missing or unterminated YAML frontmatter")
        return

    name = fm.get("name", "")
    if not name:
        report.error(where, "frontmatter is missing `name`")
    else:
        if name != skill_dir.name:
            report.error(where, f"name `{name}` does not match folder `{skill_dir.name}`")
        if not NAME_RE.match(name) or len(name) > 64:
            report.error(where, f"name `{name}` must be kebab-case and <= 64 chars")

    desc = fm.get("description", "")
    if not desc:
        report.error(where, "frontmatter is missing `description`")
    elif len(desc) > 1024:
        report.error(where, f"description is {len(desc)} chars (max 1024)")

    extra = set(fm) - {"name", "description", "license", "allowed-tools", "metadata"}
    if extra:
        report.warn(where, f"unusual frontmatter keys: {', '.join(sorted(extra))}")

    body_lines = len(text.splitlines()) - body_start
    if body_lines > 500:
        report.warn(where, f"body is {body_lines} lines; consider moving detail into references/")

    for script in sorted(skill_dir.rglob("*.py")):
        try:
            py_compile.compile(str(script), doraise=True, cfile=None)
        except py_compile.PyCompileError as exc:
            report.error(script.relative_to(root), f"does not compile: {exc.msg.strip()}")


def iter_markdown(root):
    for path in sorted(root.rglob("*.md")):
        if not SKIP_DIRS.intersection(path.relative_to(root).parts):
            yield path


def check_markdown(path, root, report):
    where = path.relative_to(root)
    in_fence = False
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if EMOJI_RE.search(line):
            report.warn(f"{where}:{lineno}", "contains emoji (house style is emoji-free)")
        if in_fence:
            continue
        for target in LINK_RE.findall(line):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                continue  # external URL, mailto:, or in-page anchor
            file_part = target.split("#", 1)[0].split("?", 1)[0]
            if not file_part:
                continue
            resolved = (path.parent / file_part).resolve()
            if not resolved.exists():
                report.error(f"{where}:{lineno}", f"broken link -> {target}")


def check_manifests(root, report):
    for path in sorted((root / ".claude-plugin").glob("*.json")):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except ValueError as exc:
            report.error(path.relative_to(root), f"invalid JSON: {exc}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root (default: parent of this script's folder)")
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        print(f"error: no skills/ folder under {root}", file=sys.stderr)
        return 1

    report = Report()
    skills = sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith("."))
    for skill in skills:
        check_skill(skill, root, report)
    md_files = list(iter_markdown(root))
    for md in md_files:
        check_markdown(md, root, report)
    check_manifests(root, report)

    for w in report.warnings:
        print(f"warn   {w}")
    for e in report.errors:
        print(f"error  {e}")
    failed = bool(report.errors) or (args.strict and bool(report.warnings))
    print(f"\n{len(skills)} skills, {len(md_files)} markdown files checked: "
          f"{len(report.errors)} errors, {len(report.warnings)} warnings"
          f" -> {'FAIL' if failed else 'OK'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
