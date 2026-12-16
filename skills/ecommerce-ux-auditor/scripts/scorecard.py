#!/usr/bin/env python3
"""
scorecard.py - turn dimension scores and findings into the audit scorecard.
Part of ecommerce-ux-auditor by Diana Coderina (diana.coderina.com · coderina.com). MIT.

Python 3.9+, standard library only.

Input: a JSON file shaped like this (see templates/scores.example.json):

    {
      "store": "Fernway Goods",
      "scores": { "first_impression": 6, "navigation_search": 7, ..., "performance_media": "n/a" },
      "findings": [
        {"id": "F-01", "severity": "P0", "dimension": "cart_checkout", "title": "...", "effort": "S", "status": "open"}
      ]
    }

Usage:
    python3 scorecard.py audit/scores.json             # prints the Markdown scorecard
    python3 scorecard.py audit/scores.json --json      # machine-readable summary

Rules (mirrors references/scoring-rubric.md):
  - Weighted overall score out of 10. Dimensions marked "n/a" are dropped and weights re-normalised.
  - Any OPEN P0 caps the overall score at 5.0 and the verdict at "Not ready".
  - Any dimension scored below 4 forces the verdict to at least "Needs work".
  - Warns when a dimension's score exceeds its ceiling (open P0 -> max 3; two or more open P1s -> max 6).
"""
import argparse
import json
import sys
from typing import Dict, List, Optional

DIMENSIONS = [
    # key, label, weight
    ("first_impression", "First impression & anti-slop", 5),
    ("navigation_search", "Navigation & search", 10),
    ("merchandising", "Merchandising (collections / PLP)", 10),
    ("pdp", "Product detail page", 15),
    ("cart_checkout", "Cart & checkout", 15),
    ("trust_honesty", "Trust, policies & honesty", 10),
    ("accessibility", "Accessibility (WCAG 2.2 AA)", 15),
    ("mobile", "Responsive & mobile ergonomics", 10),
    ("performance_media", "Performance & media", 10),
]
SEVERITIES = ["P0", "P1", "P2", "P3"]


def verdict(overall: Optional[float], open_p0: int, low_dims: List[str]) -> str:
    if overall is None:
        return "Not scored"
    if open_p0:
        return "Not ready - fix blockers first"
    if overall >= 8.5 and not low_dims:
        return "Launch-ready - polish pass only"
    if overall >= 7 and not low_dims:
        return "Solid - fix P1s before launch"
    return "Needs work - focused fix sprint"


def compute(data: Dict) -> Dict:
    scores = data.get("scores", {})
    findings = data.get("findings", [])
    unknown = sorted(set(scores) - {k for k, _, _ in DIMENSIONS})
    if unknown:
        raise ValueError(f"Unknown dimension key(s): {', '.join(unknown)}")

    rows = []
    total_w = 0.0
    acc = 0.0
    low_dims = []
    for key, label, weight in DIMENSIONS:
        raw = scores.get(key)
        if raw is None or (isinstance(raw, str) and raw.strip().lower() in ("n/a", "na", "-")):
            rows.append({"key": key, "label": label, "weight": weight, "score": None})
            continue
        s = float(raw)
        if not 0 <= s <= 10:
            raise ValueError(f"Score for {key} must be 0-10, got {s}")
        rows.append({"key": key, "label": label, "weight": weight, "score": s})
        total_w += weight
        acc += s * weight
        if s < 4:
            low_dims.append(label)

    overall = round(acc / total_w, 1) if total_w else None
    counts = {sev: {"open": 0, "fixed": 0} for sev in SEVERITIES}
    for f in findings:
        sev = str(f.get("severity", "")).upper()
        if sev not in counts:
            raise ValueError(f"Finding {f.get('id', '?')} has unknown severity {sev!r}")
        status = "fixed" if str(f.get("status", "open")).lower() in ("fixed", "verified", "done") else "open"
        counts[sev][status] += 1
        for r in rows:
            if r["key"] == f.get("dimension"):
                r.setdefault("open", {s: 0 for s in SEVERITIES})
                if status == "open":
                    r["open"][sev] += 1

    warnings = []
    for r in rows:
        o = r.get("open")
        if r["score"] is None or not o:
            continue
        if o["P0"] and r["score"] > 3:
            warnings.append(f"{r['label']}: scored {r['score']:g} with an open P0 (rubric ceiling is 3).")
        elif o["P1"] >= 2 and r["score"] > 6:
            warnings.append(f"{r['label']}: scored {r['score']:g} with {o['P1']} open P1s (rubric ceiling is 6).")

    open_p0 = counts["P0"]["open"]
    capped = False
    if overall is not None and open_p0 and overall > 5.0:
        overall, capped = 5.0, True

    return {
        "store": data.get("store", ""),
        "rows": rows,
        "overall": overall,
        "capped_by_p0": capped,
        "counts": counts,
        "low_dimensions": low_dims,
        "verdict": verdict(overall, open_p0, low_dims),
        "top_fixes": top_fixes(findings),
        "warnings": warnings,
    }


def top_fixes(findings: List[Dict], n: int = 3) -> List[Dict]:
    """Highest severity first, then smallest effort (quick wins), open findings only."""
    effort_rank = {"S": 0, "M": 1, "L": 2}
    open_f = [f for f in findings if str(f.get("status", "open")).lower() not in ("fixed", "verified", "done")]
    open_f.sort(key=lambda f: (SEVERITIES.index(str(f.get("severity", "P3")).upper()), effort_rank.get(str(f.get("effort", "M")).upper(), 1)))
    return open_f[:n]


def bar(score: Optional[float]) -> str:
    if score is None:
        return "n/a"
    filled = int(round(score))
    return "#" * filled + "." * (10 - filled)


def to_markdown(res: Dict) -> str:
    out = []
    title = f"Scorecard - {res['store']}" if res["store"] else "Scorecard"
    out.append(f"### {title}\n")
    out.append("| Dimension | Weight | Score | | Open P0 / P1 / P2 |")
    out.append("| :--- | ---: | ---: | :--- | :---: |")
    for r in res["rows"]:
        score = "n/a" if r["score"] is None else f"{r['score']:g}/10"
        o = r.get("open", {})
        opens = f"{o.get('P0', 0)} / {o.get('P1', 0)} / {o.get('P2', 0)}"
        out.append(f"| {r['label']} | {r['weight']}% | {score} | `{bar(r['score'])}` | {opens} |")
    overall = "n/a" if res["overall"] is None else f"{res['overall']:g}/10"
    cap = " (capped: open P0)" if res["capped_by_p0"] else ""
    out.append(f"| **Overall (weighted)** | | **{overall}**{cap} | `{bar(res['overall'])}` | |")
    out.append("")
    c = res["counts"]
    out.append(
        "**Findings:** "
        + " · ".join(f"{s} {c[s]['open']} open / {c[s]['fixed']} fixed" for s in SEVERITIES)
    )
    out.append(f"\n**Verdict:** {res['verdict']}")
    if res["low_dimensions"]:
        out.append(f"\n**Below 4/10:** {', '.join(res['low_dimensions'])}")
    if res["warnings"]:
        out.append("\n**Rubric warnings:**\n")
        out.extend(f"- {w}" for w in res["warnings"])
    if res["top_fixes"]:
        out.append("\n**Top fixes (severity, then effort):**\n")
        for i, f in enumerate(res["top_fixes"], 1):
            out.append(f"{i}. `{f.get('severity')}` `{f.get('effort', '?')}` {f.get('id', '')} {f.get('title', '')}".rstrip())
    return "\n".join(out)


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser(description="Weighted storefront audit scorecard")
    ap.add_argument("path", help="scores JSON file")
    ap.add_argument("--json", action="store_true", help="print JSON summary")
    args = ap.parse_args(argv)
    try:
        with open(args.path, encoding="utf-8") as fh:
            data = json.load(fh)
        res = compute(data)
    except (OSError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    print(json.dumps(res, indent=2) if args.json else to_markdown(res))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
