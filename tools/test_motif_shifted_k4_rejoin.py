"""Synthetic tests of missed clock sites and exact count recovery."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_shifted_k4_rejoin import trace


class ShiftedClock(unittest.TestCase):
    def test_every_shifted_start(self):
        result = trace("010000" * 6, 6, 0)
        self.assertEqual((result["residual"], result["word_surplus"]), (0, 0))
        self.assertEqual((result["sites"], result["ones"]), (6, 6))
        self.assertEqual(result["matched"], {"0": 6})
        self.assertEqual(result["quotients"], {1: 6})
        self.assertFalse(result["rejoins"])

    def test_short_then_long_word_rejoins_at_equal_count(self):
        result = trace("110000" + "010000" * 5, 6, 0)
        self.assertEqual((result["residual"], result["word_surplus"]), (0, 0))
        self.assertEqual((result["sites"], result["ones"]), (6, 6))
        self.assertEqual(result["matched"], {"0": 4, "1": 1})
        self.assertEqual(result["quotients"], {0: 1, 1: 4, 2: 1})
        self.assertEqual(result["rejoins"], {(2, 0): 1})
        self.assertEqual(result["two_step_lengths"], {(5, 7): 1})


if __name__ == "__main__":
    unittest.main()
