"""Measure candidate predictor-state differences after literal-head rejoin.

Use the shared early-rejoining motif cohort and adjacent-suffix candidate values.
Accumulate each ordinal parity from zero, as a hypothetical unwrapped same-color
left predictor. Compare the two head readings after 40 and 80 outputs on common
support. Optionally test two fixed predictors with a common candidate reference
from two motif edges earlier. The report contains aggregates only.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS
from motif_head_value_probe import (
    CONTROL_ORDINAL, assemble_window, ordinary_suffixes, paired_suffix_windows,
    shared_early_receivers,
)
from motif_receiver_chains import earliest_longest_chain, independent_strips, startup_zeros


CUTOFFS = (40, 80)
PANELS = ("forced_head", "ordinary_head", "later_control", "forced_minus_ordinary")


def parity_sums(values, limit):
    return tuple(sum(values[parity:limit:2]) for parity in (0, 1))


def accumulate(windows, stats, counts):
    values = {name: assemble_window(suffixes, suffixes) for name, suffixes in windows.items()}
    deltas = []
    for cutoff in CUTOFFS:
        sums = {name: parity_sums(seq, cutoff) for name, seq in values.items()}
        deltas.append(tuple(a - b for a, b in zip(sums["forced_head"], sums["ordinary_head"])))
        sums["forced_minus_ordinary"] = deltas[-1]
        counts[f"both_equal_at_{cutoff}"] += deltas[-1] == (0, 0)
        for name, totals in sums.items():
            for histogram, total in zip(stats[cutoff][name], totals):
                histogram[total] += 1
    counts["paired_delta_unchanged"] += deltas[0] == deltas[1]
    counts["candidate_values_equal_after_40"] += values["forced_head"][40:] == values["ordinary_head"][40:]


def summary(histogram):
    return {
        "count": sum(histogram.values()),
        "sum": sum(value * count for value, count in histogram.items()),
        "sum_absolute": sum(abs(value) * count for value, count in histogram.items()),
        "sum_squares": sum(value * value * count for value, count in histogram.items()),
        "zero": histogram[0],
    }


def predict_left(left, up, up_left):
    return left


def predict_floor_mean(left, up, up_left):
    return (left + up) // 2


def predict_median_gradient(left, up, up_left):
    return sorted((left, up, left + up - up_left))[1]


REFERENCE_PREDICTORS = {
    "left": predict_left,
    "floor_mean": predict_floor_mean,
    "median_gradient": predict_median_gradient,
}


def rollout(values, reference, predictor):
    states = []
    left = [0, 0]
    for index, residual in enumerate(values):
        parity = index % 2
        prior = reference[index - 2] if index >= 2 else 0
        state = residual + predictor(left[parity], reference[index], prior)
        left[parity] = state
        states.append(state)
    return states


def reference_predictor_summary(bits, edges):
    chain = earliest_longest_chain(edges)
    limit = max(CUTOFFS)
    counts = Counter()
    fields = ("both_parities_equal", "sum_absolute_even", "sum_absolute_odd")
    stats = {name: {cutoff: dict.fromkeys(fields, 0) for cutoff in CUTOFFS}
             for name in REFERENCE_PREDICTORS}
    for index in range(2, len(chain) - 1):
        reference_suffixes = ordinary_suffixes(bits, chain[index - 2], limit + 1)
        windows = paired_suffix_windows(bits, chain[index], limit)
        counts["candidate_pairs"] += 1
        if windows is None or len(reference_suffixes) != limit + 1 or None in reference_suffixes:
            continue
        counts["complete_paired_windows"] += 1
        prior_values = assemble_window(reference_suffixes, reference_suffixes)
        reference = rollout(prior_values, [0] * limit, predict_left)
        forced = assemble_window(windows["forced_head"], windows["forced_head"])
        ordinary = assemble_window(windows["ordinary_head"], windows["ordinary_head"])
        for name, predictor in REFERENCE_PREDICTORS.items():
            forced_states = rollout(forced, reference, predictor)
            ordinary_states = rollout(ordinary, reference, predictor)
            for cutoff in CUTOFFS:
                even = forced_states[cutoff - 2] - ordinary_states[cutoff - 2]
                odd = forced_states[cutoff - 1] - ordinary_states[cutoff - 1]
                cutoff_stats = stats[name][cutoff]
                cutoff_stats["both_parities_equal"] += (even, odd) == (0, 0)
                cutoff_stats["sum_absolute_even"] += abs(even)
                cutoff_stats["sum_absolute_odd"] += abs(odd)
    return {
        "shared_chain_edges": max(0, len(chain) - 1),
        "candidate_pairs": counts["candidate_pairs"],
        "complete_paired_windows": counts["complete_paired_windows"],
        "predictors": stats,
    }


def measure(payload, width, origin, reference_predictors=False):
    bits = "".join(OCTETS[byte] for byte in payload)
    eligible, edges = shared_early_receivers(payload, width, origin, bits)
    counts = Counter()
    stats = {cutoff: {name: (Counter(), Counter()) for name in PANELS} for cutoff in CUTOFFS}
    shared_edges = {}
    for source, receiver in edges:
        if reference_predictors:
            shared_edges[source] = receiver
        counts["shared_early_receivers"] += 1
        windows = paired_suffix_windows(bits, source, CUTOFFS[-1])
        if windows is None:
            continue
        counts["complete_paired_windows"] += 1
        accumulate(windows, stats, counts)
    report = {
        "eligible_sources": eligible,
        "control_ordinal": CONTROL_ORDINAL,
        "shared_early_receivers": counts["shared_early_receivers"],
        "complete_paired_windows": counts["complete_paired_windows"],
        "paired_delta_unchanged": counts["paired_delta_unchanged"],
        "candidate_values_equal_after_40": counts["candidate_values_equal_after_40"],
        "cutoffs": {
            cutoff: {
                "both_parities_equal": counts[f"both_equal_at_{cutoff}"],
                "states": {name: [summary(histogram) for histogram in pair]
                           for name, pair in states.items()},
            } for cutoff, states in stats.items()
        },
    }


    if reference_predictors:
        report["reference_predictors"] = reference_predictor_summary(bits, shared_edges)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", action="append", nargs=2, required=True, metavar=("NAME", "FILE"))
    parser.add_argument("--reference-predictors", action="store_true",
                        help="also test fixed predictors with a common reference from two edges earlier")
    args = parser.parse_args()
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, path in args.sample:
        record = records.get(name)
        if record is None or record["licence"] != "CC0":
            parser.error("sample must be present in the public CC0 provenance")
        raw = Path(path).read_bytes()
        digest = sha256(raw).hexdigest()
        if record["sha256"] != digest:
            raise ValueError("public sample SHA-256 mismatch")
        geometry, payload = independent_strips(raw)
        width, zeros = geometry["width"], startup_zeros(payload)
        if width <= CONTROL_ORDINAL + CUTOFFS[-1] or zeros not in (39, 47):
            raise ValueError("unexpected width or literal marker")
        result = measure(payload, width, zeros + 1, reference_predictors=args.reference_predictors)
        print(json.dumps({"sample": name, "sha256": digest, "width": width, **result},
                         sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
