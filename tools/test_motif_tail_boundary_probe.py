"""Generated controls for candidate-tail endpoint accounting."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motif_tail_boundary_probe as p


class Tails(unittest.TestCase):
    def test_terminal_ones_spans_octets(self):
        for n in range(65):
            bits = "0" * (72 - n) + "1" * n
            payload = int(bits, 2).to_bytes(9, "big")
            self.assertEqual(p.terminal_ones(payload), n)
        self.assertEqual(p.terminal_ones(b"\xff\xff"), 16)
        self.assertEqual(p.terminal_ones(b""), 0)

    def test_both_ends_fixed_and_word_counts_differ(self):
        # The tail starts at bit 2. One six-bit k5 word precedes eight ones.
        r = p.tails(bytes([0b00100000, 0xff]), 2)
        self.assertEqual(r["terminal_ones"], 8)
        clipped = r["before_terminal_ones"]["readings"]
        self.assertTrue(clipped["capped_k5"]["endpoint"])
        self.assertEqual(clipped["capped_k5"]["words"], 1)
        self.assertEqual(clipped["capped_k4"]["reason"], "stop_overrun")
        full = r["strip_end"]["readings"]["literal_k5"]
        self.assertEqual((full["words"], full["unconsumed_bits"]), (2, 2))

    def test_capped_escape_and_literal_stop_differ(self):
        scores = p.parse_interval(bytes(3), 0, 24)["readings"]
        self.assertEqual(scores["capped_k5"]["escapes"], 1)
        self.assertTrue(scores["capped_k5"]["endpoint"])
        self.assertEqual(scores["literal_k5"]["unconsumed_bits"], 24)

    def test_empty_or_unchanged_cut_is_not_scored(self):
        self.assertIsNone(p.tails(b"\xff", 3)["before_terminal_ones"])
        self.assertIsNone(p.tails(b"\x10", 4)["before_terminal_ones"])
        self.assertIsNone(p.tails(b"\xff", 8)["strip_end"])


if __name__ == "__main__":
    unittest.main()
