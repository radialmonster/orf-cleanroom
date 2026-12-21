"""Known-count planted contracts, ambiguity and independent slow-reader checks."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_head_file_contract import measure, scan
from motif_interior_probe import motif_positions


def encode(words):
    return "".join("0" * q + (format(value, "012b") if q == 12 else "1" + format(value, "05b"))
                   for q, value in words)


def pack(bits):
    bits += "0" * (-len(bits) % 8)
    return bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))


def slow_count(bits, origin, sites, literal):
    at, units, heads, target = origin, 0, 0, None
    while at < len(bits):
        motif = at + 48 <= len(bits) and all(bits[at + 8*i:at + 8*i + 3] == "100" for i in range(6))
        if literal and motif:
            for _ in range(6):
                at += 8
                units += 1
                if units == sites:
                    target = at
            heads += 1
            continue
        q = 0
        while q < 12 and at + q < len(bits) and bits[at + q] == "0":
            q += 1
        if q < 12 and at + q == len(bits):
            break
        end = at + (24 if q == 12 else q + 6)
        if end > len(bits):
            break
        at = end
        units += 1
        if units == sites:
            target = at
    return units, heads, target, at


class MotifHeadFileContractTests(unittest.TestCase):
    def test_known_count_distinguishes_both_planted_generators(self):
        # Same wire bytes: sixteen ordinary words or six literals + seven words.
        ordinary = [(0,0),(2,0),(2,0),(2,0),(1,16),(0,4),(0,0),
                    (11,0),(4,8),(0,1),(0,0),(11,0),(4,8),(0,1),(0,0),(0,0)]
        literals = "".join(format(x, "08b") for x in (128,128,128,129,132,144))
        literal_tail = [(12,2050),(0,2),(3,16),(12,2050),(0,2),(3,16),(1,0)]
        self.assertEqual(encode(ordinary), literals + encode(literal_tail))
        payload = pack("0" * 39 + "1" + encode(ordinary))
        a = measure(payload, 40, len(ordinary))
        self.assertTrue(a["ordinary"]["count_and_byte_fill_compatible"])
        self.assertFalse(a["literal_priority"]["count_and_byte_fill_compatible"])
        b = measure(payload, 40, 6 + len(literal_tail))
        self.assertFalse(b["ordinary"]["count_and_byte_fill_compatible"])
        self.assertTrue(b["literal_priority"]["count_and_byte_fill_compatible"])

    def test_equal_count_control_remains_ambiguous(self):
        payload = pack("0" * 39 + "1" + "10000000" * 6 + encode([(0,0)]))
        result = measure(payload, 40, 7)
        self.assertTrue(result["ordinary"]["count_and_byte_fill_compatible"])
        self.assertTrue(result["literal_priority"]["count_and_byte_fill_compatible"])

    def test_priority_consumes_overlapping_heads_once(self):
        result = measure(bytes([128]) * 7, 0, 7)
        self.assertEqual(result["literal_starts_available"], 2)
        self.assertEqual(result["literal_priority"]["literal_heads_selected"], 1)

    def test_fast_and_slow_readers_agree_across_N_and_motif_boundaries(self):
        bits = encode([(0,0)] * 70) + "10000000" * 7 + encode([(12,5),(11,31),(0,1)] * 30)
        payload = pack(bits)
        bits = "".join(format(b, "08b") for b in payload)
        positions = motif_positions(payload, 0, len(bits))
        for literal in (False, True):
            for sites in (1, 6, 63, 64, 65, 70, 71, 76, 80, 100, 300):
                result = scan(bits, 0, sites, positions, literal)
                plain = scan(bits, 0, sites, positions, literal, fast=False)
                self.assertEqual(result, plain)
                self.assertEqual((result["complete_units"], result["literal_heads_selected"],
                                  result["end_after_N"], result["last_complete_endpoint"]),
                                 slow_count(bits, 0, sites, literal))

    def test_target_inside_literal_group_is_a_field_boundary(self):
        bits = "10000000" * 6
        for sites in range(1, 7):
            self.assertEqual(scan(bits, 0, sites, [0], True)["end_after_N"], sites * 8)

    def test_incomplete_escape_is_not_an_output(self):
        result = scan("0" * 23, 0, 1)
        self.assertEqual(result["complete_units"], 0)
        self.assertEqual(result["residual_bits"], 23)
        self.assertIsNone(result["bits_after_N"])
        self.assertFalse(result["count_and_byte_fill_compatible"])


if __name__ == "__main__":
    unittest.main()
