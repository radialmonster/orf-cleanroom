#!/usr/bin/env python3
"""Synthetic tests for tools/preview_value_gate.py (no sample files)."""
import itertools
import os
import random
import sys
import unittest
from array import array

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import preview_value_gate as gate  # noqa: E402


class GateTest(unittest.TestCase):
    def test_cell_means_follow_planted_rectangles(self):
        c = gate.Cells(32, 24, 32, 24, 4, 3, 0.0)
        for y in range(24):
            row = [10 * (y // 8) + x // 8 for x in range(32)]
            c.add(y, [0] + list(itertools.accumulate(row)))
        self.assertEqual(c.means(), [10 * r + col for r in range(3) for col in range(4)])

    def test_crop_is_centred_and_keeps_aspect(self):
        self.assertEqual(gate.crop(1000, 600, 4, 3, 0.0), (100.0, 800.0, 0.0, 600.0))
        x0, w, y0, h = gate.crop(800, 800, 4, 3, 0.1)
        self.assertEqual((round(x0), round(w), round(y0), round(h)), (80, 640, 160, 480))

    def test_monotone_tone_curve_scores_one_and_wrong_fields_do_not(self):
        rng = random.Random(1)
        cells = [rng.random() for _ in range(600)]
        luma = [int(255 * v ** 0.45) for v in cells]
        self.assertGreater(gate.score(cells, luma, 30), 0.999)
        self.assertLess(abs(gate.score(gate.shift(cells, 30, 7), luma, 30)), 0.2)
        self.assertLess(gate.score(gate.drift(cells, 30, 0.5), luma, 30), 0.6)

    def test_row_offsets_do_not_count(self):
        rng = random.Random(2)
        luma = [rng.random() for _ in range(600)]
        offsets_only = [(i // 30) * 100.0 for i in range(600)]
        self.assertLess(abs(gate.score(offsets_only, luma, 30)), 0.05)
        # Ranks are frame-wide, so row offsets change within-row rank spacing only slightly.
        shifted = [v + (i // 30) * 100.0 for i, v in enumerate(luma)]
        self.assertGreater(gate.score(shifted, luma, 30), 0.97)

    def test_wrong_order_differs_from_correct_order(self):
        raw = bytes(range(16)) * 2
        for packing, order, w in (("packed-12", "plain", 16), ("packed-12.8", "lsb", 20),
                                  ("packed-16", "le", 16)):
            chunk = raw[:gate.orf_decode.row_bytes(packing, w)]
            good = gate.orf_decode.unpack_row(packing, order, chunk, w)[0]
            bad = gate.wrong_order_row(packing, order, chunk, w)
            self.assertIsInstance(bad, array)
            self.assertNotEqual(list(good), list(bad))

    def test_decision_rule(self):
        def row(correct, wrong):
            return {"correct": correct, "wrong_order": wrong, "toggled_layout": wrong}

        self.assertEqual(gate.decide([row(0.9, 0.1)] * 4), "keep")
        self.assertEqual(gate.decide([row(0.4, 0.0)] * 4), "drop")
        self.assertEqual(gate.decide([row(0.9, 0.88)] * 4), "drop")
        self.assertEqual(gate.decide([row(0.7, 0.1)] * 4), "screen-only")


if __name__ == "__main__":
    unittest.main()
