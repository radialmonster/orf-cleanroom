"""Check clamp, wrap, reset and nominal checkerboard bookkeeping."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import horizontal_predictor_control as audit


class TestHorizontalPredictorControl(unittest.TestCase):
    def test_clamp_and_wrap_differ_at_endpoints(self):
        rows = [[-3, 8, -3, 8]]
        a = audit.evaluate(rows, 4094, 1)
        b = audit.evaluate(rows, 4094, 1, wrap=True)
        self.assertEqual(a["full"][1]["4095"], 2)
        self.assertEqual(a["later"][1]["mean"], 4095)
        self.assertEqual(b["full"][1]["4095"], 0)
        self.assertEqual(b["later"][1]["mean"], 14)

    def test_rows_reset_and_checkerboard_class_alternates(self):
        a = audit.evaluate([[-1, 2, -3, 4], [-1, 2, -3, 4]], 0, 1)
        self.assertEqual(a["later"][0]["mean"], 0)
        self.assertEqual(a["later"][1]["mean"], 6)
        self.assertEqual([lane["mean"] for lane in a["later_checkerboard"]], [3, 3])

    def test_median_gradient_uses_row_two_steps_above(self):
        rows = [[3, 0], [0, 90], [4, 0]]
        left = audit.evaluate(rows, 0, 1)
        median_gradient = audit.evaluate(rows, 0, 1, predictor=audit.predict_median_gradient)
        self.assertEqual(left["full"][0]["mean"], 7 / 3)
        self.assertEqual(median_gradient["full"][0]["mean"], 10 / 3)
        self.assertEqual(left["full"][1], median_gradient["full"][1])
        self.assertEqual(median_gradient["later_checkerboard_quantiles"][0],
                         {"p05": 90, "p50": 90, "p95": 90})


if __name__ == "__main__":
    unittest.main()
