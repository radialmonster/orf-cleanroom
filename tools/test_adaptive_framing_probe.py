#!/usr/bin/env python3
"""Synthetic, in-memory checks for adaptive_framing_probe.py."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adaptive_framing_probe import measure


def pack(bits):
    bits += "1" * (-len(bits) % 8)
    return int(bits, 2).to_bytes(len(bits) // 8, "big")


def encode(rows, zeros=39):
    """Derive widths from the last three original inputs, without parser state."""
    parts = ["0" * zeros + "1" + "0" * 16]
    for row in rows:
        for i, value in enumerate(row):
            prior = row[max(i % 2, i - 6):i:2]
            if len(prior) == 3 and max(prior) <= 16:
                k = max(2, prior[-1].bit_length())
            else:
                k = max(4, (prior[-1] // 4).bit_length()) if prior else 4
            q, r = divmod(value, 2 ** k)
            parts.append(format(i % 8, "03b"))
            if q >= 12:
                parts.append("0" * 12 + format(q, "0%db" % (15 - k)))
            else:
                parts.append("0" * q)
            parts.append("1" + format(r, "0%db" % k))
    return "".join(parts)


class FramingTests(unittest.TestCase):
    def test_reset_boundary_values_and_long_forms(self):
        row = [0] * 40 + [16, 17, 16, 0, 3, 1, 0, 2, 1024, 1023, 1, 0] + [2] * 35
        for zeros in (39, 47):
            bits = encode([row, row], zeros)
            payload = pack(bits)
            result = measure(payload, len(row), 2)
            self.assertEqual(result, measure(payload, len(row), 2, fast=False))
            self.assertEqual(result["status"], "pass")
            self.assertEqual(result["escapes"], 4)
            self.assertEqual(result["over_ten_bits"], 2)
            self.assertEqual(result["end"], len(bits))
            self.assertEqual(result["words"], len(row) * 2)
            self.assertNotEqual(measure(payload[:-1], len(row), 2)["status"], "pass")

    def test_long_form_delimiter_and_minimum(self):
        head = "0" * 39 + "1" + "0" * 16 + "101" + "0" * 12
        for q, marker, expected in ((12, "0", "missing_marker"),
                                    (11, "1", "short_quotient_in_long_form"),
                                    (12, "1", "pass")):
            data = pack(head + format(q, "011b") + marker + "0000")
            self.assertEqual(measure(data, 1, 1)["status"], expected)

    def test_fill_and_stored_count(self):
        bits = encode([[0] * 7])
        self.assertEqual(measure(pack(bits), 7, 1)["remaining"], 2)
        self.assertEqual(measure(pack(bits + "0"), 7, 1)["status"], "bad_fill")
        self.assertEqual(measure(pack(bits) + b"\xff", 7, 1)["status"], "bad_fill")
        self.assertNotEqual(measure(pack(bits), 8, 1)["status"], "pass")


if __name__ == "__main__":
    unittest.main()
