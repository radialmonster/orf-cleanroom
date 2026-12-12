"""Synthetic checks for two separated and two contiguous extra bits."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_two_bit_steps import parse, single_cut_possible


class PhaseSteps(unittest.TestCase):
    def test_two_separated_bits(self):
        normal = "100000"
        extended = "0100000"
        body = normal + extended + normal * 2 + extended + normal
        self.assertEqual(parse(body), (0, 6, [(1, 7), (4, 7)]))
        self.assertFalse(single_cut_possible(body))

    def test_two_contiguous_bits(self):
        normal = "100000"
        body = normal * 2 + "00100000" + normal * 2
        self.assertEqual(parse(body), (0, 5, [(2, 8)]))
        self.assertTrue(single_cut_possible(body))


if __name__ == "__main__":
    unittest.main()
