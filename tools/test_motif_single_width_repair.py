"""Synthetic agreement with directly bounded walks."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_single_width_repair import repairs


class SingleWidthRepair(unittest.TestCase):
    def test_last_ordinary_word_widening(self):
        self.assertEqual(repairs("1000001000001", 2), (2, 12, 6, [(6, 6, 0)]))

    def test_first_ordinary_word_shortening(self):
        self.assertEqual(repairs("10000100000", 2), (1, 6, 0, [(0, 4, 0)]))

    def test_no_override_on_cap(self):
        self.assertEqual(repairs("0" * 25, 1), (1, 24, 0, []))


if __name__ == "__main__":
    unittest.main()
