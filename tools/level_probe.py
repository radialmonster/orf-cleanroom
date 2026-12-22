#!/usr/bin/env python3
"""Clipping value and dark end of decoded V0 files (specs/V0.md G7).

Per 2x2 cell position, on 12-bit values (packed-16 shifted down by 4): the
largest value, how many pixels hold it, and the 0.01% and 1% percentiles. A
position is "clipped" if its largest value holds at least 0.01% of the pixels
and at least ten times the mean of the 16 values below it. These thresholds
were chosen after an exploratory run. A low percentile is only an upper bound
on the black level: no dark frame is implied.

Prints aggregates only; writes no files. Standard library only (Python 3.8+).
Released under CC0 1.0.

Usage: python -I -B tools/level_probe.py FILE [FILE ...]
"""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "decoder"))
import orf_decode  # noqa: E402


def summarize(hist, step=1):
    """hist: {stored word: count}; step: stored words per 12-bit value."""
    keys = sorted(hist)
    total = sum(hist.values())

    def percentile(share):
        seen = 0
        for k in keys:
            seen += hist[k]
            if seen >= share * total:
                return k // step

    top = keys[-1]
    below = sum(n for k, n in hist.items() if top - 16 * step <= k < top) / 16
    return {"p0.01": percentile(0.0001), "p1": percentile(0.01), "max": top // step,
            "count_at_max": hist[top], "pixels": total,
            "clipped": hist[top] >= total * 0.0001 and hist[top] >= 10 * below}


def measure(path):
    dec = orf_decode.decode_file(path)
    w, h = dec["width"], dec["height"]
    payload = orf_decode.Payload(path)
    rb = orf_decode.row_bytes(dec["packing"], w)
    hists = [collections.Counter() for _ in range(4)]
    with open(path, "rb") as f:
        for y in range(h):
            raw = payload.read(f, orf_decode.stored_row(y, h, dec["row_layout"]) * rb, rb)
            row = orf_decode.unpack_row(dec["packing"], dec["order"], raw, w)[0]
            for c in (0, 1):
                hists[(y & 1) * 2 + c].update(row[c::2])
    step = 16 if dec["packing"] == "packed-16" else 1
    return {"sha256": dec["sha256"], "model": dec["model"], "packing": dec["packing"],
            "positions": [summarize(x, step) for x in hists]}


def main(paths):
    failed = 0
    for index, path in enumerate(paths, 1):
        try:
            print(json.dumps(measure(path), sort_keys=True), flush=True)
        except (OSError, ValueError, IndexError, KeyError, orf_decode.NotSpecified) as exc:
            print("input %d: %s" % (index, type(exc).__name__), file=sys.stderr)
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 else 2)
    sys.exit(main(sys.argv[1:]))
