"""Known generated boundaries and tails for the frozen #1130 count."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bit64_count_audit as p


def pack(bits):
    padded = bits + '0' * (-len(bits) % 8)
    return bytes(int(padded[i:i+8], 2) for i in range(0, len(padded), 8))


START = '0' * 39 + '1' + '0' * 12 + '101101001011'
WORDS = ['0' * q + '1' + format(q, '05b') for q in range(12)]
WORDS += ['0' * 24, '0' * 12 + '1' * 12]


class Tests(unittest.TestCase):
    def test_generator_boundaries_every_truncation(self):
        bits = START + ''.join(WORDS)
        ends, cursor = [], 64
        for word in WORDS:
            cursor += len(word)
            ends.append(cursor)
        for cut in range(64, len(bits) + 1):
            data = pack(bits[:cut])
            result = p.scan(data, len(WORDS), cut)
            complete = sum(end <= cut for end in ends)
            endpoint = ends[complete-1] if complete else 64
            self.assertEqual(result['complete_words'], complete)
            self.assertEqual(result['complete_endpoint'], endpoint)
            self.assertEqual(result['terminal_bits'], cut-endpoint)
            self.assertEqual(result['terminal_ones'], bits[endpoint:cut].count('1'))

    def test_mixed_tail_and_count_error_are_separate(self):
        prefix = START + ''.join(WORDS)
        for tail in ('', '1', '10110', '00000', '11111'):
            bits = prefix + tail
            result = p.scan(pack(bits), len(WORDS), len(bits))
            self.assertEqual(result['excess_words'], 0)
            self.assertEqual(result['target_tail_bits'], len(tail))
            self.assertEqual(result['target_tail_ones'], tail.count('1'))
            self.assertFalse(result['extra_complete_word'])
            wrong = p.scan(pack(bits), len(WORDS)-1, len(bits))
            self.assertTrue(wrong['extra_complete_word'])
            self.assertEqual(wrong['excess_words'], 1)
            self.assertEqual(result['bit40_target_endpoint'], wrong['target_endpoint'])

    def test_exact_endpoint_does_not_imply_target_count(self):
        bits = START + ''.join(WORDS)
        result = p.scan(pack(bits), 1, len(bits))
        self.assertEqual(result['terminal_bits'], 0)
        self.assertEqual(result['excess_words'], len(WORDS)-1)
        self.assertEqual(result['bit40_target_endpoint'], 40)

    def test_literal_startup_is_required(self):
        for bits in ('1' * 80, '0' * 39 + '1' + '1' * 40):
            with self.assertRaisesRegex(ValueError, 'unexpected_literal_startup'):
                p.scan(pack(bits), 1)


if __name__ == '__main__':
    unittest.main()
