"""Predict literal motif receivers without using a destination to stop parsing.

Each complete source motif defines the start of a capped-k5 walk. Predict the
next start from a fixed number of words. Score raw motif membership only
afterward. Adjacent nominal tile hits form a directed graph. Compare direct
hits, a one-bit allowance on either side, neighboring prescribed counts,
fixed pitch and a raw-only unique pitch-window control. Optionally compare
byte-phase-preserving endpoint shifts over a common set of eligible sources.
"""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS
from motif_interior_probe import motif_positions
from strip_start_audit import independent_strips, startup_zeros


SHIFT_STEP = 64
SHIFT_SPAN = 1024


@lru_cache(maxsize=None)
def prescribed_counts(width):
    token = r"(?:0{0,11}1[01]{5}|0{12}[01]{12})"
    return re.compile(f"({token}{{{width - 7}}})({token})?({token})?")


def chain_summary(edges, tile):
    incoming = set(edges.values())
    lengths = {}
    for source, receiver in sorted(edges.items(), reverse=True):
        lengths[source] = 1 + lengths.get(receiver, 0)
    longest = max(lengths.values(), default=0)
    starters = [source for source, length in lengths.items() if length == longest]
    return {
        "edges": len(edges),
        "longest_chain": longest,
        "origins_with_at_least_two": sum(n >= 2 for n in lengths.values()),
        "origins_with_at_least_ten": sum(n >= 10 for n in lengths.values()),
        "maximal_runs_with_at_least_ten": sum(n >= 10 for s, n in lengths.items() if s not in incoming),
        "earliest_longest_chain_start_tile": min(map(tile, starters), default=None),
    }


def consecutive_hit(a, b, tile, positions):
    return b in positions and tile(b) == tile(a) + 1


def shifted_endpoint_summary(predictions, tile, positions, limit):
    """Use the same complete next-tile opportunities for every offset."""
    shifts = range(-SHIFT_SPAN, SHIFT_SPAN + 1, SHIFT_STEP)
    hits = {shift: {} for shift in shifts}
    opportunities = 0
    for source, end in predictions:
        lo, hi = end - SHIFT_SPAN, end + SHIFT_SPAN
        if tile(lo) != tile(source) + 1 or tile(hi) != tile(lo) or hi + 48 > limit:
            continue
        opportunities += 1
        for shift in shifts:
            receiver = end + shift
            if receiver in positions:
                hits[shift][source] = receiver
    return {
        "opportunities": opportunities,
        "chains": {shift: chain_summary(edges, tile) for shift, edges in hits.items()},
    }


def predict(payload, width, origin, shifted_control=False):
    pitch = 6 * width + 12
    limit = len(payload) * 8
    anchors = motif_positions(payload, origin, limit)
    positions = set(anchors)
    bits = "".join(OCTETS[b] for b in payload)
    planned = prescribed_counts(width)
    metrics = Counter()
    predictions = []
    graphs = {name: {} for name in ("exact", "plus_one", "minus_one", "count_minus_one",
                                     "count_plus_one", "pitch", "pitch_within_four_unique")}

    def tile(pos):
        return (pos - origin) // pitch

    for a in anchors:
        if a + pitch > limit:
            continue
        metrics["eligible_sources"] += 1
        center = a + pitch
        if consecutive_hit(a, center, tile, positions):
            graphs["pitch"][a] = center
        left = bisect_left(anchors, center - 4)
        right = bisect_right(anchors, center + 4)
        if right - left == 1 and consecutive_hit(a, anchors[left], tile, positions):
            graphs["pitch_within_four_unique"][a] = anchors[left]

        match = planned.match(bits, a + 48)
        if match is None:
            continue
        shorter = match.end(1)
        if consecutive_hit(a, shorter, tile, positions):
            graphs["count_minus_one"][a] = shorter
        longer = match.end(3)
        if longer >= 0 and consecutive_hit(a, longer, tile, positions):
            graphs["count_plus_one"][a] = longer
        predicted = match.end(2)
        if predicted < 0:
            continue
        if shifted_control:
            predictions.append((a, predicted))
        metrics["fixed_count_reached"] += 1
        metrics["exact_literal_receivers"] += predicted in positions
        if consecutive_hit(a, predicted, tile, positions):
            for name in ("exact", "plus_one", "minus_one"):
                graphs[name][a] = predicted
        else:
            for delta, name in ((1, "plus_one"), (-1, "minus_one")):
                shifted = predicted + delta
                if consecutive_hit(a, shifted, tile, positions):
                    graphs[name][a] = shifted

    result = {
        "pitch": pitch, "motifs": len(anchors), **metrics,
        "chains": {key: chain_summary(edges, tile) for key, edges in graphs.items()},
    }
    if shifted_control:
        result["shifted_control"] = shifted_endpoint_summary(predictions, tile, positions, limit)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", action="append", nargs=2, required=True, metavar=("NAME", "FILE"))
    parser.add_argument("--shifted-control", action="store_true",
                        help="score offsets -1024 to 1024 in 64-bit steps on common next-tile support")
    args = parser.parse_args()
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        r = records.get(name)
        if r is None or r["licence"] != "CC0":
            parser.error("sample must be present in the public CC0 provenance")
        raw = Path(filename).read_bytes()
        digest = sha256(raw).hexdigest()
        if digest != r["sha256"]:
            raise ValueError("public sample SHA-256 mismatch")
        geometry, payload = independent_strips(raw)
        width = geometry["width"]
        zeros = startup_zeros(payload)
        if width <= 6 or zeros not in (39, 47):
            raise ValueError("unexpected width or literal marker")
        result = predict(payload, width, zeros + 1, shifted_control=args.shifted_control)
        print(json.dumps({"sample": name, "sha256": digest, "width": width, **result},
                         sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
