#!/usr/bin/env python3
"""Turn a CSV of teardown scores into a markdown matrix.

Part of the competitor-design-research skill by Diana Coderina
(diana.coderina.com / coderina.com). Python 3.9+ standard library only.

Input CSV columns (header row required, extra columns ignored):

    brand,lens,score,note

    - brand  Competitor name (fictional or real, as captured).
    - lens   Teardown lens, e.g. "Positioning & hook". Row order of first
             appearance is preserved in the output.
    - score  Integer 1-5 (see references/teardown-lenses.md for anchors).
             Leave blank to mark "not observed"; blank cells are skipped.
    - note   Optional one-line evidence note (capture filename is ideal).

Output (markdown, to stdout or --output):

    1. Score matrix: lenses x brands, with per-lens average and leader(s).
    2. Brand averages row.
    3. Shared blind spots: lenses where the best score is <= threshold.
    4. Table stakes: lenses where every scored brand is >= --stakes-min.
    5. Optional evidence appendix (--notes).

Examples:

    python3 teardown_matrix.py research/scores.csv
    python3 teardown_matrix.py research/scores.csv --notes -o research/matrix.md
    python3 teardown_matrix.py scores.csv --exclude "Our Brand" --blind-spot-max 2
"""

import argparse
import csv
import sys
from collections import OrderedDict

REQUIRED = ("brand", "lens", "score")


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        prog="teardown_matrix.py",
        description=(
            "Read a brand,lens,score,note CSV and print a markdown teardown "
            "matrix with per-lens averages, leaders, shared blind spots, "
            "and table stakes."
        ),
        epilog="Scores must be integers 1-5. Blank scores mean 'not observed'.",
    )
    p.add_argument("csv_path", help="Path to the scores CSV (use '-' for stdin).")
    p.add_argument(
        "-o", "--output", help="Write markdown to this file instead of stdout."
    )
    p.add_argument(
        "--blind-spot-max",
        type=int,
        default=3,
        metavar="N",
        help="A lens is a shared blind spot when its best score is <= N (default 3).",
    )
    p.add_argument(
        "--stakes-min",
        type=int,
        default=4,
        metavar="N",
        help="A lens is table stakes when every scored brand is >= N (default 4).",
    )
    p.add_argument(
        "--exclude",
        action="append",
        default=[],
        metavar="BRAND",
        help=(
            "Brand to show in the matrix but leave out of averages, leaders, "
            "blind spots and stakes (e.g. your own current site). Repeatable."
        ),
    )
    p.add_argument(
        "--notes",
        action="store_true",
        help="Append an evidence table with every non-empty note.",
    )
    return p.parse_args(argv)


def read_rows(path):
    if path == "-":
        handle = sys.stdin
        close = False
    else:
        handle = open(path, newline="", encoding="utf-8-sig")
        close = True
    try:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError("CSV is empty.")
        fields = [f.strip().lower() for f in reader.fieldnames]
        missing = [c for c in REQUIRED if c not in fields]
        if missing:
            raise ValueError(
                "CSV is missing required column(s): %s. Found: %s"
                % (", ".join(missing), ", ".join(fields))
            )
        reader.fieldnames = fields
        return list(reader)
    finally:
        if close:
            handle.close()


def build(rows):
    """Return (lenses, brands, scores, notes, warnings)."""
    lenses = OrderedDict()
    brands = OrderedDict()
    scores = {}
    notes = []
    warnings = []
    for i, row in enumerate(rows, start=2):  # line 1 is the header
        brand = (row.get("brand") or "").strip()
        lens = (row.get("lens") or "").strip()
        raw = (row.get("score") or "").strip()
        note = (row.get("note") or "").strip()
        if not brand and not lens and not raw:
            continue
        if not brand or not lens:
            warnings.append("line %d: missing brand or lens, skipped" % i)
            continue
        lenses.setdefault(lens, None)
        brands.setdefault(brand, None)
        if note:
            notes.append((lens, brand, raw or "-", note))
        if raw == "":
            continue
        try:
            value = int(raw)
        except ValueError:
            warnings.append("line %d: score %r is not an integer, skipped" % (i, raw))
            continue
        if not 1 <= value <= 5:
            warnings.append("line %d: score %d outside 1-5, skipped" % (i, value))
            continue
        key = (lens, brand)
        if key in scores:
            warnings.append(
                "line %d: duplicate score for %s / %s, last value wins" % (i, brand, lens)
            )
        scores[key] = value
    return list(lenses), list(brands), scores, notes, warnings


def fmt_avg(values):
    if not values:
        return "-"
    # Round half up (3.25 -> 3.3) instead of float/banker artefacts.
    return "%.1f" % (sum(values) / float(len(values)) + 1e-9)


def esc(text):
    return text.replace("|", "\\|")


def render(lenses, brands, scores, notes, args):
    excluded = set(args.exclude)
    compared = [b for b in brands if b not in excluded]
    out = []

    out.append("## Teardown matrix")
    out.append("")
    if excluded & set(brands):
        out.append(
            "_Shown but not compared: %s._"
            % ", ".join(sorted(excluded & set(brands)))
        )
        out.append("")
    header = ["Lens"] + [esc(b) for b in brands] + ["Avg", "Leader"]
    out.append("| " + " | ".join(header) + " |")
    out.append("| :--- | " + " | ".join([":---:"] * len(brands)) + " | :---: | :--- |")

    blind, stakes = [], []
    for lens in lenses:
        cells = []
        vals = []
        for b in brands:
            v = scores.get((lens, b))
            cells.append(str(v) if v is not None else "-")
            if v is not None and b not in excluded:
                vals.append((b, v))
        nums = [v for _, v in vals]
        if nums:
            top = max(nums)
            leaders = [b for b, v in vals if v == top]
            leader = "%s (%d)" % (", ".join(esc(x) for x in leaders), top)
            if top <= args.blind_spot_max:
                blind.append((lens, top, fmt_avg(nums)))
            if len(nums) == len(compared) and min(nums) >= args.stakes_min:
                stakes.append((lens, min(nums)))
        else:
            leader = "-"
        out.append(
            "| " + " | ".join([esc(lens)] + cells + [fmt_avg(nums), leader]) + " |"
        )

    brand_avgs = []
    for b in brands:
        vals = [scores[(l, b)] for l in lenses if (l, b) in scores]
        brand_avgs.append(fmt_avg(vals))
    out.append("| **Brand avg** | " + " | ".join(brand_avgs) + " | | |")
    out.append("")
    out.append("_Scale 1-5. '-' = not observed. Averages ignore blanks._")
    out.append("")

    out.append("## Shared blind spots (best score <= %d)" % args.blind_spot_max)
    out.append("")
    if blind:
        out.append("| Lens | Best score | Avg |")
        out.append("| :--- | :---: | :---: |")
        for lens, top, avg in blind:
            out.append("| %s | %d | %s |" % (esc(lens), top, avg))
        out.append("")
        out.append(
            "_Nobody in the set does this well. Candidate territory for a design bet._"
        )
    else:
        out.append("None: at least one competitor scores above %d on every lens." % args.blind_spot_max)
    out.append("")

    out.append("## Table stakes (every compared brand >= %d)" % args.stakes_min)
    out.append("")
    if stakes:
        for lens, low in stakes:
            out.append("- **%s** (lowest: %d)" % (lens, low))
        out.append("")
        out.append("_Everyone does this well. Match it; do not try to win on it._")
    else:
        out.append("None: no lens is executed well by every compared brand.")
    out.append("")

    if args.notes and notes:
        out.append("## Evidence notes")
        out.append("")
        out.append("| Lens | Brand | Score | Note |")
        out.append("| :--- | :--- | :---: | :--- |")
        for lens, brand, raw, note in notes:
            out.append("| %s | %s | %s | %s |" % (esc(lens), esc(brand), raw, esc(note)))
        out.append("")

    return "\n".join(out)


def main(argv=None):
    args = parse_args(argv)
    try:
        rows = read_rows(args.csv_path)
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    lenses, brands, scores, notes, warnings = build(rows)
    for w in warnings:
        print("warning: %s" % w, file=sys.stderr)
    if not lenses or not brands:
        print("error: no usable rows found.", file=sys.stderr)
        return 2
    md = render(lenses, brands, scores, notes, args)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(md + "\n")
        print("wrote %s" % args.output, file=sys.stderr)
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
