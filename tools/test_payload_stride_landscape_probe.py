#!/usr/bin/env python3
"""Unit tests for payload_stride_landscape_probe.py (#296)."""
import array
import collections
import hashlib
import io
import json
from contextlib import redirect_stdout
from unittest.mock import patch
import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import payload_stride_landscape_probe as P
from test_strip_start_audit import fixture


class TestPayloadStrideLandscapeProbe(unittest.TestCase):
    def test_self_test_runs(self):
        P.self_test()

    def test_constant_tokens_zero_elevation(self):
        q_const = array.array("B", [3] * 1000)
        scores = P.compute_stride_scores_for_band(q_const, s_min=50, s_max=60, head=10, min_rows=5)
        for s, entry in scores.items():
            self.assertEqual(entry["elevation"], 0.0)
            self.assertEqual(entry["z"], 0.0)

    def test_find_band_winner_boundary(self):
        scores = {
            50: {"z": 10.5, "elevation": 2.0, "rows": 20},
            51: {"z": 5.0, "elevation": 1.0, "rows": 20},
            52: {"z": 2.0, "elevation": 0.5, "rows": 20},
        }
        res = P.find_band_winner(scores, s_min=50, s_max=52)
        self.assertEqual(res["best_stride"], 50)
        self.assertTrue(res["range_boundary"])

        scores_mid = {
            50: {"z": 2.0, "elevation": 0.5, "rows": 20},
            51: {"z": 10.5, "elevation": 2.0, "rows": 20},
            52: {"z": 3.0, "elevation": 0.6, "rows": 20},
        }
        res_mid = P.find_band_winner(scores_mid, s_min=50, s_max=52)
        self.assertEqual(res_mid["best_stride"], 51)
        self.assertFalse(res_mid["range_boundary"])

    def test_shuffle_token_blocks_multiset(self):
        rng = random.Random(999)
        tokens = array.array("B", [random.randint(0, 15) for _ in range(500)])
        shuffled = P.shuffle_token_blocks(tokens, block_size=64, rng=rng)
        self.assertEqual(collections.Counter(tokens), collections.Counter(shuffled))
        self.assertNotEqual(tokens.tolist(), shuffled.tolist())

    def test_invalid_parameters_raise(self):
        with self.assertRaises(ValueError):
            P.analyze_landscape(b"\x00" * 100, nominal_w=0)
        with self.assertRaises(ValueError):
            P.analyze_landscape(b"\x00" * 100, nominal_w=50, s_min=60, s_max=50)


    def test_holdout_is_not_used_for_prediction(self):
        winners = [10, 11, 12, 16]
        grids = [{i: {"z": 10 if i == win else 0} for i in range(10, 17)}
                 for win in winners]
        no_holdout = P.held_out_prediction(grids[:1], winners[:1])
        self.assertEqual(no_holdout["status"], "no_holdout")
        self.assertIsNone(P.held_out_prediction(grids[:2], winners[:2])["linear_drift"])
        report = P.held_out_prediction(grids, winners)
        self.assertEqual(report["fixed"], {"predicted_stride": 10, "absolute_error_tokens": 6})
        self.assertEqual(report["linear_drift"],
                         {"predicted_stride": 13.0, "absolute_error_tokens": 3.0})
        changed = P.held_out_prediction(grids[:3] + [grids[0]], [10, 11, 12, 10])
        self.assertEqual(changed["linear_drift"]["predicted_stride"], 13.0)

    def test_file_cli_uses_declared_width_and_strip_sequence(self):
        data, payload, _ = fixture(split=True, zeros=47)
        data = bytearray(data)
        # Known 30-byte payload: 40 complete q=0 words across a real strip boundary.
        payload = bytes([0xff]) * len(payload)
        data[512:524] = payload[:12]
        data[640:640 + len(payload) - 12] = payload[12:]
        sha = hashlib.sha256(data).hexdigest()
        args = ["synthetic", "--sha256", sha, "--head", "1", "--delta-s", "0",
                "--band-tokens", "40", "--max-bands", "1", "--null-replicates", "0"]
        out = io.StringIO()
        with patch.object(P, "open", return_value=io.BytesIO(data), create=True), redirect_stdout(out):
            self.assertEqual(P.main(args), 0)
        r = json.loads(out.getvalue())
        self.assertEqual((r["nominal_width"], r["strip_count"]), (4, 2))
        self.assertEqual(r["total_bits_read"], 240)
        self.assertEqual(r["bits_left_after_parse"], len(payload) * 8 - 240)
        self.assertEqual(r["held_out_prediction"]["status"], "no_holdout")
        self.assertIsNone(r["bands"][0]["phase_zero_null_max_z_median"])


if __name__ == "__main__":
    unittest.main()
