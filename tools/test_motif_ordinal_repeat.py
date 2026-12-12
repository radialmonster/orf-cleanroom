"""Small exact-walk and circular overlap controls."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_ordinal_repeat import compare, complete_events


class OrdinalRepeat(unittest.TestCase):
    def test_exact_count_and_endpoint(self):
        self.assertEqual(complete_events("100000" + "0100000", 2), {1: 7})
        self.assertIsNone(complete_events("100000" + "0100", 2))
        self.assertIsNone(complete_events("100000" * 3, 2))

    def test_matching_lengths_and_even_rotation(self):
        a = {0: {10: 7, 14: 8}, 2: {5: 7}, 4: {}}
        b = {0: {10: 8, 12: 7}, 2: {5: 7}, 4: {14: 8}}
        result = compare(a, b, 6)
        self.assertEqual(result["joint_exact"], 3)
        self.assertEqual(result["matching_ordinals"], 2)
        self.assertEqual(result["matching_ordinals_and_lengths"], 1)
        self.assertEqual(result["maximum_rotated_matches"], 1)
        self.assertEqual(result["ordinal_offset_matches"][2], 1)
        self.assertEqual(result["ordinal_offset_matches"][-2], 1)


if __name__ == "__main__":
    unittest.main()
