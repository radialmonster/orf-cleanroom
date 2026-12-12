"""Measure candidate predictor-state differences after literal-head rejoin.

Use the shared early-rejoining motif cohort and adjacent-suffix candidate values.
Accumulate each ordinal parity from zero, as a hypothetical unwrapped same-color
left predictor. Compare the two head readings after 40 and 80 outputs on common
support. The report contains aggregates only.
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
    CONTROL_ORDINAL, assemble_window, paired_suffix_windows, shared_early_sources,
)
from motif_receiver_chains import independent_strips, startup_zeros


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


def measure(payload, width, origin):
    bits = "".join(OCTETS[byte] for byte in payload)
    eligible, sources = shared_early_sources(payload, width, origin, bits)
    counts = Counter()
    stats = {cutoff: {name: (Counter(), Counter()) for name in PANELS} for cutoff in CUTOFFS}
    for source in sources:
        counts["shared_early_receivers"] += 1
        windows = paired_suffix_windows(bits, source, CUTOFFS[-1])
        if windows is None:
            continue
        counts["complete_paired_windows"] += 1
        accumulate(windows, stats, counts)
    return {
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", action="append", nargs=2, required=True, metavar=("NAME", "FILE"))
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
        result = measure(payload, width, zeros + 1)
        print(json.dumps({"sample": name, "sha256": digest, "width": width, **result},
                         sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
