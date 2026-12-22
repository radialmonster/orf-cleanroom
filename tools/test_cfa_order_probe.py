#!/usr/bin/env python3
"""Synthetic tests for tools/cfa_order_probe.py (no sample files)."""
import os
import random
import struct
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cfa_order_probe as probe  # noqa: E402


def mosaic(pattern, seed=5, w=64, h=64):
    """Noisy flat scene with red 200, green 500, blue 300."""
    rng = random.Random(seed)
    level = (200, 500, 300)
    return [[level[pattern[(y % 2) * 2 + x % 2]] + rng.randrange(-5, 6) for x in range(w)] for y in range(h)]


def pairs(rows):
    return [(rows[y], rows[y + 1]) for y in range(0, len(rows), 2)]


def tiff(pattern, order):
    e = "<" if order == b"II" else ">"
    exif_at = 8 + 2 + 12 + 4
    value_at = exif_at + 2 + 12 + 4
    return (order + struct.pack(e + "HI", 42, 8)
            + struct.pack(e + "HHHII", 1, 0x8769, 4, 1, exif_at) + b"\0" * 4
            + struct.pack(e + "HHHII", 1, 0xA302, 7, 8, value_at) + b"\0" * 4
            + struct.pack(e + "HH", 2, 2) + bytes(pattern))


class CfaOrderTest(unittest.TestCase):
    def test_declaration_both_byte_orders(self):
        for order in (b"II", b"MM"):
            self.assertEqual(probe.declared_pattern(tiff([0, 1, 1, 2], order)), [0, 1, 1, 2])

    def test_every_bayer_pattern_matches_and_swap_mismatches(self):
        for pattern in ([0, 1, 1, 2], [1, 0, 2, 1], [1, 2, 0, 1], [2, 1, 1, 0]):
            rows = mosaic(pattern)
            green = probe.green_diagonal(pattern)
            self.assertEqual(probe.judge(probe.diagonal_ratio(pairs(rows)), green), "match")
            swapped = [[r[x ^ 1] for x in range(len(r))] for r in rows]
            self.assertEqual(probe.judge(probe.diagonal_ratio(pairs(swapped)), green), "mismatch")

    def test_colourless_frame_is_undecided(self):
        rng = random.Random(1)
        rows = [[rng.randrange(400, 420) for _ in range(200)] for _ in range(200)]
        self.assertEqual(probe.judge(probe.diagonal_ratio(pairs(rows)), "main"), "undecided")

    def test_decision_rule(self):
        units = [("packed-12", "match")] * 10
        self.assertEqual(probe.decide(units + [("packed-16", "match")]), "keep emitted order")
        self.assertEqual(probe.decide(units[:9] + [("packed-16", "match")]), "no change")
        self.assertEqual(probe.decide(units + [("packed-12", "mismatch"), ("packed-16", "match")]), "no change")
        self.assertTrue(probe.decide(units + [("packed-16", "mismatch")]).startswith("test invalid"))


if __name__ == "__main__":
    unittest.main()
