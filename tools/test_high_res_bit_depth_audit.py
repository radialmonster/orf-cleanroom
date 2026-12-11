"""Generated controls for controlled High Res metadata/size comparison."""
import os
import sys
import unittest
import hashlib
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import high_res_bit_depth_audit as p


class Tests(unittest.TestCase):
    def test_hash_gate_precedes_measurement(self):
        data = b'original synthetic input'
        records = {hashlib.sha256(data).hexdigest():{}}
        with mock.patch.object(p, 'measure', return_value={'checked':True}) as measure:
            self.assertEqual(p.checked_measure(data, records), {'checked':True})
            measure.assert_called_once_with(data)
            measure.reset_mock()
            with self.assertRaisesRegex(ValueError, 'input_hash_not_in_retained_CC0_records'):
                p.checked_measure(data+b'changed', records)
            measure.assert_not_called()

    def test_literal_prefix_is_not_an_assumed_token(self):
        self.assertEqual(p.literal_zeros(b'\0'*4+b'\x01'), 39)
        self.assertEqual(p.literal_zeros(b'\0'*5+b'\x01'), 47)
        self.assertEqual(p.literal_zeros(b'\x80'), 0)
        self.assertIsNone(p.literal_zeros(b'\0'*8))

    def test_pair_detects_setting_confound_and_same_size_control(self):
        low = {'context':{'iso':200},'active_dimensions':[100,80],
               'payload_bytes':1000,'tags':{'d':12,'other':3}}
        high = {'context':{'iso':200},'active_dimensions':[100,80],
                'payload_bytes':1100,'tags':{'d':14,'other':3}}
        result = p.compare_pair(low, high)
        self.assertTrue(result['same_context'])
        self.assertTrue(result['same_active_dimensions'])
        self.assertEqual(result['payload_change_bytes'], 100)
        self.assertAlmostEqual(result['payload_change_percent'], 10)
        self.assertEqual(result['different_tag_paths'], ['d'])
        self.assertEqual(p.compare_pair(low, low)['payload_change_percent'], 0)
        high['context'] = {'iso':800}
        self.assertFalse(p.compare_pair(low, high)['same_context'])


if __name__ == '__main__':
    unittest.main()
