#!/usr/bin/env python3
"""Report where a project stands in the design-process-pipeline.

Scans a project's docs/ folder for the pipeline's stage artifacts, reads each
file's `Status:` line, counts build progress from the checkboxes in
docs/tasks.md, counts open P0/P1 findings in docs/qa-report.md (and
docs/audit.md), and prints the next stage to run.

Python 3.9+ standard library only. Read-only: never modifies files.

Examples:
  python3 pipeline_status.py                 # current directory
  python3 pipeline_status.py ~/code/my-shop  # a project root
  python3 pipeline_status.py ./docs          # a docs folder directly
  python3 pipeline_status.py . --mode sprint # override the recorded mode
  python3 pipeline_status.py . --json        # machine-readable output
"""

import argparse
import json
import os
import re
import sys
from typing import Dict, List, Optional, Tuple

STAGES = [
    # (number, name, candidate filenames in docs/)
    (0, "Audit (Rescue)", ["audit.md"]),
    (1, "Discovery Grill", ["decision-log.md"]),
    (2, "Design Brief", ["design-brief.md"]),
    (3, "Information Architecture", ["information-architecture.md"]),
    (4, "Design Tokens", ["design-tokens.md", "brand-identity.md"]),
    (5, "Brief to Tasks", ["tasks.md"]),
    (6, "Intentional Build", ["tasks.md"]),
    (7, "Autonomous QA", ["qa-report.md"]),
]

# Which stages each mode requires. "optional" stages are checked if present.
MODES = {
    "full": {"required": [1, 2, 3, 4, 5, 6, 7], "merged": {}, "optional": []},
    "sprint": {
        "required": [2, 5, 6, 7],
        "merged": {1: "merged into the sprint brief", 3: "folded into the sprint brief"},
        "optional": [4],
    },
    "rescue": {"required": [0, 1, 2, 3, 4, 5, 6, 7], "merged": {}, "optional": []},
}

TOKEN_FILENAMES = {
    "tokens.css", "_tokens.scss", "tokens.scss", "design-tokens.css",
    "tokens.json", "design-tokens.json",
}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", "vendor", ".venv", "venv", "coverage"}

STATUS_RE = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*)?Status(?:\*\*)?\s*:\s*(?:\*\*)?\s*([A-Za-z][A-Za-z \-]*)", re.I)
MODE_RE = re.compile(r"^\s*(?:[-*]\s*)?(?:\*\*)?Mode(?:\*\*)?\s*:\s*(?:\*\*)?\s*(Full|Sprint|Rescue)\b(?!\s*\|)", re.I)
CHECKBOX_RE = re.compile(r"^\s*[-*]\s+\[( |x|X)\]\s+(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
SEV_RE = re.compile(r"^P([012])\b")


def read(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError):
        return ""


def parse_status(text: str) -> str:
    """Return approved | in review | draft | unknown | none (no Status line)."""
    for line in text.splitlines()[:30]:
        m = STATUS_RE.match(line)
        if m:
            value = m.group(1).strip().lower()
            if value.startswith("approved"):
                return "approved"
            if "review" in value:
                return "in review"
            if value.startswith("draft"):
                return "draft"
            return "unknown"
    return "none"


def parse_mode(texts: List[str]) -> Optional[str]:
    for text in texts:
        for line in text.splitlines()[:40]:
            m = MODE_RE.match(line)
            if m:
                return m.group(1).lower()
    return None


def parse_tasks(text: str) -> Dict[str, object]:
    """Count checkboxes, split into build tasks and verification tasks."""
    section = ""
    build_done = build_total = verify_done = verify_total = 0
    next_task = None
    for line in text.splitlines():
        h = HEADING_RE.match(line)
        if h and len(h.group(1)) == 2:
            section = h.group(2).strip().lower()
            continue
        c = CHECKBOX_RE.match(line)
        if not c or "deviation" in section:
            continue
        ticked = c.group(1).lower() == "x"
        label = re.sub(r"\*\*", "", c.group(2)).strip()
        if "verification" in section:
            verify_total += 1
            verify_done += ticked
        else:
            build_total += 1
            build_done += ticked
            if not ticked and next_task is None:
                next_task = label
    return {
        "build_done": build_done, "build_total": build_total,
        "verify_done": verify_done, "verify_total": verify_total,
        "next_task": next_task,
    }


def count_open_findings(text: str) -> Dict[str, int]:
    """Count table rows with a P0/P1/P2 severity cell whose last cell is 'Open'."""
    counts = {"P0": 0, "P1": 0, "P2": 0}
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        sev = None
        for cell in cells:
            m = SEV_RE.match(cell)
            if m:
                sev = "P" + m.group(1)
                break
        if sev and cells[-1].lower() == "open":
            counts[sev] += 1
    return counts


def find_token_files(root: str, max_depth: int = 4) -> List[str]:
    found = []
    root = os.path.abspath(root)
    for dirpath, dirnames, filenames in os.walk(root):
        depth = dirpath[len(root):].count(os.sep)
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        if depth >= max_depth:
            dirnames[:] = []
        for name in filenames:
            if name in TOKEN_FILENAMES:
                found.append(os.path.relpath(os.path.join(dirpath, name), root))
    return sorted(found)


def resolve_paths(target: str) -> Tuple[str, str]:
    """Return (project_root, docs_dir) for a project root or a docs folder."""
    target = os.path.abspath(os.path.expanduser(target))
    if os.path.isdir(os.path.join(target, "docs")):
        return target, os.path.join(target, "docs")
    if os.path.basename(target) == "docs" or any(
        os.path.exists(os.path.join(target, f)) for f in ("tasks.md", "design-brief.md", "decision-log.md")
    ):
        return os.path.dirname(target), target
    return target, os.path.join(target, "docs")


def build_report(target: str, mode_override: Optional[str]) -> Dict[str, object]:
    root, docs = resolve_paths(target)
    texts: Dict[str, str] = {}
    if os.path.isdir(docs):
        for name in os.listdir(docs):
            if name.endswith(".md"):
                texts[name] = read(os.path.join(docs, name))

    recorded_mode = parse_mode([texts.get(n, "") for n in ("tasks.md", "design-brief.md", "decision-log.md", "audit.md")])
    mode = mode_override or recorded_mode or ("rescue" if "audit.md" in texts else "full")
    spec = MODES[mode]
    token_files = find_token_files(root)
    tasks = parse_tasks(texts.get("tasks.md", ""))
    open_qa = count_open_findings(texts.get("qa-report.md", ""))
    open_audit = count_open_findings(texts.get("audit.md", ""))

    rows = []
    next_stage = None
    for number, name, files in STAGES:
        if number in spec["merged"]:
            rows.append({"stage": number, "name": name, "file": "-", "state": spec["merged"][number], "complete": True, "required": False})
            continue
        if number not in spec["required"] and number not in spec["optional"]:
            continue
        present = [f for f in files if f in texts]
        file_label = present[0] if present else files[0]
        required = number in spec["required"]
        complete = False
        note = ""

        if number == 6:
            done, total = tasks["build_done"], tasks["build_total"]
            if "tasks.md" not in texts or total == 0:
                state = "not started"
            elif done == total:
                state = "done ({}/{} tasks)".format(done, total)
                complete = True
            else:
                state = "in progress ({}/{} tasks)".format(done, total)
                nt = str(tasks["next_task"]).rstrip(". ")
                note = "next task: {}".format(nt if len(nt) <= 72 else nt[:69] + "...")
            file_label = "tasks.md"
        elif not present:
            if number == 4 and token_files:
                state = "tokens file only, no approval record"
                note = "found " + ", ".join(token_files[:3])
                complete = not required  # Sprint: reusing existing tokens is fine
            elif not required:
                state = "not needed (reusing existing tokens)" if number == 4 else "skipped"
                complete = True
            else:
                state = "missing"
        else:
            status = parse_status(texts[present[0]])
            state = {"none": "no Status line"}.get(status, status)
            complete = status == "approved"
            if number == 7:
                if open_qa["P0"]:
                    complete = False
                    note = "{} open P0".format(open_qa["P0"])
                if open_qa["P1"]:
                    note = (note + ", " if note else "") + "{} open P1".format(open_qa["P1"])
            if number == 0 and (open_audit["P0"] or open_audit["P1"]):
                note = "{} P0 / {} P1 open in audit".format(open_audit["P0"], open_audit["P1"])

        rows.append({"stage": number, "name": name, "file": "docs/" + file_label if file_label != "-" else "-",
                     "state": state, "complete": complete, "required": required, "note": note})
        if next_stage is None and required and not complete:
            next_stage = rows[-1]

    warnings = []
    if not os.path.isdir(docs):
        warnings.append("No docs/ folder found at {}".format(docs))
    order = ["audit.md", "decision-log.md", "design-brief.md", "information-architecture.md",
             "design-tokens.md", "brand-identity.md", "tasks.md", "qa-report.md"]
    present_order = [n for n in order if n in texts]
    for i, upstream in enumerate(present_order):
        stale = []
        for downstream in present_order[i + 1:]:
            if upstream in ("design-tokens.md", "brand-identity.md") and downstream in ("design-tokens.md", "brand-identity.md"):
                continue
            if upstream == "decision-log.md":
                continue  # the log is appended to throughout the project
            if parse_status(texts[downstream]) != "approved":
                continue
            if os.path.getmtime(os.path.join(docs, upstream)) > os.path.getmtime(os.path.join(docs, downstream)) + 1:
                stale.append("docs/" + downstream)
        if stale:
            warnings.append("docs/{} changed after these were approved: {}. Confirm they still hold.".format(upstream, ", ".join(stale)))
    if recorded_mode is None and mode_override is None:
        warnings.append("No 'Mode:' line found; assuming {}".format(mode))

    return {
        "project_root": root, "docs_dir": docs, "mode": mode, "token_files": token_files,
        "stages": rows, "open_findings": open_qa, "next": next_stage, "warnings": warnings,
        "verification": {"done": tasks["verify_done"], "total": tasks["verify_total"]},
    }


def next_action(row: Optional[Dict[str, object]]) -> str:
    if row is None:
        return "All stages approved. The pipeline is complete."
    stage, state, path = row["stage"], str(row["state"]), row["file"]
    if stage == 6:
        if state.startswith("not started"):
            return "Start Stage 6: build from docs/tasks.md (Foundation first, then Checkpoint A)."
        return "Continue Stage 6: {}.".format(row.get("note") or "tick remaining tasks")
    if state in ("missing", "tokens file only, no approval record"):
        return "Run Stage {} ({}): write {}.".format(stage, row["name"], path)
    if stage == 7 and "open P0" in str(row.get("note") or ""):
        return "Stage 7: fix the open P0 findings in docs/qa-report.md, re-verify, then present the report at the gate."
    if state in ("draft", "in review", "no Status line", "unknown"):
        return "Stage {} gate: present {} and wait for explicit approval (Status: Approved).".format(stage, path)
    if stage == 7:
        return "Stage 7: resolve open P0 findings in docs/qa-report.md before sign-off."
    return "Run Stage {} ({}).".format(stage, row["name"])


def print_report(report: Dict[str, object]) -> None:
    rows = report["stages"]
    print("Design process pipeline status")
    print("Project : {}".format(report["project_root"]))
    print("Mode    : {}".format(str(report["mode"]).capitalize()))
    print()
    headers = ("#", "Stage", "Artifact", "State", "Done")
    table = [(str(r["stage"]), str(r["name"]), str(r["file"]), str(r["state"]),
              "yes" if r["complete"] else "no") for r in rows]
    widths = [max(len(h), *(len(t[i]) for t in table)) for i, h in enumerate(headers)]
    fmt = "  ".join("{:<%d}" % w for w in widths)
    print(fmt.format(*headers).rstrip())
    print(fmt.format(*("-" * w for w in widths)))
    for t, r in zip(table, rows):
        print(fmt.format(*t).rstrip())
        if r.get("note"):
            print(" " * (widths[0] + 2) + "  -> " + str(r["note"]))
    print()
    v = report["verification"]
    if v["total"]:
        print("Verification tasks: {}/{} ticked".format(v["done"], v["total"]))
    f = report["open_findings"]
    print("Open QA findings  : P0 {}  P1 {}  P2 {}".format(f["P0"], f["P1"], f["P2"]))
    if report["token_files"]:
        print("Token files       : {}".format(", ".join(report["token_files"])))
    for w in report["warnings"]:
        print("Warning: " + w)
    print()
    print("Next: " + next_action(report["next"]))


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Report design-process-pipeline progress for a project: which stage artifacts exist, "
                    "which are approved (a 'Status: Approved' line), build progress from docs/tasks.md, "
                    "open P0/P1 QA findings, and the next stage to run.",
        epilog="Read-only. Expects artifacts in <project>/docs/. Mode is read from a 'Mode:' line in "
               "tasks.md, design-brief.md, or decision-log.md, else defaults to full (rescue if audit.md exists).",
    )
    parser.add_argument("project", nargs="?", default=".", help="project root or docs folder (default: current directory)")
    parser.add_argument("--mode", choices=sorted(MODES), help="override the mode recorded in the docs")
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON instead of a table")
    args = parser.parse_args(argv)

    if not os.path.isdir(os.path.expanduser(args.project)):
        print("error: not a directory: {}".format(args.project), file=sys.stderr)
        return 2
    report = build_report(args.project, args.mode)
    if args.json:
        report = dict(report, next_action=next_action(report["next"]))
        print(json.dumps(report, indent=2))
    else:
        print_report(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
