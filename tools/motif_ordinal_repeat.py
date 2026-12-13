"""Compare recurring longer-word ordinals in independently anchored dark captures.

Use the first literal six-field motif per declared-pitch tile. Walk the
interior of adjacent occupied tiles, retaining exact endpoint and count
matches. Compare longer-word starts by ordinal and length at the same tile,
against all nonzero even circular tile offsets and fixed ordinal offsets.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import word_end
from motif_interior_probe import motif_positions
from motif_two_bit_steps import read_bits
from strip_start_audit import independent_strips, startup_zeros


def complete_events(bits, target):
    """Return {longer_word_ordinal: length}, or None for an inexact walk."""
    if len(bits) == 6 * target and bits[::6].count("1") == target:
        return {}
    at = count = 0
    events = {}
    while at < len(bits):
        end = word_end(bits, at)
        if end is None:
            return None
        length = end - at
        if length != 6:
            events[count] = length
        at = end
        count += 1
    return events if count == target else None


def adjacent_motif_edges(payload, width, height, *, latest=False):
    """Yield complete selected motifs in adjacent nominal pitch tiles."""
    pitch = 6 * width + 12
    anchors = {}
    for pos in motif_positions(payload, 40, len(payload) * 8):
        row = (pos - 40) // pitch
        if row < height:
            if latest:
                anchors[row] = pos
            else:
                anchors.setdefault(row, pos)
    for row, first in anchors.items():
        next_anchor = anchors.get(row + 1)
        if next_anchor is not None and next_anchor >= first + 48:
            yield row, first, next_anchor


def tiles(payload, width, height):
    exact = {}
    available = 0
    for row, first, next_anchor in adjacent_motif_edges(payload, width, height):
        available += 1
        bits = read_bits(payload, first + 48, next_anchor)
        events = complete_events(bits, width - 6)
        if events is not None:
            exact[row] = events
    return available, exact


def rows_by_ordinal(edge_events):
    by_ordinal = defaultdict(list)
    for row, events in edge_events.items():
        for ordinal in events:
            by_ordinal[ordinal].append(row)
    return by_ordinal


def compare(left, right, height):
    common = left.keys() & right.keys()
    matching_edges = 0
    identical_lengths = 0
    matched_ordinals = 0
    ordinal_controls = Counter()
    for row in common:
        a, b = left[row], right[row]
        overlap = a.keys() & b.keys()
        matching_edges += bool(overlap)
        matched_ordinals += len(overlap)
        identical_lengths += sum(a[k] == b[k] for k in overlap)
        for shift in (-4, -2, 2, 4):
            ordinal_controls[shift] += sum(k + shift in b for k in a)
    la, rb = rows_by_ordinal(left), rows_by_ordinal(right)
    rotations = Counter()
    for ordinal in la.keys() & rb.keys():
        for row_a in la[ordinal]:
            for row_b in rb[ordinal]:
                shift = (row_b - row_a) % height
                if shift % 2 == 0:
                    rotations[shift] += 1
    if rotations[0] != matched_ordinals:
        raise ValueError("rotation accounting disagrees with same-row overlap")
    comparison = [rotations[shift] for shift in range(2, height, 2)]
    return {
        "joint_exact": len(common),
        "joint_with_longer_words": sum(bool(left[j] and right[j]) for j in common),
        "joint_with_matching_ordinal": matching_edges,
        "matching_ordinals": matched_ordinals,
        "matching_ordinals_and_lengths": identical_lengths,
        "distinct_even_nonzero_rotations": len(comparison),
        "maximum_rotated_matches": max(comparison, default=0),
        "ordinal_offset_matches": ordinal_controls,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path, help="public CC0 provenance list")
    parser.add_argument("--sample", nargs=2, action="append", required=True, metavar=("NAME", "FILE"))
    args = parser.parse_args()
    if len(args.sample) < 2 or len({name for name, _ in args.sample}) != len(args.sample):
        parser.error("at least two distinct public samples are required")
    provenance = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    results = {}
    summaries = []
    shared_geometry = None
    for name, filename in args.sample:
        record = provenance.get(name)
        if record is None or record["licence"] != "CC0":
            parser.error("sample must be in the public CC0 provenance")
        data = Path(filename).read_bytes()
        digest = sha256(data).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("public sample SHA-256 mismatch")
        geometry, payload = independent_strips(data)
        width, height = geometry["width"], geometry["height"]
        if width <= 6 or height % 2 or startup_zeros(payload) != 39:
            raise ValueError("unexpected dimensions or literal marker")
        if shared_geometry is None:
            shared_geometry = (width, height)
        elif shared_geometry != (width, height):
            raise ValueError("comparison requires equal stored dimensions")
        available, events = tiles(payload, width, height)
        results[name] = events
        summaries.append({"sample": name, "sha256": digest, "adjacent_edges": available,
                          "exact_edges": len(events), "longer_words": sum(map(len, events.values()))})
    comparisons = [{"samples": [a, b], **compare(results[a], results[b], height)}
                   for a, b in combinations(results, 2)]
    print(json.dumps({"width": width, "height": height, "samples": summaries,
                      "comparisons": comparisons}, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
