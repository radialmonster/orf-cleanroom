"""Known-boundary controls for the frozen previous-value contract."""
import os
import sys
import unittest

sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import previous_value_contract as p


class Tests(unittest.TestCase):
    def test_explicit_state_rise_fall_and_escape(self):
        # k=5: q2+00000 -> 64; k=6: q0+000000 -> 0;
        # k=5: capped 4095; k=11: q0+eleven zeros -> 0.
        bits = p.MARKER+'00100000'+'1000000'+'0'*12+'1'*12+'1'+'0'*11
        r, ledger = p.scan(p.pack(bits),4,nbits=len(bits),collect=True)
        self.assertEqual(ledger,[(40,48,64,5),(48,55,0,6),
                                 (55,79,4095,5),(79,91,0,11)])
        self.assertEqual(r['status'],'strict_pass')
        self.assertEqual((r['ordinary_words'],r['capped_words']),(3,1))
        self.assertEqual(r['escape_below_patent_minimum'],0)
        self.assertEqual(p.reference(bits,4),ledger)

    def test_permissive_escape_flag_and_exact_tail_ones(self):
        bits = p.MARKER+'0'*24
        r,_ = p.scan(p.pack(bits),1)
        self.assertEqual(r['status'],'strict_pass')
        self.assertEqual(r['escape_below_patent_minimum'],1)
        for extra in range(16):
            tail = ('10110010'*2)[:extra]
            bits = p.MARKER+'100000'+tail
            r,_ = p.scan(p.pack(bits),1,nbits=len(bits))
            self.assertEqual(r['complete_endpoint'],46)
            self.assertEqual(r['unread_bits'],len(tail))
            self.assertEqual(r['unread_ones'],tail.count('1'))
            self.assertEqual(r['status'],'contradiction_tail' if tail else 'strict_pass')

    def test_first_incomplete_word_keeps_complete_endpoint(self):
        for suffix,stage in [('000','unary'),('1'+'0'*3,'suffix'),
                             ('0'*12+'0'*11,'escape')]:
            bits = p.MARKER+suffix
            r,ledger = p.scan(p.pack(bits),1,nbits=len(bits),collect=True)
            self.assertEqual(ledger,[])
            self.assertEqual(r['complete_endpoint'],40)
            self.assertEqual(r['first_truncation']['stage'],stage)
            self.assertEqual(r['first_truncation']['word_start'],40)
            self.assertEqual(r['first_truncation']['examined_position'],len(bits))

    def test_generator_truth_and_deliberately_wrong_reading(self):
        results = p.synthetic()
        self.assertEqual(results['status'],'synthetic_checks_passed')
        rows = {r['fixture']:r for r in results['fixtures']}
        self.assertTrue(rows['equivalent_small']['fixed_matches_truth'])
        self.assertFalse(rows['alternating']['fixed_matches_truth'])
        self.assertTrue(all(r['adaptive_matches_truth'] for r in rows.values()))


if __name__ == '__main__':
    unittest.main()
