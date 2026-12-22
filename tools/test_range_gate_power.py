#!/usr/bin/env python3
"""Synthetic tests for tools/range_gate_power.py (no sample files)."""
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import range_gate_power as gate  # noqa: E402


class RangeGateTest(unittest.TestCase):
    def setUp(self):
        rng = random.Random(3)
        self.rows = [[rng.randrange(300, 600) for _ in range(40)] for _ in range(30)]

    def test_matching_decoder_rebuilds_truth(self):
        for name in gate.PREDICTORS:
            built, bad = gate.rebuild(self.rows, gate.residuals(self.rows, name), name)
            self.assertEqual((built, bad), (self.rows, 0))

    def test_median_predictor_cases(self):
        self.assertEqual(gate.predict("median", 10, 20, 25), 10)
        self.assertEqual(gate.predict("median", 10, 20, 5), 20)
        self.assertEqual(gate.predict("median", 10, 20, 12), 18)

    def test_lane_swap_and_slip(self):
        self.assertEqual(gate.damage([1, 2, 3, 4], "lanes_swapped", 4), [2, 1, 4, 3])
        self.assertEqual(gate.damage([1, 2, 3], "word_slip", 3), [2, 3, 3])

    def test_range_catches_drift_and_misses_a_flat_frame(self):
        ramp = [[min(4095, 100 * x) for x in range(40)] for _ in range(30)]
        self.assertGreater(gate.trials(ramp)["left", "sign_flipped"], 0)
        flat = [[2000] * 40 for _ in range(30)]
        self.assertEqual(max(gate.trials(flat).values()), 0)

    def test_verdict(self):
        self.assertEqual(gate.verdict([5, 5, 5], 5), "usable gate")
        self.assertEqual(gate.verdict([5, 5, 4], 5), "screen only")
        self.assertEqual(gate.verdict([1, 2, 1], 5), "drop")


if __name__ == "__main__":
    unittest.main()
