#!/usr/bin/env python3
"""
oklch_ramp.py -- build a perceptually even 50-950 colour ramp from one hex.

Part of the brand-identity-system skill by Diana Coderina
(diana.coderina.com / coderina.com). Python 3.9+ standard library only.

How it works
  1. Converts the seed hex to OKLCH and keeps its hue.
  2. Walks a fixed lightness ladder (50 = lightest ... 950 = darkest).
  3. Scales chroma so the ends of the ramp are calmer than the middle,
     then reduces chroma further if a step falls outside the sRGB gamut.
  4. Prints each step as hex (for Figma, Shopify, email) and oklch(),
     with its WCAG contrast against white and against the darkest step,
     so you can see at a glance which steps can carry text.

The output is a starting point. Nudge individual steps by eye, then lock
the final hex values in tokens.css and run contrast_check.py.

Example
  python3 oklch_ramp.py "#b5654b" --name clay
  python3 oklch_ramp.py "#5e524b" --name sand --chroma-scale 0.6 --css
"""

import argparse
import math
import re
import sys

LADDER = [(50, 0.975), (100, 0.945), (200, 0.89), (300, 0.82), (400, 0.73),
          (500, 0.64), (600, 0.56), (700, 0.48), (800, 0.40), (900, 0.32),
          (950, 0.24)]


def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError("expected a hex colour like #b5654b")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def enc(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def rgb_to_oklch(rgb):
    r, g, b = (lin(c) for c in rgb)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    bb = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    C = math.hypot(a, bb)
    H = math.degrees(math.atan2(bb, a)) % 360
    return L, C, H


def oklch_to_linear(L, C, H):
    hr = math.radians(H)
    a, b = C * math.cos(hr), C * math.sin(hr)
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)


def in_gamut(rgb_lin, eps=1e-4):
    return all(-eps <= c <= 1 + eps for c in rgb_lin)


def fit(L, C, H):
    """Reduce chroma until the colour is inside sRGB."""
    lo, hi = 0.0, C
    if in_gamut(oklch_to_linear(L, C, H)):
        return C
    for _ in range(30):
        mid = (lo + hi) / 2
        if in_gamut(oklch_to_linear(L, mid, H)):
            lo = mid
        else:
            hi = mid
    return lo


def to_hex(rgb_lin):
    return "#" + "".join("%02x" % int(round(enc(min(max(c, 0), 1)) * 255))
                         for c in rgb_lin)


def lum_from_hex(h):
    r, g, b = (lin(c) for c in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(h1, h2):
    a, b = lum_from_hex(h1), lum_from_hex(h2)
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="oklch_ramp.py",
        description="Generate a 50-950 colour ramp in OKLCH from one seed hex.")
    p.add_argument("seed", help="seed colour, e.g. '#b5654b' (quote it in the shell)")
    p.add_argument("--name", default="brand", help="ramp name used in token names (default brand)")
    p.add_argument("--chroma-scale", type=float, default=1.0,
                   help="multiply seed chroma (0.3-0.6 for neutrals, default 1.0)")
    p.add_argument("--hue-shift", type=float, default=0.0,
                   help="degrees to rotate hue toward the dark end (e.g. -8 warms "
                        "shadows of a terracotta). Default 0.")
    p.add_argument("--css", action="store_true", help="print only CSS custom properties")
    args = p.parse_args(argv)

    try:
        L0, C0, H0 = rgb_to_oklch(hex_to_rgb(args.seed))
    except ValueError as e:
        print("error: %s" % e, file=sys.stderr)
        return 2

    steps = []
    for i, (step, L) in enumerate(LADDER):
        t = i / (len(LADDER) - 1)
        # chroma peaks mid-ramp and tapers at both ends
        taper = math.sin(math.pi * (0.12 + 0.76 * t))
        C = C0 * args.chroma_scale * taper
        H = (H0 + args.hue_shift * t) % 360
        C = fit(L, C, H)
        hx = to_hex(oklch_to_linear(L, C, H))
        steps.append((step, L, C, H, hx))

    darkest = steps[-1][4]
    if args.css:
        for step, L, C, H, hx in steps:
            print("  --%s-%d: %s; /* oklch(%.3f %.3f %.1f) */" % (args.name, step, hx, L, C, H))
        return 0

    print("Seed %s -> oklch(%.3f %.3f %.1f)" % (args.seed, L0, C0, H0))
    print("")
    print("  %-12s %-9s %-24s %10s %10s  %s" % ("token", "hex", "oklch", "vs #fff", "vs %s" % darkest, "text use"))
    print("  " + "-" * 86)
    for step, L, C, H, hx in steps:
        cw, cd = contrast(hx, "#ffffff"), contrast(hx, darkest)
        use = []
        if cw >= 4.5:
            use.append("text on white")
        if cd >= 4.5 and step != 950:
            use.append("text on %d" % 950)
        if not use:
            use.append("surface / decorative")
        print("  --%-10s %-9s oklch(%.3f %.3f %5.1f)   %7.2f:1 %9.2f:1  %s" % (
            "%s-%d" % (args.name, step), hx, L, C, H, cw, cd, ", ".join(use)))
    print("")
    print("Next: pick semantic roles from these steps, then run contrast_check.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
