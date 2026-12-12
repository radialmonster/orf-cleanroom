"""Synthetic controls for fixed candidate predictor-state accumulation."""
from collections import Counter
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_head_predictor_probe import (
    CUTOFFS, PANELS, accumulate, parity_sums, predict_floor_mean, predict_left, rollout,
)


class MotifHeadPredictorProbe(unittest.TestCase):
    def test_parities_accumulate_independently(self):
        self.assertEqual(parity_sums([2, -5, 3, -1, 7, 4], 4), (5, -6))

    def test_shared_reference_can_change_persistence(self):
        first = [8, -8] + [0] * 10
        second = [0] * 12
        reference = [0] * 12
        self.assertEqual(rollout(first, reference, predict_left)[-2:], [8, -8])
        self.assertEqual(rollout(first, reference, predict_floor_mean)[-2:], [0, -1])
        self.assertEqual(rollout(second, reference, predict_floor_mean)[-2:], [0, 0])

    def test_same_tail_preserves_the_state_difference(self):
        windows = {"forced_head": [1] + [0] * 80,
                   "ordinary_head": [0] * 81,
                   "later_control": [0] * 81}
        stats = {cutoff: {name: (Counter(), Counter()) for name in PANELS} for cutoff in CUTOFFS}
        counts = Counter()
        accumulate(windows, stats, counts)
        self.assertEqual(stats[40]["forced_minus_ordinary"], (Counter({1: 1}), Counter({0: 1})))
        self.assertEqual(stats[80]["forced_minus_ordinary"], stats[40]["forced_minus_ordinary"])
        self.assertEqual(counts["paired_delta_unchanged"], 1)
        self.assertEqual(counts["candidate_values_equal_after_40"], 1)
        self.assertEqual(counts["both_equal_at_80"], 0)


if __name__ == "__main__":
    unittest.main()
