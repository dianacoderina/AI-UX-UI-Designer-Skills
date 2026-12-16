#!/usr/bin/env python3
"""
contrast_check.py -- WCAG 2.2 contrast matrix for a CSS design-token file.

Part of the brand-identity-system skill by Diana Coderina
(diana.coderina.com / coderina.com). Python 3.9+ standard library only.

What it does
  1. Parses CSS custom properties from a tokens file (brace-aware, so blocks
     nested inside @media rules are understood).
  2. Resolves var() references, including fallbacks: var(--a, #fff).
  3. Converts colours to sRGB. Supported: #rgb, #rgba, #rrggbb, #rrggbbaa,
     rgb()/rgba() (comma or space syntax), oklch(). Semi-transparent
     foregrounds are composited over their background before measuring.
  4. Checks foreground/background pairs against WCAG 2.2:
       text  -> SC 1.4.3  AA 4.5:1  (AAA 7:1, SC 1.4.6)
       large -> SC 1.4.3  AA 3:1    (large = 24px regular / 18.66px bold)
       ui    -> SC 1.4.11 3:1       (borders, focus rings, icons, controls)
  5. Prints a matrix per theme and exits 1 if any required check fails.

Themes
  light = declarations in :root / html / [data-theme="light"]
  dark  = light, overridden by [data-theme="dark"] (or, if that block is
          absent, by the @media (prefers-color-scheme: dark) block)
  If both dark blocks exist, the script warns about tokens whose values differ.

Exit codes
  0 all required checks pass   1 at least one fails   2 usage / parse error
"""

import argparse
import json
import math
import re
import sys

# --------------------------------------------------------------------------
# Default pairs. A pair is skipped (not failed) when a token does not exist,
# so the defaults work on partial token files. Explicit --pair arguments
# that cannot be resolved are errors.
# --------------------------------------------------------------------------
DEFAULT_PAIRS = [
    # Body and UI text on every surface
    ("--ink-primary", "--surface-canvas", "text"),
    ("--ink-primary", "--surface-elevated", "text"),
    ("--ink-primary", "--surface-subtle", "text"),
    ("--ink-secondary", "--surface-canvas", "text"),
    ("--ink-secondary", "--surface-elevated", "text"),
    ("--ink-secondary", "--surface-subtle", "text"),
    ("--ink-muted", "--surface-canvas", "text"),
    ("--ink-muted", "--surface-elevated", "text"),
    ("--ink-muted", "--surface-subtle", "text"),
    ("--ink-inverse", "--surface-inverse", "text"),
    # Accent: CTA label on the CTA fill, accent used as text, links
    ("--ink-on-accent", "--accent-primary", "text"),
    ("--ink-on-accent", "--accent-primary-hover", "text"),
    ("--accent-ink", "--surface-canvas", "text"),
    ("--accent-ink", "--accent-soft", "text"),
    ("--link", "--surface-canvas", "text"),
    ("--link", "--surface-elevated", "text"),
    # Commerce
    ("--price-ink", "--surface-elevated", "text"),
    ("--price-compare-ink", "--surface-elevated", "text"),
    ("--price-sale-ink", "--surface-elevated", "text"),
    ("--badge-sale-ink", "--badge-sale-bg", "text"),
    ("--badge-new-ink", "--badge-new-bg", "text"),
    ("--stock-low-ink", "--surface-elevated", "text"),
    ("--stock-out-ink", "--surface-elevated", "text"),
    ("--ink-primary", "--trust-surface", "text"),
    # Status messages on their tinted surfaces and on plain surfaces
    ("--status-success-ink", "--status-success-surface", "text"),
    ("--status-warning-ink", "--status-warning-surface", "text"),
    ("--status-error-ink", "--status-error-surface", "text"),
    ("--status-info-ink", "--status-info-surface", "text"),
    ("--status-error-ink", "--surface-elevated", "text"),
    # Non-text contrast (SC 1.4.11): input borders, focus rings, CTA shape
    ("--border-strong", "--surface-canvas", "ui"),
    ("--border-strong", "--surface-elevated", "ui"),
    ("--border-strong", "--surface-subtle", "ui"),
    ("--focus-ring", "--surface-canvas", "ui"),
    ("--focus-ring", "--surface-elevated", "ui"),
    ("--accent-primary", "--surface-canvas", "ui"),
    ("--accent-primary", "--surface-elevated", "ui"),
]

THRESHOLDS = {"text": 4.5, "large": 3.0, "ui": 3.0}
SC_LABEL = {"text": "1.4.3", "large": "1.4.3", "ui": "1.4.11"}


# --------------------------------------------------------------------------
# CSS parsing
# --------------------------------------------------------------------------
def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def parse_blocks(css):
    """Return a list of (context, {prop: value}) where context is the chain
    of enclosing selectors / at-rules joined with ' >> '."""
    css = strip_comments(css)
    blocks = []
    stack = []  # list of [context_string, dict]
    buf = ""
    i = 0
    n = len(css)
    while i < n:
        ch = css[i]
        if ch == "{":
            header = " ".join(buf.split())
            # Any text before '{' that is not a declaration is the header.
            # Declarations ending with ';' were already flushed.
            parent = stack[-1][0] if stack else ""
            ctx = (parent + " >> " + header) if parent else header
            stack.append([ctx, {}])
            buf = ""
        elif ch == "}":
            flush_decl(buf, stack)
            buf = ""
            if stack:
                ctx, decls = stack.pop()
                if decls:
                    blocks.append((ctx, decls))
        elif ch == ";":
            flush_decl(buf, stack)
            buf = ""
        else:
            buf += ch
        i += 1
    return blocks


def flush_decl(text, stack):
    text = text.strip()
    if not text or not stack:
        return
    m = re.match(r"^(--[A-Za-z0-9_-]+)\s*:\s*(.+)$", text, flags=re.S)
    if m:
        stack[-1][1][m.group(1)] = " ".join(m.group(2).split())


def classify(ctx):
    c = ctx.replace("'", '"').replace(" ", "").lower()
    if 'data-theme="dark"' in c:
        return "dark-attr"
    if "prefers-color-scheme:dark" in c:
        return "dark-media"
    if 'data-theme="light"' in c:
        return "light"
    last = c.split(">>")[-1]
    selectors = [s for s in last.split(",") if s]
    if selectors and all(s in (":root", "html") for s in selectors):
        return "light"
    return "other"


def build_themes(blocks):
    light, dark_attr, dark_media = {}, {}, {}
    for ctx, decls in blocks:
        kind = classify(ctx)
        if kind == "light":
            light.update(decls)
        elif kind == "dark-attr":
            dark_attr.update(decls)
        elif kind == "dark-media":
            dark_media.update(decls)
    warnings = []
    if dark_attr and dark_media:
        for k in sorted(set(dark_attr) | set(dark_media)):
            a, b = dark_attr.get(k), dark_media.get(k)
            if a != b:
                warnings.append(
                    "dark blocks disagree on %s: [data-theme=dark]=%s, "
                    "prefers-color-scheme=%s" % (k, a, b))
    themes = {"light": dict(light)}
    dark_over = dark_attr or dark_media
    if dark_over:
        merged = dict(light)
        merged.update(dark_over)
        themes["dark"] = merged
    return themes, warnings


# --------------------------------------------------------------------------
# Colour handling
# --------------------------------------------------------------------------
VAR_RE = re.compile(r"^var\(\s*(--[A-Za-z0-9_-]+)\s*(?:,\s*(.+))?\)$")


def resolve(value, tokens, seen=None):
    seen = seen or set()
    value = value.strip()
    m = VAR_RE.match(value)
    if not m:
        return value
    name, fallback = m.group(1), m.group(2)
    if name in seen:
        raise ValueError("circular var() reference via %s" % name)
    if name in tokens:
        return resolve(tokens[name], tokens, seen | {name})
    if fallback:
        return resolve(fallback, tokens, seen)
    raise ValueError("undefined token %s" % name)


def parse_color(value):
    """Return (r, g, b, a) with r,g,b in 0..1 sRGB, or None if not a colour."""
    v = value.strip().lower()
    if v.startswith("#"):
        h = v[1:]
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        if len(h) not in (6, 8) or not re.fullmatch(r"[0-9a-f]+", h):
            return None
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return (r, g, b, a)
    m = re.fullmatch(r"rgba?\((.+)\)", v)
    if m:
        parts = re.split(r"[\s,/]+", m.group(1).strip())
        if len(parts) not in (3, 4):
            return None
        rgb = []
        for p in parts[:3]:
            rgb.append(float(p[:-1]) / 100 if p.endswith("%") else float(p) / 255)
        a = 1.0
        if len(parts) == 4:
            p = parts[3]
            a = float(p[:-1]) / 100 if p.endswith("%") else float(p)
        return (rgb[0], rgb[1], rgb[2], a)
    m = re.fullmatch(r"oklch\((.+)\)", v)
    if m:
        parts = re.split(r"[\s/]+", m.group(1).strip())
        if len(parts) not in (3, 4):
            return None
        L = float(parts[0][:-1]) / 100 if parts[0].endswith("%") else float(parts[0])
        C = float(parts[1])
        H = 0.0 if parts[2] == "none" else float(parts[2].replace("deg", ""))
        a = 1.0
        if len(parts) == 4:
            p = parts[3]
            a = float(p[:-1]) / 100 if p.endswith("%") else float(p)
        r, g, b = oklch_to_srgb(L, C, H)
        return (r, g, b, a)
    return None


def oklch_to_srgb(L, C, H):
    hr = math.radians(H)
    a, b = C * math.cos(hr), C * math.sin(hr)
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    lr = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    lg = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    lb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s

    def enc(x):
        x = min(max(x, 0.0), 1.0)  # clip out-of-gamut values
        return 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055

    return enc(lr), enc(lg), enc(lb)


def composite(fg, bg):
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1.0,)


def luminance(rgb):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def to_hex(c):
    return "#" + "".join("%02x" % int(round(x * 255)) for x in c[:3])


def get_color(ref, tokens):
    """ref is a token name (--x) or a literal colour. Returns (rgba, label)."""
    raw = tokens[ref] if ref.startswith("--") else ref
    if ref.startswith("--") and ref not in tokens:
        raise KeyError(ref)
    val = resolve(raw, tokens)
    col = parse_color(val)
    if col is None:
        raise ValueError("%s is not a parseable colour (%s)" % (ref, val))
    return col


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------
def mark(ok):
    return "pass" if ok else "FAIL"


def check_theme(name, tokens, pairs, explicit, show_skipped):
    rows, skipped, errors = [], [], []
    for fg_ref, bg_ref, kind in pairs:
        try:
            bg = get_color(bg_ref, tokens)
            if bg[3] < 1:
                errors.append("%s: background has alpha; give an opaque surface" % bg_ref)
                continue
            fg = get_color(fg_ref, tokens)
            if fg[3] < 1:
                fg = composite(fg, bg)
        except KeyError as e:
            if (fg_ref, bg_ref, kind) in explicit:
                errors.append("missing token %s" % e.args[0])
            else:
                skipped.append((fg_ref, bg_ref))
            continue
        except ValueError as e:
            errors.append(str(e))
            continue
        r = ratio(fg, bg)
        rows.append({
            "theme": name, "fg": fg_ref, "bg": bg_ref, "kind": kind,
            "fg_hex": to_hex(fg), "bg_hex": to_hex(bg),
            "ratio": round(r, 2),
            "aa_text": r >= 4.5, "aa_large": r >= 3.0, "ui": r >= 3.0,
            "aaa_text": r >= 7.0, "aaa_large": r >= 4.5,
            "pass": r >= THRESHOLDS[kind],
        })
    return rows, skipped, errors


def print_table(name, rows, skipped, errors, show_skipped, source, count):
    print("")
    print("Theme: %s   (%s, %d colour tokens)" % (name, source, count))
    if not rows:
        print("  No pairs could be checked.")
    else:
        w_fg = max(10, max(len(r["fg"]) for r in rows))
        w_bg = max(10, max(len(r["bg"]) for r in rows))
        head = ("  %-*s  %-*s  %8s %-7s %-8s %-6s %-8s %-12s %s" % (
            w_fg, "Foreground", w_bg, "Background", "Ratio",
            "TextAA", "LargeAA", "UI3:1", "TextAAA", "Need", "Result"))
        print(head)
        print("  " + "-" * (len(head) - 2))
        for r in rows:
            need = "%s %s" % (r["kind"], SC_LABEL[r["kind"]])
            print("  %-*s  %-*s  %6.2f:1 %-7s %-8s %-6s %-8s %-12s %s" % (
                w_fg, r["fg"], w_bg, r["bg"], r["ratio"],
                mark(r["aa_text"]), mark(r["aa_large"]), mark(r["ui"]),
                mark(r["aaa_text"]), need,
                "PASS" if r["pass"] else "FAIL  <-- fix"))
    if skipped and show_skipped:
        print("  Skipped (token not defined): " +
              ", ".join("%s/%s" % s for s in skipped))
    elif skipped:
        print("  %d default pair(s) skipped: tokens not defined "
              "(use --show-skipped to list)." % len(skipped))
    for e in errors:
        print("  ERROR: " + e)


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="contrast_check.py",
        description="Check WCAG 2.2 contrast for colour pairs in a CSS "
                    "design-token file (light and dark themes).",
        epilog="Examples:\n"
               "  python3 contrast_check.py styles/tokens.css\n"
               "  python3 contrast_check.py tokens.css --theme dark\n"
               "  python3 contrast_check.py tokens.css --pair ink-muted surface-subtle\n"
               "  python3 contrast_check.py tokens.css --ui-pair border-strong '#ffffff'\n"
               "  python3 contrast_check.py tokens.css --only-pairs --pair '#767676' '#ffffff'\n"
               "\nToken names in --pair options are written WITHOUT the leading '--'\n"
               "(ink-muted, not --ink-muted); literal colours (#hex, rgb(), oklch())\n"
               "are accepted as-is. Quote hex values in the shell.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("css", help="path to the tokens CSS file")
    p.add_argument("--pair", nargs=2, action="append", default=[],
                   metavar=("FG", "BG"),
                   help="add a normal-text pair (needs 4.5:1). Token names or literal colours.")
    p.add_argument("--large-pair", nargs=2, action="append", default=[],
                   metavar=("FG", "BG"), help="add a large-text pair (needs 3:1)")
    p.add_argument("--ui-pair", nargs=2, action="append", default=[],
                   metavar=("FG", "BG"),
                   help="add a non-text/UI pair (needs 3:1, SC 1.4.11)")
    p.add_argument("--only-pairs", action="store_true",
                   help="check only the pairs given on the command line")
    p.add_argument("--theme", choices=["light", "dark", "all"], default="all",
                   help="which theme to check (default: all themes found)")
    p.add_argument("--show-skipped", action="store_true",
                   help="list default pairs skipped because tokens are missing")
    p.add_argument("--json", action="store_true",
                   help="print machine-readable JSON instead of a table")
    args = p.parse_args(argv)

    try:
        with open(args.css, encoding="utf-8") as fh:
            css = fh.read()
    except OSError as e:
        print("error: cannot read %s: %s" % (args.css, e), file=sys.stderr)
        return 2

    themes, warnings = build_themes(parse_blocks(css))
    if not themes["light"]:
        print("error: no custom properties found in :root", file=sys.stderr)
        return 2

    def norm(ref):
        ref = ref.strip()
        if ref.startswith(("#", "--")) or "(" in ref:
            return ref
        return "--" + ref

    explicit = ([(norm(a), norm(b), "text") for a, b in args.pair] +
                [(norm(a), norm(b), "large") for a, b in args.large_pair] +
                [(norm(a), norm(b), "ui") for a, b in args.ui_pair])
    if args.only_pairs and not explicit:
        print("error: --only-pairs needs at least one --pair/--large-pair/--ui-pair",
              file=sys.stderr)
        return 2
    pairs = explicit if args.only_pairs else DEFAULT_PAIRS + explicit
    explicit_set = set(explicit)

    names = ["light", "dark"] if args.theme == "all" else [args.theme]
    names = [n for n in names if n in themes]
    if not names:
        print("error: theme '%s' not found in file" % args.theme, file=sys.stderr)
        return 2

    all_rows, any_error = [], False
    for name in names:
        tokens = themes[name]
        count = 0
        for k in tokens:
            try:
                if parse_color(resolve(tokens[k], tokens)) is not None:
                    count += 1
            except ValueError:
                pass
        rows, skipped, errors = check_theme(
            name, tokens, pairs, explicit_set, args.show_skipped)
        all_rows.extend(rows)
        any_error = any_error or bool(errors)
        if not args.json:
            print_table(name, rows, skipped, errors, args.show_skipped,
                        args.css, count)

    failures = [r for r in all_rows if not r["pass"]]
    if args.json:
        print(json.dumps({"rows": all_rows, "warnings": warnings,
                          "failures": len(failures)}, indent=2))
    else:
        for w in warnings:
            print("WARNING: " + w)
        print("")
        print("Summary: %d checks, %d failing%s." % (
            len(all_rows), len(failures),
            "" if not any_error else ", with errors"))
        if failures:
            print("Fix: darken the ink (or lighten the surface) in the primitive "
                  "ramp, then re-run. Never fix by shrinking text to 'large'.")
    if any_error:
        return 2
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
