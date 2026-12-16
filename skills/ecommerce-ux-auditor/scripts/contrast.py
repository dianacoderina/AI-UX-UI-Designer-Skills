#!/usr/bin/env python3
"""
contrast.py - WCAG 2.2 contrast checker for storefront audits.
Part of ecommerce-ux-auditor by Diana Coderina (diana.coderina.com · coderina.com). MIT.

Python 3.9+, standard library only.

Usage:
    python3 contrast.py "#767676" "#ffffff"
    python3 contrast.py "rgb(255 255 255 / 0.7)" "#1a1a1a"      # alpha is composited onto the background
    python3 contrast.py "#9ca3af" white --json
    python3 contrast.py --pairs pairs.txt                         # one "foreground background" pair per line; // comments

Exit code: 0 if every pair passes AA for normal text, 1 otherwise (handy in CI).
"""
import argparse
import json
import re
import sys
from typing import Dict, List, Tuple

NAMED = {
    "white": "#ffffff",
    "black": "#000000",
    "transparent": "#00000000",
    "red": "#ff0000",
    "green": "#008000",
    "blue": "#0000ff",
    "gray": "#808080",
    "grey": "#808080",
}

RGBA = Tuple[float, float, float, float]


def parse_color(value: str) -> RGBA:
    """Parse #rgb, #rgba, #rrggbb, #rrggbbaa, rgb()/rgba() (comma or space syntax) and a few names."""
    s = value.strip().lower()
    s = NAMED.get(s, s)
    if s.startswith("#"):
        h = s[1:]
        if len(h) in (3, 4):
            h = "".join(ch * 2 for ch in h)
        if len(h) not in (6, 8) or not re.fullmatch(r"[0-9a-f]+", h):
            raise ValueError(f"Bad hex colour: {value}")
        r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return float(r), float(g), float(b), a
    m = re.fullmatch(r"rgba?\(\s*([\d.]+%?)[\s,]+([\d.]+%?)[\s,]+([\d.]+%?)(?:\s*[,/]\s*([\d.]+%?))?\s*\)", s)
    if m:
        def chan(t: str) -> float:
            return float(t[:-1]) * 2.55 if t.endswith("%") else float(t)

        alpha = m.group(4)
        a = 1.0 if alpha is None else (float(alpha[:-1]) / 100 if alpha.endswith("%") else float(alpha))
        return chan(m.group(1)), chan(m.group(2)), chan(m.group(3)), a
    raise ValueError(f"Unsupported colour (use hex or rgb()): {value}")


def composite(fg: RGBA, bg: RGBA) -> RGBA:
    """Source-over composite of a translucent foreground onto an opaque background."""
    a = fg[3]
    return (
        fg[0] * a + bg[0] * (1 - a),
        fg[1] * a + bg[1] * (1 - a),
        fg[2] * a + bg[2] * (1 - a),
        1.0,
    )


def luminance(c: RGBA) -> float:
    def lin(v: float) -> float:
        v = v / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(c[0]) + 0.7152 * lin(c[1]) + 0.0722 * lin(c[2])


def ratio(fg: RGBA, bg: RGBA) -> float:
    if bg[3] < 1:
        bg = composite(bg, (255.0, 255.0, 255.0, 1.0))  # assume a white canvas under a translucent background
    if fg[3] < 1:
        fg = composite(fg, bg)
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def to_hex(c: RGBA) -> str:
    return "#" + "".join(f"{round(v):02x}" for v in c[:3])


def check(fg_s: str, bg_s: str) -> Dict:
    fg, bg = parse_color(fg_s), parse_color(bg_s)
    r = ratio(fg, bg)
    shown = round(r, 2)
    return {
        "foreground": fg_s,
        "background": bg_s,
        "effective_foreground": to_hex(composite(fg, bg) if fg[3] < 1 else fg),
        "ratio": shown,
        "aa_normal_text_4_5": r >= 4.5,
        "aa_large_text_3_0": r >= 3.0,
        "aa_non_text_ui_3_0": r >= 3.0,
        "aaa_normal_text_7_0": r >= 7.0,
    }


def fmt(res: Dict) -> str:
    def mark(ok: bool) -> str:
        return "pass" if ok else "FAIL"

    return (
        f"{res['foreground']} on {res['background']}  ->  {res['ratio']}:1\n"
        f"  AA normal text (4.5:1)       {mark(res['aa_normal_text_4_5'])}\n"
        f"  AA large text (3:1)          {mark(res['aa_large_text_3_0'])}   (>= 24px, or >= 18.66px bold)\n"
        f"  AA non-text UI (3:1, 1.4.11) {mark(res['aa_non_text_ui_3_0'])}   (borders, focus rings, icons, swatch outlines)\n"
        f"  AAA normal text (7:1)        {mark(res['aaa_normal_text_7_0'])}"
    )


def read_pairs(path: str) -> List[Tuple[str, str]]:
    pairs = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("//"):
                continue
            # Split on whitespace that is not inside parentheses.
            parts = re.findall(r"rgba?\([^)]*\)|\S+", line)
            if len(parts) >= 2:
                pairs.append((parts[0], parts[1]))
    return pairs


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser(description="WCAG 2.2 contrast checker")
    ap.add_argument("foreground", nargs="?")
    ap.add_argument("background", nargs="?")
    ap.add_argument("--pairs", help="file with one 'foreground background' pair per line")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = ap.parse_args(argv)

    if args.pairs:
        pairs = read_pairs(args.pairs)
    elif args.foreground and args.background:
        pairs = [(args.foreground, args.background)]
    else:
        ap.print_help()
        return 2

    try:
        results = [check(f, b) for f, b in pairs]
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(results if len(results) > 1 else results[0], indent=2))
    else:
        print("\n\n".join(fmt(r) for r in results))
    return 0 if all(r["aa_normal_text_4_5"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
