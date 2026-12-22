import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compressed_decode import predict, reconstruct, summary  # noqa: E402


class Predictor(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(predict(10, 20, 30), 10)          # NW beyond both: the far one
        self.assertEqual(predict(10, 20, 5), 20)
        self.assertEqual(predict(100, 165, 132), 265 - 132)  # one distance is 33: plane
        self.assertEqual(predict(100, 164, 132), 132)        # both 32: average, rounded down
        self.assertEqual(predict(101, 104, 102), 102)


class Reconstruction(unittest.TestCase):
    def test_first_value_and_state(self):
        # 63 with low bits 2 is 254; the state then becomes (3 * 63) >> 5 = 5.
        first = (2, 63, False)
        second = (2, 5, False)        # side & 4 clear: t = 5, high = 10
        negative = (6, 5, False)      # t = ~5 = -6, high = -1
        self.assertEqual(list(reconstruct([[first, first, negative, negative]])[0]), [254, 254, 252, 252])
        self.assertEqual(list(reconstruct([[first, first, second, second]])[0]), [254, 254, 296, 296])

    def test_summary(self):
        result = summary(reconstruct([[(0, 1, False)] * 4] * 2))
        self.assertEqual((result['rows'], result['columns'], result['negative']), (2, 4, 0))


if __name__ == '__main__':
    unittest.main()
