#!/usr/bin/env python3
"""Check a proposed value rule against the verified two-lane framing.

Built only from findings in this repository:
  words      2026-12-22--mszyndel--two-lane-adaptive-framing-word-count (#1378)
  range      lead #1388 (unverified): a range test screens, it does not confirm
This module proposes no value rule: nothing here says what the side bits or m
mean. A contributor writes a function of the words and passes its output here.

    from value_rule_harness import frame_words, score
    words = frame_words(payload, width, height)    # rows of (side, m, long_form)
    rows = my_rule(words)                          # rows of integers
    print(score(rows, maximum=4095))

Prints and returns aggregates only; writes no files. Standard library only.
Released under CC0 1.0.

Usage: python -I -B tools/value_rule_harness.py FILE [ROWS]
  prints word statistics for the first ROWS rows (default 64), no rule.
"""
import collections
import json
import os
import random
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adaptive_framing_probe import measure  # noqa: E402
from strip_start_audit import independent_strips  # noqa: E402


class Enough(Exception):
    pass


def frame_words(payload, width, height, rows=None):
    """The first `rows` rows of words (all if None) as lists of (side, m, long_form)."""
    wanted = height if rows is None else min(rows, height)
    out = []

    def take(y, x, side, m, long_form):
        if y >= wanted:
            raise Enough
        if x == 0:
            out.append([])
        out[-1].append((side, m, long_form))

    try:
        result = measure(payload, width, height, on_word=take)
    except Enough:
        return out
    if result["status"] != "pass":
        raise ValueError("framing_" + result["status"])
    return out


def score(rows, maximum, seed=0):
    """Screens for a candidate's values. Passing them does not confirm a rule.

    out_of_range: share of values outside 0..maximum.
    horizontal, vertical: mean |difference| between same-colour neighbours two
    apart, divided by the same mean for randomly paired values. Near 1 means no
    spatial structure; a flat or constant output gives None.
    """
    values = [v for r in rows for v in r]
    rng = random.Random(seed)
    other = list(values)
    rng.shuffle(other)
    base = sum(abs(a - b) for a, b in zip(values, other)) / len(values)

    def ratio(pairs):
        total = count = 0
        for a, b in pairs:
            total += abs(a - b)
            count += 1
        return round(total / count / base, 4) if count and base else None

    return {"values": len(values),
            "out_of_range": round(sum(not 0 <= v <= maximum for v in values) / len(values), 6),
            "distinct": len(set(values)),
            "horizontal": ratio((r[x], r[x - 2]) for r in rows for x in range(2, len(r))),
            "vertical": ratio((a, b) for y in range(2, len(rows)) for a, b in zip(rows[y], rows[y - 2]))}


def summarize(words):
    flat = [w for r in words for w in r]
    sides = collections.Counter(w[0] for w in flat)
    zero_sides = collections.Counter(w[0] for w in flat if w[1] == 0)
    return {"rows": len(words), "words": len(flat),
            "side_counts": [sides[i] for i in range(8)],
            "side_counts_where_m_is_0": [zero_sides[i] for i in range(8)],
            "long_forms": sum(w[2] for w in flat)}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    geometry, payload = independent_strips(Path(argv[0]).read_bytes())
    rows = int(argv[1]) if len(argv) > 1 else 64
    print(json.dumps(summarize(frame_words(payload, geometry["width"], geometry["height"], rows))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
