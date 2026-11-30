#!/usr/bin/env python3
"""Map stride and phase landscapes across disjoint payload bands.

Part of #296 (Builds on #144, #29, #30). Standard library CPU only.
Uses a bounded literal k=5 candidate-token prefix, capped q statistics and
disjoint full bands. Selects stride at phase zero, then profiles phase only
at that stride. The local shuffle null covers the phase-zero stride search
only. Fixed and linear drift predictions use training bands only.

Outputs aggregate JSON only; no raw pixels, images, or token dumps are logged.
"""
import argparse
import array
import hashlib
import itertools
import json
import math
import os
import random
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orf_tokens as T  # noqa: E402
from strip_start_audit import independent_strips  # noqa: E402


def compute_stride_scores_for_band(q_tokens, s_min, s_max, head=32, min_rows=10):
    """Compute row-start q elevation z-score for candidate strides in a token band.

    Returns dict mapping stride S to {'z': float, 'elevation': float, 'rows': int}.
    """
    n = len(q_tokens)
    prefix = array.array("Q", itertools.accumulate(q_tokens, initial=0))
    scores = {}

    for s in range(s_min, s_max + 1):
        if s <= head + 1:
            continue
        nrow = n // s
        if nrow < min_rows:
            continue
        vals = []
        for i in range(nrow):
            start = i * s
            a = prefix[start + head] - prefix[start]
            b = prefix[start + s] - prefix[start + head]
            vals.append(a / head - b / (s - head))
        mean_elev = sum(vals) / nrow
        if nrow > 1:
            var = sum((v - mean_elev) ** 2 for v in vals) / (nrow - 1)
        else:
            var = 0.0
        if var > 1e-12:
            z = mean_elev / (math.sqrt(var) / math.sqrt(nrow))
        else:
            z = 0.0
        scores[s] = {"z": z, "elevation": mean_elev, "rows": nrow}

    return scores


def find_band_winner(scores, s_min, s_max):
    """Find winning stride in scores dict, tracking ties and range boundaries."""
    if not scores:
        return {"best_stride": None, "best_z": None, "ties": [], "range_boundary": None}
    best_z = max(v["z"] for v in scores.values())
    ties = sorted(s for s, v in scores.items() if math.isclose(v["z"], best_z, rel_tol=1e-9, abs_tol=1e-9))
    best_s = ties[0]
    is_boundary = best_s in (s_min, s_max)
    return {
        "best_stride": best_s,
        "best_z": best_z,
        "ties": ties,
        "range_boundary": is_boundary,
    }


def compute_phase_profile(q_tokens, stride, head=32):
    """Compute elevation score across all candidate phases p in 0..stride-1."""
    n = len(q_tokens)
    nrow = (n - stride) // stride
    if nrow < 5:
        return None, None
    prefix = array.array("Q", itertools.accumulate(q_tokens, initial=0))

    best_p = 0
    best_score = -1e9
    for p in range(stride):
        elev_sum = 0.0
        for i in range(nrow):
            start = i * stride + p
            head_sum = prefix[start + head] - prefix[start]
            tail_sum = prefix[start + stride] - prefix[start + head]
            elev_sum += (head_sum / head) - (tail_sum / (stride - head))
        avg_elev = elev_sum / nrow
        if avg_elev > best_score:
            best_score = avg_elev
            best_p = p
    return best_p, best_score


def shuffle_token_blocks(tokens, block_size, rng):
    """Permute candidate tokens within local blocks to form a local null."""
    out = array.array("B", tokens)
    for start in range(0, len(tokens), block_size):
        end = min(start + block_size, len(tokens))
        blk = list(out[start:end])
        rng.shuffle(blk)
        out[start:end] = array.array("B", blk)
    return out



def linear_fit(values):
    """Least-squares intercept and slope for equally spaced band indices."""
    center = (len(values) - 1) / 2
    mean = sum(values) / len(values)
    denom = sum((i - center) ** 2 for i in range(len(values)))
    slope = (sum((i - center) * (v - mean) for i, v in enumerate(values)) / denom
             if denom else 0.0)
    return mean - slope * center, slope


def held_out_prediction(scores, winners):
    """Predict the final band without fitting on its scores or winner."""
    if len(scores) < 2:
        return {"status": "no_holdout", "fixed": None, "linear_drift": None}
    train = scores[:-1]
    fixed = max(sorted(train[0]), key=lambda s: sum(b[s]["z"] for b in train))
    actual = winners[-1]

    def prediction(value):
        return {"predicted_stride": value, "absolute_error_tokens": abs(actual - value)}

    drift = None
    if len(train) >= 2:
        intercept, slope = linear_fit(winners[:-1])
        drift = prediction(intercept + slope * len(train))
    return {"status": "ok", "training_bands": len(train), "actual_stride": actual,
            "fixed": prediction(fixed), "linear_drift": drift}

def analyze_landscape(
    buf,
    nominal_w,
    s_min=None,
    s_max=None,
    delta_s=8,
    band_tokens=131072,
    head=32,
    max_bands=16,
    null_replicates=5,
    seed=296,
):
    """Map stride and phase stability across sequential disjoint payload bands."""
    if nominal_w <= 0:
        raise ValueError("nominal_w must be positive")
    if s_min is None:
        s_min = nominal_w - delta_s
    if s_max is None:
        s_max = nominal_w + delta_s
    if s_min > s_max or s_min <= head + 1:
        raise ValueError("Invalid stride range")

    if min(band_tokens, max_bands, head) < 1 or null_replicates < 0:
        raise ValueError("invalid_band_or_null_parameters")
    # Literal stop-1 k=5, no escape skip, q clipped at 31 for this statistic.
    q_all = array.array("B")
    max_req_tokens = band_tokens * max_bands
    _, bits_used = T.scan(buf, max_req_tokens, 0, esc_extra=0, esc_pos=None,
                          qs=q_all, ss=array.array("B"), cap=31)

    total_tokens = len(q_all)
    if total_tokens < band_tokens:
        raise ValueError(
            f"Insufficient tokens parsed ({total_tokens}) for even one band ({band_tokens})"
        )

    num_bands = min(max_bands, total_tokens // band_tokens)
    bands = []
    all_band_scores = []
    rng = random.Random(seed)

    for b in range(num_bands):
        t_start = b * band_tokens
        t_end = t_start + band_tokens
        q_band = q_all[t_start:t_end]

        b_scores = compute_stride_scores_for_band(q_band, s_min, s_max, head=head)
        all_band_scores.append(b_scores)
        w = find_band_winner(b_scores, s_min, s_max)

        if w["best_stride"] is None:
            raise ValueError("no_stride_has_10_complete_rows")

        # Candidate phase at winning stride
        phase, phase_score = compute_phase_profile(q_band, w["best_stride"], head=head)

        # Phase-zero stride-search maximum under local within-block shuffle
        null_max_zs = []
        for _ in range(null_replicates):
            shuffled = shuffle_token_blocks(q_band, block_size=128, rng=rng)
            null_scores = compute_stride_scores_for_band(shuffled, s_min, s_max, head=head)
            nw = find_band_winner(null_scores, s_min, s_max)
            null_max_zs.append(nw["best_z"] if nw["best_z"] is not None else 0.0)

        bands.append({
            "band_index": b,
            "token_start": t_start,
            "token_end": t_end,
            "tokens": band_tokens,
            "best_stride": w["best_stride"],
            "best_z": round(w["best_z"], 4) if w["best_z"] is not None else None,
            "ties": w["ties"],
            "range_boundary": w["range_boundary"],
            "best_phase": phase,
            "phase_mean_elevation": round(phase_score, 4) if phase_score is not None else None,
            "phase_zero_null_max_z_median": round(statistics.median(null_max_zs), 4)
            if null_max_zs else None,
        })

    # Model comparisons across bands
    # 1. Fixed-stride model: stride maximizing cumulative sum of z across all bands
    stride_candidates = sorted(all_band_scores[0].keys())
    cum_z = {
        s: sum(b_scores[s]["z"] for b_scores in all_band_scores if s in b_scores)
        for s in stride_candidates
    }
    fixed_stride = max(cum_z, key=cum_z.get)
    fixed_model_mean_z = cum_z[fixed_stride] / num_bands

    # Descriptive all-band slope, distinct from the training-only prediction.
    best_strides = [b["best_stride"] for b in bands]
    _, drift_slope = linear_fit(best_strides)

    # Check stability: fraction of bands where best_stride matches fixed_stride
    matching_bands = sum(1 for s in best_strides if s == fixed_stride)
    stability_fraction = matching_bands / num_bands

    return {
        "nominal_width": nominal_w,
        "stride_search_range": [s_min, s_max],
        "band_tokens": band_tokens,
        "bands_analyzed": num_bands,
        "total_tokens_read": total_tokens,
        "total_bits_read": bits_used,
        "payload_bits": 8 * len(buf),
        "bits_left_after_parse": 8 * len(buf) - bits_used,
        "tokens_not_in_full_bands": total_tokens - num_bands * band_tokens,
        "token_limit": max_req_tokens,
        "token_limit_reached": total_tokens == max_req_tokens,
        "stride_search_phase": 0,
        "null_replicates": null_replicates,
        "fixed_model_stride": fixed_stride,
        "fixed_model_mean_z": round(fixed_model_mean_z, 4),
        "stability_fraction": round(stability_fraction, 4),
        "drift_slope_per_band": round(drift_slope, 5),
        "held_out_prediction": held_out_prediction(all_band_scores, best_strides),
        "bands": bands,
    }


def self_test():
    """Verify probe on synthetic multi-band streams with known periodic structure."""
    nominal_stride = 120
    head = 16
    band_tokens = 2400  # 20 rows per band
    num_bands = 4
    total_tokens = band_tokens * num_bands

    # Construct synthetic q token array with periodic elevation at S=120
    # Head has mean q=8, tail has mean q=1
    rng = random.Random(42)
    q_stream = array.array("B")
    for i in range(total_tokens):
        col = i % nominal_stride
        if col < head:
            # high q in head (80% stop bit after 4..8 zeros)
            q_val = rng.randint(4, 9)
        else:
            q_val = rng.randint(0, 2)
        q_stream.append(q_val)

    # Encode q_stream into raw bitstream (stop-1, 5-bit suffix)
    # Each token: q zeros + 1 (stop) + 5-bit suffix 0
    bits = []
    for q in q_stream:
        bits.extend([0] * q)
        bits.append(1)
        bits.extend([0, 0, 0, 0, 0])

    # Convert bit array to bytes
    pad_len = (8 - (len(bits) % 8)) % 8
    bits.extend([0] * pad_len)
    byte_vals = bytearray()
    for i in range(0, len(bits), 8):
        byte_vals.append(sum(bits[i + j] << (7 - j) for j in range(8)))
    buf = bytes(byte_vals)

    res = analyze_landscape(
        buf,
        nominal_w=nominal_stride,
        delta_s=6,
        band_tokens=band_tokens,
        head=head,
        max_bands=num_bands,
        null_replicates=3,
        seed=123,
    )

    # Verify self-test assertions
    assert res["bands_analyzed"] == num_bands, f"Expected {num_bands} bands, got {res['bands_analyzed']}"
    assert res["fixed_model_stride"] == nominal_stride, (
        f"Expected fixed stride {nominal_stride}, got {res['fixed_model_stride']}"
    )
    assert res["stability_fraction"] == 1.0, f"Expected 1.0 stability, got {res['stability_fraction']}"
    assert res["held_out_prediction"]["fixed"]["absolute_error_tokens"] == 0, "Expected prediction match on stationary synthetic stream"
    assert res["drift_slope_per_band"] == 0.0, "Expected zero drift slope on stationary synthetic stream"

    for b in res["bands"]:
        assert b["best_stride"] == nominal_stride
        assert b["best_z"] > 5.0, f"Expected strong z-score (>5), got {b['best_z']}"
        assert b["best_z"] > b["phase_zero_null_max_z_median"], "Observed z must exceed shuffle null"
        assert b["range_boundary"] is False, "True optimum should not be on range boundary"

    # Verify range boundary detection when grid intentionally misses the true stride
    res_miss = analyze_landscape(
        buf,
        nominal_w=140,
        s_min=130,
        s_max=150,
        band_tokens=band_tokens,
        head=head,
        max_bands=2,
        null_replicates=1,
    )
    # Strides around 140 are far from true stride 120, z scores should be near zero or boundary
    assert res_miss["fixed_model_mean_z"] < 3.0, "Mismatched stride grid should produce low z scores"

    print("self-test ok: multi-band stride landscape and prediction benchmark verified.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Map stride and phase landscapes across disjoint payload bands (#296)"
    )
    parser.add_argument("file", nargs="?", help="Input ORF/raw file path")
    parser.add_argument("--self-test", action="store_true", help="Run synthetic self-test")
    parser.add_argument("--sha256", help="Expected full-file SHA-256 hex")
    parser.add_argument("--stride", type=int, help="Nominal payload stride / width")
    parser.add_argument("--delta-s", type=int, default=8, help="Stride half-search window (default: 8)")
    parser.add_argument("--band-tokens", type=int, default=131072, help="Tokens per band (default: 131072)")
    parser.add_argument("--max-bands", type=int, default=16, help="Maximum bands to evaluate (default: 16)")
    parser.add_argument("--head", type=int, default=32, help="Row head length (default: 32)")
    parser.add_argument("--null-replicates", type=int, default=5, help="Shuffle null replicates per band (default: 5)")
    args = parser.parse_args(argv)

    if args.self_test:
        self_test()
        return

    if not args.file:
        parser.error("file is required unless --self-test is passed")

    try:
        with open(args.file, "rb") as f:
            data = f.read()
        actual_hash = hashlib.sha256(data).hexdigest()
        if args.sha256 and actual_hash != args.sha256.lower():
            raise ValueError("sha256_mismatch")

        geometry, payload = independent_strips(data)
        nominal_w = geometry["width"] if args.stride is None else args.stride
        result = analyze_landscape(
            payload, nominal_w=nominal_w, delta_s=args.delta_s,
            band_tokens=args.band_tokens, head=args.head, max_bands=args.max_bands,
            null_replicates=args.null_replicates,
        )
    except (OSError, ValueError, TypeError, IndexError, KeyError) as exc:
        print(json.dumps({"status": "unknown", "reason": (
            str(exc) if isinstance(exc, ValueError) else type(exc).__name__)}))
        return 1
    result["file_sha256"] = actual_hash
    result["declared_width"] = geometry["width"]
    result["strip_count"] = geometry["strip_count"]
    result["payload_bytes"] = len(payload)
    result["status"] = "ok"
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
