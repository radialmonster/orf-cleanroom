"""Stored-order and floor-boundary controls for #1118's literal arithmetic."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import level_tag_relation as p


def entry(values):
    return (3, 4, b'', tuple(values))


class Tests(unittest.TestCase):
    def test_floor_remainders_and_order(self):
        a = entry([10, 20, 30, 40])
        b = entry([40, 81, 122, 163])
        result = p.compare(a, b)
        self.assertEqual(result['floor_matches'], 4)
        self.assertEqual(result['remainders'], [0, 1, 2, 3])
        self.assertEqual(p.compare(a, entry([81, 40, 163, 122]))['floor_matches'], 0)

    def test_floor_is_not_exact_scaling_or_rounding(self):
        result = p.compare(entry([254]*4), entry([1019]*4))
        self.assertEqual(result['floor_matches'], 4)
        self.assertEqual(result['remainders'], [3]*4)
        self.assertEqual(p.compare(entry([255]*4), entry([1019]*4))['floor_matches'], 0)


if __name__ == '__main__':
    unittest.main()
