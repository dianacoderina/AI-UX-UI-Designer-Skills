#!/usr/bin/env python3
"""caption_timer.py - chunk a short-film script into timed 2-4 word captions.

Part of the svg-cartoon-director skill (Coderina Skills). Python 3.9+, stdlib only.

Input: a plain-text script, one line per beat or sentence. Blank lines and lines
starting with '#' are ignored. A line may start with '@<seconds>' to pin its first
chunk to a start time (for example the start of a shot):

    Every night, Tomo waited.
    @3.1 Then a spark came knocking.
    @6.2 Now Tomo glows for everyone.

Output: a CAPTIONS array for the starter template (js), a Markdown table (md),
or JSON. Warnings go to stderr: chunks that are too fast to read, too wide for
the safe area, or a total that overruns the target length.

Timing rules (this skill's working defaults, not a published standard):
  duration = max(MIN_DUR, 0.3 s per word + 0.3 s), then stretched so the chunk
  never exceeds MAX_CPS characters per second. --audience kids slows everything.

Examples:
  python3 caption_timer.py script.txt
  python3 caption_timer.py script.txt --length 30 --format md
  echo "The kettle has three seconds left." | python3 caption_timer.py -
"""

import argparse
import json
import re
import sys

SENTENCE_END = ('.', '!', '?')
PHRASE_END = (',', ';', ':', '—', '–')
CONJUNCTIONS = {'and', 'but', 'so', 'then', 'or', 'because', 'when', 'while', 'until'}
MAX_CHARS_WIDE = 13  # roughly what fits the safe area at the template's 92 px caption size

PROFILES = {
    'general': {'min_dur': 0.8, 'per_word': 0.3, 'base': 0.3, 'max_cps': 15.0},
    'kids':    {'min_dur': 1.1, 'per_word': 0.42, 'base': 0.4, 'max_cps': 12.0},
}


def is_number(word):
    return bool(re.fullmatch(r"[\d.,%$€£]+", word.strip('"\'()')))


def _bare(word):
    return word.rstrip('"\')\u201d')


def split_phrases(words, min_words=2):
    """Split on punctuation and before conjunctions. One-word phrases that do not
    end a sentence are merged into the following phrase."""
    phrases, cur = [], []
    for i, w in enumerate(words):
        nxt = words[i + 1] if i + 1 < len(words) else None
        cur.append(w)
        b = _bare(w)
        if nxt is None:
            break
        if b.endswith(SENTENCE_END) or b.endswith(PHRASE_END):
            phrases.append(cur)
            cur = []
        elif nxt.lower().strip(',') in CONJUNCTIONS and len(cur) >= min_words:
            phrases.append(cur)
            cur = []
    if cur:
        phrases.append(cur)
    merged = []
    carry = []
    for ph in phrases:
        ph = carry + ph
        carry = []
        if len(ph) == 1 and not _bare(ph[0]).endswith(SENTENCE_END):
            carry = ph
            continue
        merged.append(ph)
    if carry:
        if merged:
            merged[-1].extend(carry)
        else:
            merged.append(carry)
    return merged


def balance(phrase, max_words=4):
    """Split one phrase into the fewest, most even chunks of <= max_words,
    never separating a number from the word after it."""
    n = len(phrase)
    k = -(-n // max_words)  # ceil
    sizes = [n // k + (1 if i < n % k else 0) for i in range(k)]
    chunks, i = [], 0
    for size in sizes:
        chunks.append(phrase[i:i + size])
        i += size
    for j in range(len(chunks) - 1):
        a, b = chunks[j], chunks[j + 1]
        if a and is_number(a[-1]) and b:
            if len(a) < max_words:
                a.append(b.pop(0))
            elif len(a) > 1:
                b.insert(0, a.pop())
    return [c for c in chunks if c]


def chunk_words(words, max_words=4, min_words=2):
    """Phrase-aware chunking. Returns a list of word lists, each 1-max_words long."""
    chunks = []
    for phrase in split_phrases(words, min_words=min_words):
        chunks.extend(balance(phrase, max_words=max_words))
    return chunks


def chunk_duration(text, n_words, prof):
    dur = max(prof['min_dur'], prof['per_word'] * n_words + prof['base'])
    cps_floor = len(text) / prof['max_cps']
    return round(max(dur, cps_floor), 2)


def parse_script(lines):
    """Yield (pinned_start_or_None, text) per non-empty line."""
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        pinned = None
        m = re.match(r'@(\d+(?:\.\d+)?)\s+(.*)$', line)
        if m:
            pinned = float(m.group(1))
            line = m.group(2).strip()
        yield pinned, line


def build(lines, prof, start=0.2, gap=0.1, max_words=4):
    caps, warnings = [], []
    t = start
    for pinned, text in parse_script(lines):
        if pinned is not None:
            if pinned < t - 1e-6:
                warnings.append('@%.2f overlaps the previous caption (ends %.2f); kept pin.' % (pinned, t))
            t = pinned
        for words in chunk_words(text.split(), max_words=max_words):
            chunk = ' '.join(words)
            dur = chunk_duration(chunk, len(words), prof)
            caps.append({'start': round(t, 2), 'end': round(t + dur, 2), 'text': chunk})
            if len(chunk) > MAX_CHARS_WIDE:
                warnings.append('"%s" is %d characters; the engine will shrink it. Consider rewording.'
                                % (chunk, len(chunk)))
            if len(words) > max_words:
                warnings.append('"%s" has %d words.' % (chunk, len(words)))
            t += dur
        t += gap
    return caps, warnings


def to_js(caps):
    out = ['const CAPTIONS = [']
    for i, c in enumerate(caps):
        end = 'Infinity' if i == len(caps) - 1 else '%.2f' % c['end']
        comma = ',' if i < len(caps) - 1 else ''
        out.append("  { start: %.2f, end: %s, text: %s }%s" % (c['start'], end, json.dumps(c['text']), comma))
    out.append('];')
    return '\n'.join(out)


def to_md(caps):
    out = ['| # | Start | End | Dur | Chunk |', '| :-- | :-- | :-- | :-- | :--- |']
    for i, c in enumerate(caps, 1):
        out.append('| %d | %.2f | %.2f | %.2f | %s |' % (i, c['start'], c['end'], c['end'] - c['start'], c['text']))
    return '\n'.join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Chunk a script into timed 2-4 word captions.')
    ap.add_argument('script', help="path to a text file, or '-' for stdin")
    ap.add_argument('--length', type=float, default=None, help='target film length in seconds (warns on overrun)')
    ap.add_argument('--audience', choices=sorted(PROFILES), default='general')
    ap.add_argument('--start', type=float, default=0.2, help='first caption start time (default 0.2)')
    ap.add_argument('--gap', type=float, default=0.1, help='gap between script lines in seconds (default 0.1)')
    ap.add_argument('--max-words', type=int, default=4, choices=[2, 3, 4])
    ap.add_argument('--format', choices=['js', 'md', 'json'], default='js')
    args = ap.parse_args(argv)

    if args.script == '-':
        lines = sys.stdin.read().splitlines()
    else:
        with open(args.script, encoding='utf-8') as fh:
            lines = fh.read().splitlines()

    prof = PROFILES[args.audience]
    caps, warnings = build(lines, prof, start=args.start, gap=args.gap, max_words=args.max_words)
    if not caps:
        print('No script lines found.', file=sys.stderr)
        return 1

    if args.format == 'js':
        print(to_js(caps))
    elif args.format == 'md':
        print(to_md(caps))
    else:
        print(json.dumps(caps, indent=2))

    total = caps[-1]['end']
    words = sum(len(c['text'].split()) for c in caps)
    print('\n%d chunks, %d words, captions end at %.2f s (%s profile).'
          % (len(caps), words, total, args.audience), file=sys.stderr)
    if args.length is not None and total > args.length:
        warnings.append('Captions run %.2f s past the %.0f s target: cut words, not reading time.'
                        % (total - args.length, args.length))
    for w in warnings:
        print('WARN  ' + w, file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
