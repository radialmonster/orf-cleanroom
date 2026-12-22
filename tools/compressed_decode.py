#!/usr/bin/env python3
"""Decode compressed ORF values under the rules of lead #1414 (unverified).

Prints aggregate numbers only and writes no file.
Usage: python -I -B tools/compressed_decode.py FILE [FILE ...]
"""
import argparse
import os
import sys
from array import array

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from strip_start_audit import independent_strips  # noqa: E402
from adaptive_framing_probe import measure  # noqa: E402
from value_rule_harness import frame_words  # noqa: E402


def predict(w, n, nw):
    """W is two columns left, N two rows up, NW both (the same colour)."""
    if nw >= w and nw >= n:
        return w if w < n else n
    if nw <= w and nw <= n:
        return w if w > n else n
    if -32 <= w - nw <= 32 and -32 <= n - nw <= 32:
        return (w + n) >> 1
    return w + n - nw


def row_values(row, up):
    """One row of (side, m, long_form) words to values; `up` is the row two above, or None."""
    line, state = array('i'), [0, 0]
    for x, (side, m, _) in enumerate(row):
        lane = x & 1
        high = state[lane] + (~m if side & 4 else m)
        state[lane] = (3 * high + state[lane]) >> 5
        if x >= 2:
            base = predict(line[x - 2], up[x], up[x - 2]) if up else line[x - 2]
        else:
            base = up[x] if up else 0
        line.append(base + 4 * high + (side & 3))
    return line


def reconstruct(words):
    """Rows of (side, m, long_form) words to rows of values."""
    out = []
    for y, row in enumerate(words):
        out.append(row_values(row, out[y - 2] if y >= 2 else None))
    return out


def decode_rows(payload, width, height, on_row):
    """Call on_row(values) for each row in order, holding only the last two rows."""
    words, above = [], [None, None]

    def take(y, x, side, m, long_form):
        words.append((side, m, long_form))
        if x == width - 1:
            line = row_values(words, above[0])
            words.clear()
            above[0], above[1] = above[1], line
            on_row(line)

    result = measure(payload, width, height, on_word=take)
    if result['status'] != 'pass':
        raise ValueError('framing_' + result['status'])


def summary(rows):
    values = sorted(v for row in rows for v in row)
    count = len(values)
    return {'rows': len(rows), 'columns': len(rows[0]), 'min': values[0], 'p01': values[count // 100],
            'median': values[count // 2], 'p99': values[count * 99 // 100], 'max': values[-1],
            'negative': sum(v < 0 for v in values), 'above_4095': sum(v > 4095 for v in values)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('files', nargs='+', help='compressed ORF files')
    paths = parser.parse_args(argv).files
    status = 0
    for index, path in enumerate(paths, 1):
        try:
            with open(path, 'rb') as handle:
                geometry, payload = independent_strips(handle.read())
            print(index, summary(reconstruct(frame_words(payload, geometry['width'], geometry['height']))), flush=True)
        except (OSError, ValueError) as error:
            print(index, 'not decoded:', error, flush=True)
            status = 1
    return status


if __name__ == '__main__':
    sys.exit(main())
