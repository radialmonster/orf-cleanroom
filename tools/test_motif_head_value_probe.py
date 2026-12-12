"""Synthetic matched-window and candidate-summary checks."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_head_value_probe import assemble_window, paired_suffix_windows, shifted_partners, summarize


class MotifHeadValueProbe(unittest.TestCase):
    def test_all_three_windows_are_paired(self):
        bits = "10000000" * 6 + "100000" * 80
        windows = paired_suffix_windows(bits, 0)
        self.assertEqual({key: assemble_window(w, w) for key, w in windows.items()},
                         {key: [-4] * 6 for key in ("forced_head", "ordinary_head", "later_control")})
        self.assertIsNone(paired_suffix_windows(bits[:49], 0))
        self.assertIsNone(paired_suffix_windows("10000000" * 6 + "0" * 24 + "100000" * 80, 0))

    def test_partner_control_changes_pairing_without_changing_support(self):
        windows = [[5] * 7, [16] * 7]
        controls = shifted_partners(windows)
        self.assertEqual(controls[0]["count"], 12)
        self.assertEqual(controls[1]["count"], 12)
        self.assertEqual(controls[0]["abs_at_least_eight"], 0)
        self.assertEqual(controls[1]["abs_at_least_eight"], 6)
        self.assertEqual(controls[127]["effective_shift"], 1)
        self.assertEqual(shifted_partners([])[1]["count"], 0)

    def test_signed_aggregate_and_large_value_threshold(self):
        self.assertEqual(summarize({-8: 2, 0: 1, 7: 1, 8: 3}),
                         {"count": 7, "sum": 15, "sum_squares": 369, "abs_at_least_eight": 5})


if __name__ == "__main__":
    unittest.main()
