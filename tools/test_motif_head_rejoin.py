"""Synthetic controls for literal motif head and rejoin accounting."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_head_rejoin import first_equal_end, ordinary_head_end


class MotifHeadRejoin(unittest.TestCase):
    def test_earlier_head_can_have_same_following_word_boundary(self):
        bits = "10000000" * 6 + "100000" * 3
        ordinary = ordinary_head_end(bits, 0)
        self.assertEqual(ordinary, 46)
        self.assertEqual(first_equal_end(bits, ordinary, 48, 32), 1)

    def test_equal_ordinals_exclude_asynchronous_bit_boundary_match(self):
        bits = "100000" * 12
        self.assertIsNone(first_equal_end(bits, 0, 6, 5))
        self.assertIsNone(first_equal_end(bits, len(bits) - 2, len(bits) - 1, 32))


if __name__ == "__main__":
    unittest.main()
