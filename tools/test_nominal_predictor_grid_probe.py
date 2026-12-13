"""Synthetic checks for nominal block reconstruction and its controls."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nominal_predictor_grid_probe import (
    MODELS, predict_ceil_mean, predict_floor_mean, predict_left, predict_unrounded_mean,
    reconstruct, rotate_rows, summarize,
)


class NominalPredictorGridProbe(unittest.TestCase):
    def test_independent_two_index_boundaries(self):
        residuals = [[0, 0, 3, 0], [0, 2, 0, 0], [2, 0, 0, 0]]
        self.assertEqual(reconstruct(residuals, predict_left),
                         [[0, 0, 3, 0], [0, 2, 0, 2], [2, 0, 2, 0]])
        self.assertEqual(reconstruct(residuals, predict_floor_mean)[2], [2, 0, 2, 0])
        self.assertEqual(reconstruct(residuals, predict_ceil_mean)[2], [2, 0, 3, 0])
        self.assertEqual(reconstruct(residuals, predict_unrounded_mean)[2], [2, 0, 2.5, 0])

    def test_control_preserves_each_row_parity_distribution(self):
        original = [list(range(64)), list(range(100, 164))]
        control = rotate_rows(original)
        self.assertNotEqual(original, control)
        for source, target in zip(original, control):
            for parity in (0, 1):
                self.assertEqual(sorted(source[parity::2]), sorted(target[parity::2]))

    def test_zero_control_is_constant_and_has_undefined_correlation(self):
        block = [[0] * 64 for _ in range(32)]
        for model in MODELS.values():
            result = summarize(reconstruct(block, model))
            self.assertEqual(result["vertical_mean_drift"], 0)
            self.assertEqual(result["range"], 0)
            self.assertIsNone(result["horizontal_lag_2"])
            self.assertIsNone(result["vertical_lag_2"])


if __name__ == "__main__":
    unittest.main()
