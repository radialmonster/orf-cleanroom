#!/usr/bin/env python3
"""How much does a 12-bit range constraint reject? Measured on V0, truth known.

Supports: ROADMAP.md "Test the test first"; plan recorded on issue #301 before
any result was computed. A centred window of a V0 image is turned into
prediction residuals by a known generator and rebuilt by a wrong decoder. The
window is rejected if any rebuilt value leaves 0..4095. The matching decoder
rebuilds the truth, which is checked on every run.

This says nothing about which predictor or coding a camera uses. Prints
aggregates only; writes no files. Standard library only (Python 3.8+).
Released under CC0 1.0.

Usage: python -I -B tools/range_gate_power.py FILE [FILE ...]
"""
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, os.pardir, "decoder"))
import orf_decode  # noqa: E402

PREDICTORS = ("left", "average", "median")
ERRORS = ("sign_flipped", "low2_cleared", "sign_1_in_1000", "lanes_swapped", "word_slip")
WIDTH, HEIGHT, LIMIT = 1024, 512, 4095


def predict(name, left, up, corner):
    if name == "left":
        return left
    if name == "average":
        return (left + up) // 2
    if corner >= max(left, up):
        return min(left, up)
    if corner <= min(left, up):
        return max(left, up)
    return left + up - corner


def residuals(rows, name):
    """r = x - P for every position outside the two seed rows and columns, raster order."""
    out = []
    for y in range(2, len(rows)):
        row, above = rows[y], rows[y - 2]
        for x in range(2, len(row)):
            out.append(row[x] - predict(name, row[x - 2], above[x], above[x - 2]))
    return out


def damage(res, error, width):
    """The residual stream as a wrong decoder would read it. width = residuals per row."""
    if error == "sign_flipped":
        return [-r for r in res]
    if error == "low2_cleared":
        return [r >> 2 << 2 for r in res]
    if error == "sign_1_in_1000":
        rng = random.Random(0)
        return [-r if rng.random() < 0.001 else r for r in res]
    if error == "lanes_swapped":
        out = list(res)
        for start in range(0, len(out), width):
            for i in range(start, start + width - 1, 2):
                out[i], out[i + 1] = out[i + 1], out[i]
        return out
    if error == "word_slip":
        return res[1:] + res[-1:]
    raise ValueError(error)


def rebuild(rows, res, name):
    """Return (rebuilt rows, number of values outside 0..LIMIT). Seeds come from rows."""
    out = [list(rows[0]), list(rows[1])] + [list(r[:2]) for r in rows[2:]]
    width = len(rows[0])
    bad = i = 0
    for y in range(2, len(rows)):
        row, above = out[y], out[y - 2]
        for x in range(2, width):
            v = predict(name, row[x - 2], above[x], above[x - 2]) + res[i]
            i += 1
            if not 0 <= v <= LIMIT:
                bad += 1
                # Keep the arithmetic finite after the first violation.
                v = max(-(1 << 20), min(1 << 20, v))
            row.append(v)
    return out, bad


def trials(rows):
    """{(generator, wrong decoder): fraction of rebuilt values outside the range}."""
    width = len(rows[0]) - 2
    count = width * (len(rows) - 2)
    out = {}
    for gen in PREDICTORS:
        res = residuals(rows, gen)
        built, bad = rebuild(rows, res, gen)
        if built != rows or bad:
            raise AssertionError("matching decoder did not rebuild the truth")
        for other in PREDICTORS:
            if other != gen:
                out[gen, "predictor_" + other] = rebuild(rows, res, other)[1] / count
        for error in ERRORS:
            out[gen, error] = rebuild(rows, damage(res, error, width), gen)[1] / count
    return out


def window(path):
    """12-bit values of the centred window of a V0 file, or None if it is not V0."""
    p = orf_decode.Payload(path)
    if p.sig["size_class"] == "variable":
        return None
    dec = orf_decode.decode_file(path)
    w, h = dec["width"], dec["height"]
    ww, wh = min(WIDTH, w) // 2 * 2, min(HEIGHT, h) // 2 * 2
    x0, y0 = (w - ww) // 2 // 2 * 2, (h - wh) // 2 // 2 * 2
    rb = orf_decode.row_bytes(dec["packing"], w)
    down = 4 if dec["packing"] == "packed-16" else 0
    rows = []
    with open(path, "rb") as f:
        for y in range(y0, y0 + wh):
            raw = p.read(f, orf_decode.stored_row(y, h, dec["row_layout"]) * rb, rb)
            values = orf_decode.unpack_row(dec["packing"], dec["order"], raw, w)[0]
            rows.append([v >> down for v in values[x0:x0 + ww]])
    return dec["sha256"], dec["model"], rows


def verdict(rejected_by_generator, files):
    total = sum(rejected_by_generator)
    if all(n == files for n in rejected_by_generator):
        return "usable gate"
    if total < files * len(rejected_by_generator) / 2:
        return "drop"
    return "screen only"


def main(paths):
    per_file, seen, failed = [], set(), 0
    for index, path in enumerate(paths, 1):
        try:
            found = window(path)
        except (OSError, ValueError, IndexError, KeyError, orf_decode.NotSpecified) as exc:
            print("input %d: %s" % (index, type(exc).__name__), file=sys.stderr)
            failed += 1
            continue
        if found is None or found[0] in seen:
            continue
        seen.add(found[0])
        sha, model, rows = found
        values = sorted(v for r in rows for v in r)
        result = trials(rows)
        per_file.append({"sha256": sha, "model": model,
                         "value_percentiles_1_50_99": [values[len(values) * q // 100] for q in (1, 50, 99)],
                         "out_of_range": {"%s>%s" % k: round(v, 6) for k, v in result.items()}})
    summary = {}
    if per_file:
        classes = {}
        for key in per_file[0]["out_of_range"]:
            gen, wrong = key.split(">")
            classes.setdefault(wrong, []).append(key)
        for wrong, keys in classes.items():
            rejected = [sum(f["out_of_range"][k] > 0 for f in per_file) for k in keys]
            fractions = sorted(f["out_of_range"][k] for f in per_file for k in keys)
            summary[wrong] = {"rejected_files_by_generator": {k.split(">")[0]: n for k, n in zip(keys, rejected)},
                              "files": len(per_file),
                              "median_fraction_out": fractions[len(fractions) // 2],
                              "verdict": verdict(rejected, len(per_file))}
    print(json.dumps({"summary": summary, "files": per_file}, indent=1))
    return 1 if failed or not per_file else 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 else 2)
    sys.exit(main(sys.argv[1:]))
