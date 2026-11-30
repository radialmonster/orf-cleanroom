#!/usr/bin/env python3
"""Unit tests for payload_perturbation_resync.py (#300)."""
import os
import hashlib
import io
import json
from contextlib import redirect_stdout
from unittest.mock import patch
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import payload_perturbation_resync as P
from test_strip_start_audit import fixture


class TestPayloadPerturbationResync(unittest.TestCase):
    def test_self_test_runs(self):
        P.self_test()

    def test_forward_coord(self):
        self.assertEqual(P.forward_coord(100, 50, "flip"), 100)
        self.assertEqual(P.forward_coord(100, 50, "insert"), 101)
        self.assertEqual(P.forward_coord(100, 50, "delete"), 99)
        with self.assertRaises(ValueError):
            P.forward_coord(50, 50, "flip")

    def test_perturb_bits(self):
        bits = "00101100"
        self.assertEqual(P.perturb_bits(bits, 2, "flip"), "00001100")
        self.assertEqual(P.perturb_bits(bits, 2, "delete"), "0001100")
        self.assertEqual(P.perturb_bits(bits, 2, "insert"), "000101100")

    def test_parse_tokens_fixed5(self):
        bits = "0000100010"
        tokens, tail = P.parse_tokens(bits, grammar="fixed5")
        self.assertEqual(len(tokens), 2)
        self.assertEqual(tokens[0], (0, 5, 0, 1, False))
        self.assertEqual(tokens[1], (5, 10, 0, 2, False))
        self.assertEqual(tail, 0)

    def test_parse_tokens_rice5(self):
        # q=0: '1' + 5 bits '00011' -> value 3
        # q=2: '001' + 5 bits '00001' -> value (2<<5) | 1 = 65
        bits = "100011" + "00100001"
        tokens, tail = P.parse_tokens(bits, grammar="orf_rice5")
        self.assertEqual(len(tokens), 2)
        self.assertEqual(tokens[0], (0, 6, 0, 3, False))
        self.assertEqual(tokens[1], (6, 14, 2, 65, False))
        self.assertEqual(tail, 0)


    def test_escape_label_does_not_skip(self):
        bits = "0" * 17 + "100001" + "100010"
        tokens, tail = P.parse_tokens(bits)
        self.assertEqual([(t[0], t[1], t[4]) for t in tokens],
                         [(0, 23, True), (23, 29, False)])
        self.assertEqual(tail, 0)

    def test_skips_and_censoring_are_distinct(self):
        r = P.run_benchmark("1" * 80, grammars=("fixed5",),
                            operations=("insert",), anchors=(-1, 0, 48, 80))
        self.assertEqual(r["total_trials"], 1)
        self.assertTrue(r["trials"][0]["right_censored"])
        self.assertEqual([a["anchor"] for a in r["skipped_anchors"]], [-1, 48, 80])
        self.assertNotIn("value_mismatches", r["trials"][0])

    def test_file_cli_joins_declared_strips_and_checks_digest(self):
        data, payload, _ = fixture(split=True)
        expected = P.run_benchmark(P.bytes_to_bits(payload)[:130], anchors=(64,))
        digest = hashlib.sha256(data).hexdigest()
        args = ["synthetic", "--max-bits", "130", "--anchors", "64", "--sha256"]
        for sha, code in ((digest, 0), ("0" * 64, 1)):
            out = io.StringIO()
            with patch.object(P, "open", return_value=io.BytesIO(data), create=True), redirect_stdout(out):
                self.assertEqual(P.main(args + [sha]), code)
            result = json.loads(out.getvalue())
            if code:
                self.assertEqual(result, {"status": "unknown", "reason": "sha256_mismatch"})
            else:
                self.assertEqual(result["trials"], expected["trials"])
                self.assertEqual(result["payload_bit_span"], [0, 130])
                self.assertEqual(result["strip_count"], 2)


if __name__ == "__main__":
    unittest.main()
