#!/usr/bin/env python3
"""Synthetic tests for tools/value_rule_harness.py (no sample files)."""
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import value_rule_harness as harness  # noqa: E402
from test_adaptive_framing_probe import encode, pack  # noqa: E402


class HarnessTest(unittest.TestCase):
    def test_words_are_the_encoded_ones(self):
        row = [0] * 10 + [16, 17, 3, 1024, 1023, 2] + [1] * 8
        payload = pack(encode([row, row]))
        words = harness.frame_words(payload, len(row), 2)
        for out in words:
            self.assertEqual([w[1] for w in out], row)
            self.assertEqual([w[0] for w in out], [i % 8 for i in range(len(row))])
        self.assertTrue(any(w[2] for w in words[0]))
        self.assertEqual(harness.frame_words(payload, len(row), 2, rows=1), words[:1])
        self.assertRaises(ValueError, harness.frame_words, payload[:-4], len(row), 2)

    def test_score_separates_structure_from_noise(self):
        smooth = [[10 * x + y for x in range(64)] for y in range(64)]
        rng = random.Random(1)
        noise = [[rng.randrange(700) for _ in range(64)] for _ in range(64)]
        self.assertLess(harness.score(smooth, 4095)["horizontal"], 0.2)
        self.assertGreater(harness.score(noise, 4095)["horizontal"], 0.9)
        self.assertEqual(harness.score([[-1, 5000, 1, 2]], 4095)["out_of_range"], 0.5)
        self.assertIsNone(harness.score([[7] * 8] * 4, 4095)["horizontal"])


if __name__ == "__main__":
    unittest.main()
