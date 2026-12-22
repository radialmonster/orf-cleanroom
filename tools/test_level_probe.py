#!/usr/bin/env python3
"""Synthetic tests for tools/level_probe.py (no sample files)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import level_probe as probe  # noqa: E402


class LevelProbeTest(unittest.TestCase):
    def test_spike_is_clipped_and_tail_is_not(self):
        base = {v: 1000 for v in range(200, 4000)}
        self.assertTrue(probe.summarize({**base, 4095: 5000})["clipped"])
        self.assertFalse(probe.summarize({**base, 4095: 1})["clipped"])

    def test_packed16_step(self):
        s = probe.summarize({16 * 100: 50, 16 * 4095: 50}, 16)
        self.assertEqual((s["p0.01"], s["max"], s["clipped"]), (100, 4095, True))


if __name__ == "__main__":
    unittest.main()
