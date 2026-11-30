#!/usr/bin/env python3
"""Unit and regression tests for preview_pair_payload_contrast.py."""
import contextlib
import io
import hashlib
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import preview_pair_payload_contrast as probe
from test_strip_start_audit import fixture
from test_jpeg_dc import sof0


class TestPreviewPairPayloadContrast(unittest.TestCase):
    def test_calculate_autocorr(self):
        self.assertIsNone(probe.calculate_autocorr([], 1))
        self.assertIsNone(probe.calculate_autocorr([1.0], 1))
        self.assertIsNone(probe.calculate_autocorr([5.0] * 10, 1))
        self.assertIsNone(probe.calculate_autocorr([0, 1, 2], 2))
        self.assertAlmostEqual(probe.calculate_autocorr([0, 1, 2, 3], 2), 1.0)
        alt = [1.0, -1.0] * 20
        self.assertAlmostEqual(probe.calculate_autocorr(alt, 1), -1.0, places=10)
        self.assertAlmostEqual(probe.calculate_autocorr(alt, 2), 1.0, places=10)

    def test_metadata_agreement_and_mismatch(self):
        exif_base = {
            "datetime": "synthetic time",
            "model": "OM-1",
            "iso": 200,
            "exposure": (1, 100),
            "fnumber": (28, 10),
            "focal": (25, 1),
        }
        feat = {
            "width": 5220, "height": 3912, "reported_samples": 5220 * 3912,
            "payload_bytes": 10000000, "bpp": 3.91, "tokens_parsed": 10000,
            "bits_used": 10000, "q0_fraction": 0.5, "q_ge_17_fraction": 0.01,
            "suffix_b4_fraction": 0.5, "suffix_b2_fraction": 0.5,
            "token_autocorr_lag1": 0.2, "token_autocorr_lag2": 0.1,
        }

        # Matched metadata
        res = probe.evaluate_pair_contrast(feat, feat, exif_base, exif_base)
        self.assertTrue(res["metadata_agreement"]["all_matched"])
        self.assertTrue(res["metadata_agreement"]["shared_exposure_settings"])
        self.assertEqual(res["feature_differences"]["delta_bpp"], 0.0)

        # Mismatched model
        res_m = probe.evaluate_pair_contrast(feat, feat, exif_base, dict(exif_base, model="OM-5"))
        self.assertFalse(res_m["metadata_agreement"]["all_matched"])
        self.assertIn("model", res_m["metadata_agreement"]["mismatches"])
        self.assertTrue(res_m["metadata_agreement"]["shared_exposure_settings"])

        # Mismatched ISO
        res_iso = probe.evaluate_pair_contrast(feat, feat, exif_base, dict(exif_base, iso=400))
        self.assertFalse(res_iso["metadata_agreement"]["all_matched"])
        self.assertFalse(res_iso["metadata_agreement"]["shared_exposure_settings"])
        self.assertIn("iso", res_iso["metadata_agreement"]["mismatches"])

        time = probe.evaluate_pair_contrast(feat, feat, exif_base,
                                            dict(exif_base, datetime="different time"))
        self.assertEqual(time["metadata_agreement"]["mismatches"], ["datetime"])
        self.assertTrue(time["metadata_agreement"]["shared_exposure_settings"])

    def test_composite_distance_calculation(self):
        fa = {
            "width": 100, "height": 100, "reported_samples": 10000,
            "payload_bytes": 1000, "bpp": 0.8, "tokens_parsed": 1000,
            "bits_used": 8000, "q0_fraction": 0.5, "q_ge_17_fraction": 0.0,
            "suffix_b4_fraction": 0.5, "suffix_b2_fraction": 0.5,
            "token_autocorr_lag1": 0.0, "token_autocorr_lag2": 0.0,
        }
        fb = dict(fa, q0_fraction=0.8, q_ge_17_fraction=0.4)
        exif = {"model": "A"}
        res = probe.evaluate_pair_contrast(fa, fb, exif, exif)
        # d_q0 = 0.3, d_esc = 0.4, others = 0 => composite distance = sqrt(0.09 + 0.16) = 0.5
        self.assertAlmostEqual(res["feature_differences"]["composite_fractional_distance"], 0.5, places=10)

    def test_cli_self_test(self):
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["probe", "--self-test"]), contextlib.redirect_stdout(out):
            ret = probe.main()
        self.assertEqual(ret, 0)
        self.assertIn("self-test ok", out.getvalue())


    def test_preview_geometry_sampling_and_constants(self):
        a = b"\xff\xd8" + sof0(16, 8)
        b = b"\xff\xd8" + sof0(15, 8)
        subsampled = a.replace(bytes([1, 0x22, 0, 2, 0x11, 1]),
                               bytes([1, 0x11, 0, 2, 0x22, 1]))
        def correlation(left, right, dims, grids):
            previews = [(w*h, 0, len(data), w, h)
                        for data, (w, h) in zip((left, right), dims)]
            with mock.patch.object(probe.jpeg_dc, "find_preview", side_effect=previews), \
                    mock.patch.object(probe.jpeg_dc, "decode", side_effect=grids):
                return probe.compute_preview_correlation(left, right)
        equal = [(16, 8)] * 2
        self.assertIsNone(correlation(a, b, [(16, 8), (15, 8)], []))
        self.assertIsNone(correlation(a, subsampled, equal, []))
        self.assertIsNone(correlation(a, a, equal, [(2, 1, [1, 1]), (2, 1, [2, 3])]))
        self.assertEqual(correlation(a, a, equal, [(2, 1, [1, 2]), (2, 1, [2, 1])]), -1)

    def test_file_cli_uses_declared_strips_and_explicit_identities(self):
        data, payload, _ = fixture(split=True)
        digest = hashlib.sha256(data).hexdigest()
        args = ["--sample", "100", digest, "a", "--sample", "101", digest, "b",
                "--tokens", "1"]
        out = io.StringIO()
        with mock.patch.object(probe, "open", side_effect=lambda *a: io.BytesIO(data), create=True), \
                contextlib.redirect_stdout(out):
            self.assertEqual(probe.main(args), 0)
        r = json.loads(out.getvalue())
        self.assertEqual(r["pair"]["a"], {"id": "100", "sha256": digest})
        f = r["features_a"]
        self.assertEqual((f["strip_count"], f["payload_bytes"]), (2, len(payload)))
        self.assertEqual(f["payload_bit_span"], [0, 53])
        self.assertEqual((f["fraction_denominator"], f["q_ge_17_fraction"]), (1, 1.0))
        m = r["contrast"]["metadata_agreement"]
        self.assertIsNone(m["all_matched"])
        self.assertIsNone(m["shared_exposure_settings"])
        self.assertIn("iso", m["unknown"])
        self.assertIn("datetime", m["unknown"])
        self.assertNotIn("model", m["mismatches"])

        args[6] = "0" * 64
        out = io.StringIO()
        with mock.patch.object(probe, "open", side_effect=lambda *a: io.BytesIO(data), create=True), \
                contextlib.redirect_stdout(out):
            self.assertEqual(probe.main(args), 1)
        self.assertEqual(json.loads(out.getvalue()), {"status": "unknown", "reason": "sha256_mismatch"})


if __name__ == "__main__":
    unittest.main()
