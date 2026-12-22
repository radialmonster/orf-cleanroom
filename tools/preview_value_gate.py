#!/usr/bin/env python3
"""Can the embedded preview reject a wrong raw value recovery? Test it on V0.

Supports: ROADMAP.md "Test the test first"; plan recorded on issue #301 before
any score was computed. V0 values come from decoder/orf_decode.py, so a correct
decode and deliberately wrong ones can both be scored against the preview.

Score R: for every preview luma DC cell, the mean raw value of the rectangle it
maps to; rank both fields over the whole frame, subtract each cell row's mean
rank, Pearson correlation. The rectangle is the largest centred rectangle of the
stored raw with the preview's aspect, shrunk by margin m per side.

One margin is chosen on development files (even positions in SHA-256 order) and
applied to the held-out files (odd positions). Prints aggregates only; writes no
files. Standard library only (Python 3.8+). Released under CC0 1.0.

Usage: python -I -B tools/preview_value_gate.py FILE [FILE ...]
Files that are not V0, or have no baseline JPEG of at least 1000 x 1000, are
listed as skipped.
"""
import itertools
import json
import os
import random
import sys
from array import array

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, os.pardir, "decoder"))
import jpeg_dc  # noqa: E402
import orf_decode  # noqa: E402

MARGINS = (0.0, 0.005, 0.01, 0.015, 0.02, 0.03, 0.045)
DRIFT_STEPS = (0.02, 0.1, 0.5)
SHIFTS = (1, 4, 16)
WRONG = ("wrong_order", "toggled_layout", "low8")
KEEP_MEDIAN, KEEP_GAP = 0.8, 0.2
DROP_MEDIAN, DROP_GAP, DROP_FRACTION = 0.5, 0.05, 0.25


def ranks(values):
    """Average ranks (ties share the mean of their positions)."""
    order = sorted(range(len(values)), key=values.__getitem__)
    out = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2.0
        i = j + 1
    return out


def row_centre(values, width):
    out = []
    for start in range(0, len(values), width):
        row = values[start:start + width]
        mean = sum(row) / len(row)
        out.extend(v - mean for v in row)
    return out


def pearson(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    saa = sum((x - ma) ** 2 for x in a)
    sbb = sum((y - mb) ** 2 for y in b)
    return sab / (saa * sbb) ** 0.5 if saa and sbb else 0.0


def score(cells, luma, width):
    return pearson(row_centre(ranks(cells), width), row_centre(ranks(luma), width))


def edges(start, length, pixels, cells):
    """Raw coordinate of every DC cell boundary; the last cell ends at the preview edge."""
    return [int(round(start + min(8 * i, pixels) * length / pixels)) for i in range(cells + 1)]


def crop(w, h, pw, ph, margin):
    """(x0, width, y0, height) of the centred preview-aspect rectangle shrunk by margin."""
    cw, ch = (w, w * ph / pw) if w * ph <= h * pw else (h * pw / ph, h)
    cw, ch = cw * (1 - 2 * margin), ch * (1 - 2 * margin)
    return (w - cw) / 2, cw, (h - ch) / 2, ch


class Cells:
    """Accumulate per-cell means from raw rows given in image order."""

    def __init__(self, w, h, pw, ph, wb, hb, margin):
        x0, cw, y0, ch = crop(w, h, pw, ph, margin)
        self.xe, self.ye = edges(x0, cw, pw, wb), edges(y0, ch, ph, hb)
        self.wb, self.hb = wb, hb
        self.sums = [0] * (wb * hb)
        self.row = 0

    def add(self, y, prefix):
        """prefix[i] is the sum of the first i values of raw row y."""
        while self.row < self.hb and y >= self.ye[self.row + 1]:
            self.row += 1
        if self.row >= self.hb or y < self.ye[self.row]:
            return
        base = self.row * self.wb
        for c in range(self.wb):
            self.sums[base + c] += prefix[self.xe[c + 1]] - prefix[self.xe[c]]

    def means(self):
        out = []
        for r in range(self.hb):
            rows = self.ye[r + 1] - self.ye[r]
            for c in range(self.wb):
                n = rows * (self.xe[c + 1] - self.xe[c])
                out.append(self.sums[r * self.wb + c] / n if n else 0.0)
        return out


def wrong_order_row(packing, order, raw, w):
    """The same bytes with the opposite bit or byte order inside each unit."""
    out = array("H", bytes(2 * w))
    if packing == "packed-16":
        return orf_decode.unpack_row(packing, "be" if order == "le" else "le", raw, w)[0]
    if packing == "packed-12":
        if order == "word4-reversed":
            raw = orf_decode.reverse_words4(raw)
        for k, (a, b, c) in enumerate(zip(raw[0::3], raw[1::3], raw[2::3])):
            out[2 * k], out[2 * k + 1] = a | (b & 15) << 8, b >> 4 | c << 4
        return out
    for unit in range(5):
        b0, b1, b2 = raw[3 * unit::16], raw[3 * unit + 1::16], raw[3 * unit + 2::16]
        out[2 * unit::10] = array("H", [a << 4 | b >> 4 for a, b in zip(b0, b1)])
        out[2 * unit + 1::10] = array("H", [(b & 15) << 8 | c for b, c in zip(b1, b2)])
    return out


def drift(cells, width, step, seed=0):
    """Add a random walk along each cell row, step a multiple of the interquartile range."""
    s = sorted(cells)
    sd = step * (s[3 * len(s) // 4] - s[len(s) // 4])
    rng = random.Random(seed)
    out = []
    for start in range(0, len(cells), width):
        walk = 0.0
        for v in cells[start:start + width]:
            walk += rng.gauss(0.0, sd)
            out.append(v + walk)
    return out


def shift(cells, width, k):
    out = []
    for start in range(0, len(cells), width):
        row = cells[start:start + width]
        out.extend(row[k:] + row[:k])
    return out


def measure(path):
    """Cells per margin and per decode variant, plus preview luma. None if unusable."""
    p = orf_decode.Payload(path)
    sig = p.sig
    if sig["size_class"] == "variable":
        return {"skipped": "not V0", "sha256": sig["sha256"]}
    with open(path, "rb") as f:
        data = f.read()
    preview = jpeg_dc.find_preview(data)
    if preview is None:
        return {"skipped": "no preview of at least 1000 x 1000", "sha256": sig["sha256"]}
    _, offset, _, pw, ph = preview
    wb, hb, luma = jpeg_dc.decode(data, offset)
    dec = orf_decode.decode_file(path)
    w, h = dec["width"], dec["height"]
    packing, order, layout = dec["packing"], dec["order"], dec["row_layout"]
    other = "natural" if layout == "two-field" else "two-field"
    rb = orf_decode.row_bytes(packing, w)
    down = 4 if packing == "packed-16" else 0    # 12-bit value stored << 4
    names = ("correct",) + WRONG
    cells = {n: [Cells(w, h, pw, ph, wb, hb, m) for m in MARGINS] for n in names}
    with open(path, "rb") as f:
        def read(row):
            return p.read(f, row * rb, rb)

        for y in range(h):
            raw = read(orf_decode.stored_row(y, h, layout))
            values = orf_decode.unpack_row(packing, order, raw, w)[0]
            rows = {
                "correct": values,
                "wrong_order": wrong_order_row(packing, order, raw, w),
                "toggled_layout": orf_decode.unpack_row(
                    packing, order, read(orf_decode.stored_row(y, h, other)), w)[0],
                "low8": [(v >> down) & 255 for v in values],
            }
            for n in names:
                prefix = [0]
                prefix.extend(itertools.accumulate(rows[n]))
                for c in cells[n]:
                    c.add(y, prefix)
    return {"sha256": sig["sha256"], "model": sig["model"], "grid": [wb, hb], "luma": luma,
            "cells": {n: [c.means() for c in cells[n]] for n in names}}


def controls(item, m, other_luma):
    wb = item["grid"][0]
    good = item["cells"]["correct"][m]
    luma = item["luma"]
    out = {"correct": score(good, luma, wb)}
    for n in WRONG:
        out[n] = score(item["cells"][n][m], luma, wb)
    for step in DRIFT_STEPS:
        out["drift_%s" % step] = score(drift(good, wb, step), luma, wb)
    for k in SHIFTS:
        out["shift_%d" % k] = score(shift(good, wb, k), luma, wb)
    out["other_preview"] = None if other_luma is None else score(good, other_luma, wb)
    return out


def median(values):
    s = sorted(values)
    n = len(s)
    return (s[(n - 1) // 2] + s[n // 2]) / 2.0


def decide(held):
    """Apply the rule fixed on #301 to held-out per-file scores."""
    correct = [r["correct"] for r in held]
    layout_order = ("wrong_order", "toggled_layout")
    close = sum(any(r[n] > r["correct"] - DROP_GAP for n in layout_order) for r in held)
    if median(correct) < DROP_MEDIAN or close > DROP_FRACTION * len(held):
        return "drop"
    clear = all(r[n] <= r["correct"] - KEEP_GAP for r in held for n in layout_order)
    if median(correct) >= KEEP_MEDIAN and clear:
        return "keep"
    return "screen-only"


def main(paths):
    items, skipped, failed, seen = [], [], 0, set()
    for index, path in enumerate(paths, 1):
        try:
            item = measure(path)
        except (OSError, ValueError, IndexError, KeyError, orf_decode.NotSpecified) as exc:
            failed += 1
            skipped.append({"input": index, "reason": type(exc).__name__})
            continue
        if item["sha256"] in seen:
            continue
        seen.add(item["sha256"])
        (skipped if "skipped" in item else items).append(item)
    items.sort(key=lambda i: i["sha256"])
    report = {"skipped": skipped, "files": []}
    if len(items) >= 2:
        dev = items[0::2]
        medians = [median([score(i["cells"]["correct"][m], i["luma"], i["grid"][0]) for i in dev])
                   for m in range(len(MARGINS))]
        m = max(range(len(MARGINS)), key=medians.__getitem__)
        report["development_median_by_margin"] = dict(zip(map(str, MARGINS), [round(v, 4) for v in medians]))
        report["margin"] = MARGINS[m]
        held = []
        for k, item in enumerate(items):
            other = next((items[(k + d) % len(items)] for d in range(1, len(items))
                          if items[(k + d) % len(items)]["grid"] == item["grid"]), None)
            scores = controls(item, m, other and other["luma"])
            split = "held-out" if k % 2 else "development"
            if k % 2:
                held.append(scores)
            report["files"].append({"sha256": item["sha256"], "model": item["model"], "grid": item["grid"],
                                    "split": split,
                                    "R": {n: None if v is None else round(v, 4) for n, v in scores.items()}})
        report["held_out_median_correct"] = round(median([s["correct"] for s in held]), 4)
        report["held_out_min_correct"] = round(min(s["correct"] for s in held), 4)
        report["decision"] = decide(held)
    print(json.dumps(report, indent=1))
    return 1 if failed or len(items) < 2 else 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) > 1 else 2)
    sys.exit(main(sys.argv[1:]))
