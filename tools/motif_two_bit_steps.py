"""Measure +2-bit gaps between mutually unique, literal OM-3 motif anchors.

An edge must be the only match in its forward and reverse pitch windows.
The raw single-cut test asks whether omitting two consecutive bits anywhere
in the motif interior restores a one at each six-bit grid site. Separately
walk the complete capped-k5 interior to distinguish one eight-bit word from
two seven-bit words at the declared W-6 interior count.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from motif_interior_probe import motif_positions, unique_edges
from strip_start_audit import independent_strips, startup_zeros


def single_cut_possible(bits):
    """Compare bounds on a deletion index without trying every shortened string."""
    grid = range(0, len(bits) - 2, 6)
    last_shifted_miss = next((p for p in reversed(grid) if bits[p + 2] != "1"), -1)
    first_original_miss = next((p for p in grid if bits[p] != "1"), len(bits) - 2)
    return last_shifted_miss < first_original_miss


def parse(bits):
    at = words = 0
    non_six = []
    while at < len(bits):
        end = word_end(bits, at, 5)
        if end is None:
            break
        if end - at != 6:
            non_six.append((words, end - at))
        at = end
        words += 1
    return len(bits) - at, words, non_six


def read_bits(payload, begin, end):
    base = begin // 8
    text = "".join(OCTETS[b] for b in payload[base:(end + 7) // 8])
    return text[begin - base * 8:end - base * 8]


def survey(payload, width):
    pitch = 6 * width + 12
    motifs = motif_positions(payload, 40, 8 * len(payload))
    edges = unique_edges(motifs, pitch, 4)
    shifts = Counter()
    outcomes = Counter()
    ordinal_distances = Counter()
    unshifted_ones = single_cuts = 0
    for a, b in edges:
        delta = b - a - pitch
        shifts[delta] += 1
        if delta == 0:
            grid = read_bits(payload, a + 48, b)[::6]
            unshifted_ones += grid.count("1") == width - 6
        elif delta == 2:
            bits = read_bits(payload, a + 48, b)
            single_cuts += single_cut_possible(bits)
            residual, words, non_six = parse(bits)
            if residual or words != width - 6:
                outcomes["endpoint_or_count_miss"] += 1
            elif len(non_six) == 2:
                outcomes["two_seven"] += 1
                ordinal_distances[non_six[1][0] - non_six[0][0]] += 1
            else:
                outcomes["one_eight"] += 1
    return {
        "pitch": pitch, "motifs": len(motifs), "mutually_unique_edges": len(edges),
        "gap_deltas": shifts, "unshifted_edges_with_all_ones": unshifted_ones,
        "plus_two_single_cut_possible": single_cuts, "plus_two_candidate_outcomes": outcomes,
        "two_seven_word_ordinal_distances": ordinal_distances,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path, help="public CC0 provenance JSON")
    parser.add_argument("--sample", nargs=2, action="append", required=True, metavar=("NAME", "FILE"))
    args = parser.parse_args()
    provenance = {record["name"]: record for record in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = provenance.get(name)
        if record is None or record["licence"] != "CC0":
            parser.error("sample must be in the public CC0 provenance")
        data = Path(filename).read_bytes()
        digest = sha256(data).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("public sample SHA-256 mismatch")
        geometry, payload = independent_strips(data)
        width = geometry["width"]
        if startup_zeros(payload) != 39 or width <= 6:
            raise ValueError("unexpected grid or literal marker")
        print(json.dumps({"sample": name, "sha256": digest, **survey(payload, width)}, sort_keys=True),
              flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
