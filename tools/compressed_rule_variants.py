#!/usr/bin/env python3
"""Compare the compressed decode rules of lead #1414 with close alternatives.

For each file and each variant it decodes the first ROWS rows and prints the mean,
the 1st percentile, the minimum, the maximum and how many values differ from the
recorded rules. Aggregates only; no file is written.

Usage: python -I -B tools/compressed_rule_variants.py [--rows N] FILE [FILE ...]
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from strip_start_audit import independent_strips  # noqa: E402
from value_rule_harness import frame_words  # noqa: E402


def predictor(limit=32, tie_w=True, tie_n=True, rounding='down', average_outside=False):
    """tie_w, tie_n: whether NW equal to that neighbour still counts as beyond it."""
    def average(w, n):
        if rounding == 'up':
            return (w + n + 1) >> 1
        if rounding == 'even':
            return round((w + n) / 2)
        return (w + n) >> 1

    def predict(w, n, nw):
        above = (nw >= w if tie_w else nw > w) and (nw >= n if tie_n else nw > n)
        below = (nw <= w if tie_w else nw < w) and (nw <= n if tie_n else nw < n)
        near = -limit <= w - nw <= limit and -limit <= n - nw <= limit
        if above or below:
            if average_outside and near:
                return average(w, n)
            return (w if w < n else n) if above else (w if w > n else n)
        return average(w, n) if near else w + n - nw
    return predict


# name -> (predictor, (factor of the high part, factor of the old state, shift))
VARIANTS = {
    'recorded': (predictor(), (3, 1, 5)),
    'state weight 2': (predictor(), (3, 2, 5)),
    'state weight 0': (predictor(), (3, 0, 5)),
    'state 11/128': (predictor(), (11, 4, 7)),
    'state 25/256': (predictor(), (25, 8, 8)),
    'limit 31': (predictor(limit=31), (3, 1, 5)),
    'limit 33': (predictor(limit=33), (3, 1, 5)),
    'ties in between': (predictor(tie_w=False, tie_n=False), (3, 1, 5)),
    'tie with W in between': (predictor(tie_w=False), (3, 1, 5)),
    'tie with N in between': (predictor(tie_n=False), (3, 1, 5)),
    'average up': (predictor(rounding='up'), (3, 1, 5)),
    'average to even': (predictor(rounding='even'), (3, 1, 5)),
    'average also outside': (predictor(average_outside=True), (3, 1, 5)),
}


def reconstruct(words, predict, state_rule):
    factor, keep, shift = state_rule
    out = []
    for y, row in enumerate(words):
        up = out[y - 2] if y >= 2 else None
        line, state = [], [0, 0]
        for x, (side, m, _) in enumerate(row):
            lane = x & 1
            high = state[lane] + (~m if side & 4 else m)
            state[lane] = (factor * high + keep * state[lane]) >> shift
            if x >= 2:
                base = predict(line[x - 2], up[x], up[x - 2]) if up else line[x - 2]
            else:
                base = up[x] if up else 0
            line.append(base + 4 * high + (side & 3))
        out.append(line)
    return out


def compare(words):
    """Yield (name, summary) for every variant; 'recorded' comes first."""
    recorded = None
    for name, (predict, state_rule) in VARIANTS.items():
        rows = reconstruct(words, predict, state_rule)
        if recorded is None:
            recorded = rows
        values = sorted(v for row in rows for v in row)
        count = len(values)
        yield name, {'mean': round(sum(values) / count, 3), 'p01': values[count // 100],
                     'min': values[0], 'max': values[-1],
                     'differs': sum(a != b for one, two in zip(rows, recorded) for a, b in zip(one, two))}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('files', nargs='+', help='compressed ORF files')
    parser.add_argument('--rows', type=int, default=500)
    args = parser.parse_args(argv)
    status = 0
    for index, path in enumerate(args.files, 1):
        try:
            with open(path, 'rb') as handle:
                geometry, payload = independent_strips(handle.read())
            words = frame_words(payload, geometry['width'], geometry['height'], args.rows)
        except (OSError, ValueError) as error:
            print(index, 'not decoded:', error)
            status = 1
            continue
        for name, result in compare(words):
            print(index, name.ljust(24), result, flush=True)
    return status


if __name__ == '__main__':
    sys.exit(main())
