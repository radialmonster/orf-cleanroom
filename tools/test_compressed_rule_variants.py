import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compressed_decode  # noqa: E402
from compressed_rule_variants import VARIANTS, compare, predictor, reconstruct  # noqa: E402


class Variants(unittest.TestCase):
    def test_recorded_matches_the_decoder(self):
        words = [[((x * 3 + y) % 8, (x * 7 + y * 5) % 40, False) for x in range(12)] for y in range(6)]
        expected = [list(row) for row in compressed_decode.reconstruct(words)]
        self.assertEqual(reconstruct(words, *VARIANTS['recorded']), expected)
        results = dict(compare(words))
        self.assertEqual(results['recorded']['differs'], 0)

    def test_variants_change_their_own_case(self):
        recorded = predictor()
        self.assertEqual(recorded(10, 20, 10), 20)                        # tie: beyond
        self.assertEqual(predictor(tie_w=False, tie_n=False)(10, 20, 10), 15)
        self.assertEqual((recorded(10, 13, 11), predictor(rounding='up')(10, 13, 11)), (11, 12))
        self.assertEqual((recorded(10, 20, 30), predictor(average_outside=True)(10, 20, 30)), (10, 15))


if __name__ == '__main__':
    unittest.main()
