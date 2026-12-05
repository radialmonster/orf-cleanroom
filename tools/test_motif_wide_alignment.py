"""Independent bit-cursor and literal-window controls for wide motif counts."""
from collections import Counter
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motif_wide_alignment as p


def packed(bits):
    bits += '0' * (-len(bits) % 8)
    return bytes(int(bits[i:i+8], 2) for i in range(0, len(bits), 8))


class Tests(unittest.TestCase):
    def test_wide_word_columns(self):
        for col in (0, 2, 23, 24, 27):
            row = '100000' * col + '10000000' * 6 + '100000' * (40-col-6)
            result = p.classify(packed('1' + row * 4), 40, 4, 3)
            kind = 'early' if col < 24 else 'late'
            self.assertEqual(result['body'][kind + '_blocks'], 2)
            self.assertEqual(result['body']['any_motif_blocks'], 2)

    def test_off_word_start(self):
        bits = '1' + '1' * 480 + '1' + '10000000' * 6 + '1' * 1000
        result = p.classify(packed(bits), 40, 4, 3)
        self.assertGreater(result['body']['off_word_matches'], 0)

    def test_independent_cursor_and_all_bit_windows(self):
        rng = random.Random(72)
        for trial in range(12):
            bits = '1' + ''.join(rng.choice('01') for _ in range(3200))
            at = 600 + trial * 5
            bits = bits[:at] + '10010101' * 6 + bits[at+48:]
            payload = packed(bits)
            bits = ''.join(format(b, '08b') for b in payload)
            records = []
            p.classify(payload, 40, 8, 4, records)
            pos = 1
            for record in records:
                starts = {}
                begin = pos
                for col in range(40):
                    starts[pos] = col
                    q = 0
                    while q < 12 and bits[pos+q] == '0':
                        q += 1
                    pos += 24 if q == 12 else q + 6
                counts = [0, 0, 0]
                for m in range(begin, pos):
                    if all(bits[m+8*i:m+8*i+3] == '100' for i in range(6)) and m+48 <= len(bits):
                        counts[2 if m not in starts else int(starts[m] >= 24)] += 1
                self.assertEqual(record[1:], [begin, pos] + counts)

    def test_local_histograms_and_startup_preserved(self):
        data = b'\0' * 4 + b'\1' + bytes(range(256)) * 600
        shuffled = p.shuffle(data, 40)
        self.assertEqual(shuffled[:5], data[:5])
        self.assertEqual(len(shuffled), len(data))
        self.assertEqual(shuffled, p.shuffle(data, 40))
        for a in range(5, len(data), p.CHUNK):
            self.assertEqual(Counter(shuffled[a:a+p.CHUNK]), Counter(data[a:a+p.CHUNK]))


if __name__ == '__main__':
    unittest.main()
