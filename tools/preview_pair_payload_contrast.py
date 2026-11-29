#!/usr/bin/env python3
"""Candidate same-scene pair payload feature contrast probe (#295).

Compares frozen compressed bitstream features within candidate pairs (from
numeric preview screening or companion ORF/ORI pairs) to evaluate whether
numerically matched captures reduce scene/mode confounding.

Computes pairwise contrasts in bits per reported sample (bpp), candidate q0
proportion, q>=17 tag rate, suffix bit balance, and candidate token lag
autocorrelation. Evaluates EXIF metadata agreement (exposure, aperture, ISO,
focal length) to separate shared-setting effects from scene identity.

Standard library only (Python 3.8+). Emits aggregate JSON only.

Usage:
    python -I -B tools/preview_pair_payload_contrast.py --sample ID_A HASH_A FILE_A
        --sample ID_B HASH_B FILE_B [--tokens N]
    python -I -B tools/preview_pair_payload_contrast.py --self-test
"""
import argparse
import hashlib
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jpeg_dc  # noqa: E402
import orf_tokens  # noqa: E402
from preview_pair_sensitivity import read_exif, rational_equal  # noqa: E402
from strip_start_audit import independent_strips  # noqa: E402

DEFAULT_TOKENS = 500000


def paired_pearson(a, b):
    """Pearson correlation of paired observations, undefined without variance."""
    if len(a) != len(b) or len(a) < 2:
        return None
    ma, mb = math.fsum(a) / len(a), math.fsum(b) / len(b)
    ca, cb = [x - ma for x in a], [y - mb for y in b]
    den = math.sqrt(math.fsum(x*x for x in ca) * math.fsum(y*y for y in cb))
    return max(-1.0, min(1.0, math.fsum(x*y for x, y in zip(ca, cb)) / den)) if den else None


def calculate_autocorr(series, lag):
    """Correlate the two overlapping slices, using their own sample means."""
    return paired_pearson(series[:-lag], series[lag:]) if 0 < lag < len(series) else None


def extract_payload_features(data, max_tokens=DEFAULT_TOKENS):
    """Extract frozen bitstream features from raw ORF/ORI container."""
    geometry, payload = independent_strips(data)
    w, h = geometry["width"], geometry["height"]
    qs, ss, _, bits_used = orf_tokens.parse(payload, max_tokens, 0)
    n = len(qs)
    if not n:
        raise ValueError("no tokens extracted from payload")

    reported_samples = w * h
    bpp = (len(payload) * 8.0) / reported_samples if reported_samples else 0.0

    q0_count = sum(1 for q in qs if q == 0)
    esc_count = sum(1 for q in qs if q >= orf_tokens.ESC_Q)

    b4_count = sum(1 for s in ss if (s >> 4) & 1)
    b2_count = sum(1 for s in ss if (s >> 2) & 1)

    # Token integer value representation (q capped at 17, combined with suffix)
    token_vals = [(min(q, 17) << 5) | (s & 31) for q, s in zip(qs, ss)]
    lag1 = calculate_autocorr(token_vals, 1)
    lag2 = calculate_autocorr(token_vals, 2)

    return {
        "width": w,
        "height": h,
        "reported_samples": reported_samples,
        "payload_bytes": len(payload),
        "bpp": bpp,
        "tokens_parsed": n,
        "bits_used": bits_used,
        "payload_bit_span": [0, bits_used],
        "strip_count": geometry["strip_count"],
        "fraction_denominator": n,
        "q0_fraction": q0_count / n,
        "q_ge_17_fraction": esc_count / n,
        "suffix_b4_fraction": b4_count / n,
        "suffix_b2_fraction": b2_count / n,
        "token_autocorr_lag1": lag1,
        "token_autocorr_lag2": lag2,
    }


def preview_sampling(jpeg, width, height):
    """Read the baseline frame's component sampling before the first scan."""
    if jpeg[:2] != b"\xff\xd8":
        return None
    i = 2
    while i < len(jpeg) and jpeg[i] == 0xff:
        while i < len(jpeg) and jpeg[i] == 0xff:
            i += 1
        if i + 3 > len(jpeg):
            return None
        marker = jpeg[i]
        i += 1
        length = int.from_bytes(jpeg[i:i + 2], "big")
        if length < 2 or i + length > len(jpeg) or marker in (0xd9, 0xda):
            return None
        if marker == 0xc0:
            seg = jpeg[i + 2:i + length]
            if (len(seg) < 9 or seg[0] != 8
                    or int.from_bytes(seg[1:3], "big") != height
                    or int.from_bytes(seg[3:5], "big") != width
                    or len(seg) != 6 + 3 * seg[5]):
                return None
            sampling = tuple((seg[j], seg[j+1] >> 4, seg[j+1] & 15)
                             for j in range(6, len(seg), 3))
            if (len({c[0] for c in sampling}) != len(sampling)
                    or any(not (1 <= h <= 4 and 1 <= v <= 4) for _, h, v in sampling)):
                return None
            if len(sampling) == 1:
                return ((sampling[0][0], 1, 1),)
            if sampling[0][1:] != (max(c[1] for c in sampling), max(c[2] for c in sampling)):
                return None
            return sampling
        i += length
    return None


def compute_preview_correlation(data_a, data_b):
    """Correlate compatible first-component DC grids (undefined if unusable)."""
    try:
        a, b = jpeg_dc.find_preview(data_a), jpeg_dc.find_preview(data_b)
        if not a or not b or a[3:] != b[3:]:
            return None
        _, oa, la, w, h = a
        _, ob, lb, _, _ = b
        ja, jb = data_a[oa:oa+la], data_b[ob:ob+lb]
        sa, sb = preview_sampling(ja, w, h), preview_sampling(jb, w, h)
        if sa is None or sa != sb:
            return None
        wa, ha, ca = jpeg_dc.decode(ja, 0)
        wb, hb, cb = jpeg_dc.decode(jb, 0)
        expected = ((w + 7) // 8, (h + 7) // 8)
        if (wa, ha) != expected or (wb, hb) != expected or len(ca) != wa*ha or len(cb) != wb*hb:
            return None
        return paired_pearson(ca, cb)
    except (ValueError, IndexError, KeyError, StopIteration, ZeroDivisionError):
        return None


def known_equal(a, b):
    return a == b if a not in (None, "") and b not in (None, "") else None


def all_known_equal(values):
    return False if False in values else None if None in values else True


def evaluate_pair_contrast(feat_a, feat_b, exif_a, exif_b, preview_r=None):
    """Compute scalar contrasts and distinguish agreement, mismatch and unknown."""
    checks = {k: known_equal(exif_a.get(k), exif_b.get(k))
              for k in ("model", "iso", "datetime")}
    checks["geometry"] = (feat_a["width"], feat_a["height"]) == (feat_b["width"], feat_b["height"])
    for k in ("exposure", "fnumber", "focal"):
        checks[k] = rational_equal(exif_a.get(k), exif_b.get(k))

    d_bpp = abs(feat_a["bpp"] - feat_b["bpp"])
    d_q0 = abs(feat_a["q0_fraction"] - feat_b["q0_fraction"])
    d_esc = abs(feat_a["q_ge_17_fraction"] - feat_b["q_ge_17_fraction"])
    d_b4 = abs(feat_a["suffix_b4_fraction"] - feat_b["suffix_b4_fraction"])
    d_b2 = abs(feat_a["suffix_b2_fraction"] - feat_b["suffix_b2_fraction"])

    lag1_diff = abs(feat_a["token_autocorr_lag1"] - feat_b["token_autocorr_lag1"]) \
        if feat_a["token_autocorr_lag1"] is not None and feat_b["token_autocorr_lag1"] is not None else None
    lag2_diff = abs(feat_a["token_autocorr_lag2"] - feat_b["token_autocorr_lag2"]) \
        if feat_a["token_autocorr_lag2"] is not None and feat_b["token_autocorr_lag2"] is not None else None

    # Composite feature distance (normalized L2 over dimensionless fractions)
    diffs = [d_q0, d_esc, d_b4, d_b2]
    if lag1_diff is not None:
        diffs.append(lag1_diff)
    if lag2_diff is not None:
        diffs.append(lag2_diff)
    composite_dist = math.sqrt(sum(d * d for d in diffs)) if len(diffs) == 6 else None

    return {
        "metadata_agreement": {
            "all_matched": all_known_equal(list(checks.values())),
            "mismatches": [k for k, v in checks.items() if v is False],
            "unknown": [k for k, v in checks.items() if v is None],
            "shared_exposure_settings": all_known_equal(
                [checks[k] for k in ("iso", "exposure", "fnumber", "focal")]),
        },
        "preview_correlation": preview_r,
        "feature_differences": {
            "delta_bpp": d_bpp,
            "delta_q0_fraction": d_q0,
            "delta_q_ge_17_fraction": d_esc,
            "delta_suffix_b4_fraction": d_b4,
            "delta_suffix_b2_fraction": d_b2,
            "delta_token_autocorr_lag1": lag1_diff,
            "delta_token_autocorr_lag2": lag2_diff,
            "composite_fractional_distance": composite_dist,
        },
    }


def self_test():
    """Synthetic unit tests for pair feature extraction and contrast calculation."""
    # 1. Autocorrelation check on constant and alternating sequences
    assert calculate_autocorr([5] * 10, 1) is None
    alt = [1, -1] * 50
    assert abs(calculate_autocorr(alt, 1) - (-1.0)) < 1e-10
    assert abs(calculate_autocorr(alt, 2) - 1.0) < 1e-10

    # 2. Contrast evaluation between two synthetic feature sets
    fa = {
        "width": 5220, "height": 3912, "reported_samples": 5220 * 3912,
        "payload_bytes": 15000000, "bpp": 5.87, "tokens_parsed": 100000,
        "bits_used": 800000, "q0_fraction": 0.40, "q_ge_17_fraction": 0.01,
        "suffix_b4_fraction": 0.50, "suffix_b2_fraction": 0.48,
        "token_autocorr_lag1": 0.35, "token_autocorr_lag2": 0.20,
    }
    # fb is very close (same scene with minor noise)
    fb = dict(fa, payload_bytes=15050000, bpp=5.89, q0_fraction=0.405, q_ge_17_fraction=0.011,
              suffix_b4_fraction=0.502, token_autocorr_lag1=0.348)

    exif = {"datetime": "synthetic time", "model": "OM-1", "iso": 200, "exposure": (1, 100), "fnumber": (28, 10), "focal": (25, 1)}
    contrast = evaluate_pair_contrast(fa, fb, exif, exif, preview_r=0.999)
    assert contrast["metadata_agreement"]["all_matched"]
    assert contrast["feature_differences"]["delta_bpp"] < 0.05
    assert contrast["feature_differences"]["composite_fractional_distance"] < 0.02

    # fc is unrelated (completely different scene statistics)
    fc = dict(fa, payload_bytes=22000000, bpp=8.62, q0_fraction=0.15, q_ge_17_fraction=0.08,
              suffix_b4_fraction=0.62, token_autocorr_lag1=0.05)
    unrelated_contrast = evaluate_pair_contrast(fa, fc, exif, exif, preview_r=0.45)
    assert unrelated_contrast["feature_differences"]["delta_bpp"] > 2.0
    assert unrelated_contrast["feature_differences"]["composite_fractional_distance"] > 0.20

    print("self-test ok: pair payload contrast and metadata checks verified.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", nargs=3, action="append", metavar=("ID", "SHA256", "PATH"),
                        help="verified public identity and local path; pass twice")
    parser.add_argument("--tokens", type=int, default=DEFAULT_TOKENS, help="tokens to parse per file")
    parser.add_argument("--self-test", action="store_true", help="run self-test and exit")
    args = parser.parse_args(argv)

    if args.self_test:
        self_test()
        return 0

    samples = args.sample or []
    if (len(samples) != 2 or args.tokens <= 0
            or any(not re.fullmatch(r"[A-Za-z0-9_.-]+", sid)
                   or not re.fullmatch(r"[0-9A-Fa-f]{64}", sha)
                   for sid, sha, _ in samples)):
        parser.error("use two --sample ID SHA256 PATH entries and a positive token limit")

    def read(sample):
        sid, sha, path = sample
        with open(path, "rb") as f:
            data = f.read()
        actual = hashlib.sha256(data).hexdigest()
        if actual != sha.lower():
            raise ValueError("sha256_mismatch")
        return {"id": sid, "sha256": actual}, data

    try:
        identity_a, data_a = read(samples[0])
        identity_b, data_b = read(samples[1])
        exif_a, exif_b = read_exif(data_a), read_exif(data_b)
        feat_a = extract_payload_features(data_a, max_tokens=args.tokens)
        feat_b = extract_payload_features(data_b, max_tokens=args.tokens)
    except (OSError, ValueError, TypeError, IndexError, KeyError) as exc:
        print(json.dumps({"status": "unknown", "reason": (
            "sha256_mismatch" if str(exc) == "sha256_mismatch" else type(exc).__name__)}))
        return 1

    prev_r = compute_preview_correlation(data_a, data_b)
    report = {
        "status": "ok",
        "method": "preview_pair_payload_contrast",
        "pair": {"a": identity_a, "b": identity_b},
        "features_a": feat_a,
        "features_b": feat_b,
        "contrast": evaluate_pair_contrast(feat_a, feat_b, exif_a, exif_b, preview_r=prev_r),
        "limits": "Descriptive pair comparison using literal candidate tokens. Preview correlation "
                  "and shared tags do not establish identical sensor readout or scene identity.",
    }
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
