"""Controls for the shifted k4 endpoint and word-count gate."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_width_contrast import exact_shifted_k4


class ShiftedK4(unittest.TestCase):
    def test_two_six_bit_words(self):
        self.assertTrue(exact_shifted_k4("010000010000", 2))
        self.assertFalse(exact_shifted_k4("010000010000", 1))
        self.assertFalse(exact_shifted_k4("010000010000", 3))

    def test_bounded_cap_and_truncation(self):
        self.assertTrue(exact_shifted_k4("0" * 24, 1))
        self.assertFalse(exact_shifted_k4("0" * 23, 1))
        self.assertFalse(exact_shifted_k4("01000001000", 2))


if __name__ == "__main__":
    unittest.main()
