"""Synthetic matched-window and candidate-summary checks."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_head_value_probe import paired_windows, summarize


class MotifHeadValueProbe(unittest.TestCase):
    def test_all_three_windows_are_paired(self):
        bits = "10000000" * 6 + "100000" * 80
        windows = paired_windows(bits, 0)
        self.assertEqual(windows, {key: [-4] * 6 for key in
                                   ("forced_head", "ordinary_head", "later_control")})
        self.assertIsNone(paired_windows(bits[:49], 0))
        self.assertIsNone(paired_windows("10000000" * 6 + "0" * 24 + "100000" * 80, 0))

    def test_signed_aggregate_and_large_value_threshold(self):
        self.assertEqual(summarize({-8: 2, 0: 1, 7: 1, 8: 3}),
                         {"count": 7, "sum": 15, "sum_squares": 369, "abs_at_least_eight": 5})


if __name__ == "__main__":
    unittest.main()
