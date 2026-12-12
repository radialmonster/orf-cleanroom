"""Synthetic independent word construction for the controlled grammar probe."""
import itertools
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bit_depth_grammar_probe as p


class Grammars(unittest.TestCase):
    def test_constructed_words_and_every_truncation(self):
        for k, raw in p.GRAMMARS:
            words = ['1' + '1' * k, '0001' + '0' * k,
                     '0' * 12 + '0' * raw, '0' * 12 + '1' * raw]
            bits = ''.join(words)
            ends = list(itertools.accumulate(map(len, words)))
            for cut in range(len(bits) + 1):
                result = p.scan(bits[:cut], 0, k, raw)
                complete = sum(end <= cut for end in ends)
                self.assertEqual(result['words'], complete)
                self.assertEqual(result['consumed_through_bit'], ends[complete - 1] if complete else 0)
                self.assertEqual(result['escapes_below_strict_floor'], int(complete >= 3))
                self.assertEqual(result['first_strict_floor_violation'],
                                 {'word_index': 2, 'payload_bit': ends[1]} if complete >= 3 else None)

    def test_floor_boundary_is_inclusive(self):
        for k, raw in p.GRAMMARS:
            threshold = 12 * (1 << k)
            words = ['0' * 12 + format(v, '0%db' % raw) for v in (threshold - 1, threshold)]
            result = p.scan(''.join(words), 0, k, raw)
            self.assertEqual(result['escapes'], 2)
            self.assertEqual(result['escapes_below_strict_floor'], 1)

    def test_equal_length_different_interpretations(self):
        # Eight bits can be q=2,k=5 or q=1,k=6 depending on the bits;
        # equal aggregate cost alone does not choose a camera grammar.
        a = p.scan('00100000', 0, 5, 12)
        b = p.scan('01000000', 0, 6, 14)
        self.assertEqual(a['words'], 1)
        self.assertEqual(b['words'], 1)
        self.assertEqual(a['consumed_through_bit'], b['consumed_through_bit'])

    def test_literal_start_and_full_budget_use_distinct_scopes(self):
        payload = b'\0' * 5 + b'\x01' + b'\xff' * 32
        result = p.probe(payload, 8, 8, 12, [7, 7])
        self.assertEqual(result['marker_bits'], 48)
        self.assertEqual(result['parsed_prefix_bits'], 96)
        for r in result['hypotheses']:
            self.assertEqual(r['stored_minimum_budget_bits'], 304 - 48 - 64 * (r['k'] + 1))
            self.assertEqual(r['active_minimum_budget_bits'], 304 - 48 - 49 * (r['k'] + 1))
        with self.assertRaisesRegex(ValueError, 'no_initial_one'):
            p.probe(b'\0' * 8, 1, 1, 8)

    def test_explicit_grammar_pairs_replace_defaults(self):
        payload = b'\x80' + b'\0' * 6
        result = p.probe(payload, 1, 1, len(payload), grammars=[(6, 20), (6, 8)])
        hypotheses = result['hypotheses']
        self.assertEqual([r['escape_raw_bits'] for r in hypotheses], [20, 8])
        self.assertEqual([r['words'] for r in hypotheses], [1, 2])
        self.assertEqual([r['residual_bits'] for r in hypotheses], [23, 15])

    def test_full_payload_size_is_not_prefix_size(self):
        payload = b'\x80' + b'\xff' * 31
        small = p.probe(payload, 5, 5, 8)
        wider = p.probe(payload, 5, 5, 16)
        self.assertEqual(small['payload_bits'], wider['payload_bits'])
        self.assertLess(small['hypotheses'][0]['words'], wider['hypotheses'][0]['words'])
        self.assertEqual(small['hypotheses'][0]['stored_minimum_budget_bits'],
                         wider['hypotheses'][0]['stored_minimum_budget_bits'])


if __name__ == '__main__':
    unittest.main()
