#!/usr/bin/env python3
"""Check decoded column parity against the declared Exif CFA pattern (V0 G4).

In a 2x2 colour filter cell the two green sites share one diagonal. Swapping
the two pixels of a packed unit moves green to the other diagonal, so the
Exif CFAPattern (0xa302) declaration tests the order, provided its origin is
the stored origin. R = mean |v00 - v11| / mean |v01 - v10| over all cells at
even rows and columns; the smaller diagonal is taken as green and a file is
decisive if |ln R| >= 0.05. Packed-16 files (one word per pixel) are controls.
The plan was recorded on lead #75 before any statistic was computed.

Prints aggregates only; writes no files. Standard library only (Python 3.8+).
Released under CC0 1.0.

Usage: python -I -B tools/cfa_order_probe.py FILE [FILE ...]
"""
import json
import math
import os
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "decoder"))
import orf_decode  # noqa: E402

MARGIN, NEEDED = 0.05, 10


def declared_pattern(data):
    """The 2x2 CFA colours (0 red, 1 green, 2 blue) from Exif 0xa302, or None."""
    e = "<" if data[:2] == b"II" else ">"

    def u(fmt, off):
        return struct.unpack_from(e + fmt, data, off)[0]

    def ifd(off):
        out = {}
        for i in range(u("H", off)):
            p = off + 2 + 12 * i
            out[u("H", p)] = (u("I", p + 4), p + 8)
        return out

    top = ifd(u("I", 4))
    if 0x8769 not in top:
        return None
    exif = ifd(u("I", top[0x8769][1]))
    if 0xA302 not in exif:
        return None
    count, at = exif[0xA302]
    if count > 4:
        at = u("I", at)
    if count != 8 or u("H", at) != 2 or u("H", at + 2) != 2:
        return None
    return list(data[at + 4:at + 8])


def green_diagonal(pattern):
    """'main' (cells 00, 11), 'anti' (01, 10) or None."""
    if pattern is None:
        return None
    if pattern[0] == pattern[3] == 1 and 1 not in (pattern[1], pattern[2]):
        return "main"
    if pattern[1] == pattern[2] == 1 and 1 not in (pattern[0], pattern[3]):
        return "anti"
    return None


def diagonal_ratio(row_pairs):
    """R over an iterable of (even row, odd row) value sequences."""
    main = anti = 0
    for upper, lower in row_pairs:
        n = min(len(upper), len(lower)) // 2 * 2
        main += sum(map(lambda a, b: abs(a - b), upper[0:n:2], lower[1:n:2]))
        anti += sum(map(lambda a, b: abs(a - b), upper[1:n:2], lower[0:n:2]))
    return main / anti if main and anti else None


def judge(ratio, declared):
    """'match', 'mismatch' or 'undecided' for one file."""
    if ratio is None or declared is None or abs(math.log(ratio)) < MARGIN:
        return "undecided"
    return "match" if (ratio < 1) == (declared == "main") else "mismatch"


def decide(files):
    """files: (packing, outcome) pairs. Applies the recorded rule."""
    controls = [o for p, o in files if p == "packed-16"]
    units = [o for p, o in files if p != "packed-16"]
    if "mismatch" in controls:
        return "test invalid: a control mismatches"
    if "match" not in controls:
        return "test invalid: no decisive control"
    decisive = [o for o in units if o != "undecided"]
    if len(decisive) >= NEEDED and set(decisive) == {"match"}:
        return "keep emitted order"
    if len(decisive) >= NEEDED and set(decisive) == {"mismatch"}:
        return "reverse emitted order"
    return "no change"


def measure(path):
    dec = orf_decode.decode_file(path)
    with open(path, "rb") as f:
        pattern = declared_pattern(f.read())
    w, h = dec["width"], dec["height"]
    payload = orf_decode.Payload(path)
    rb = orf_decode.row_bytes(dec["packing"], w)
    with open(path, "rb") as f:
        def row(y):
            raw = payload.read(f, orf_decode.stored_row(y, h, dec["row_layout"]) * rb, rb)
            return orf_decode.unpack_row(dec["packing"], dec["order"], raw, w)[0]

        ratio = diagonal_ratio((row(y), row(y + 1)) for y in range(0, h - 1, 2))
    green = green_diagonal(pattern)
    return {"sha256": dec["sha256"], "model": dec["model"], "packing": dec["packing"],
            "row_layout": dec["row_layout"], "declared_pattern": pattern, "declared_green": green,
            "ratio_main_over_anti": None if ratio is None else round(ratio, 6),
            "outcome": judge(ratio, green)}


def main(paths):
    rows, failed = [], 0
    for index, path in enumerate(paths, 1):
        try:
            rows.append(measure(path))
        except (OSError, ValueError, IndexError, KeyError, struct.error, orf_decode.NotSpecified) as exc:
            print("input %d: %s" % (index, type(exc).__name__), file=sys.stderr)
            failed += 1
    unique = {r["sha256"]: r for r in rows}.values()
    print(json.dumps({"decision": decide([(r["packing"], r["outcome"]) for r in unique]),
                      "files": rows}, indent=1))
    return 1 if failed or not rows else 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 else 2)
    sys.exit(main(sys.argv[1:]))
