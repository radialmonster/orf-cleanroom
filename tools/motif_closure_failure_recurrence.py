"""Measure recurrence of candidate motif-closure failures across four captures.

Match the same nominal tile across the verified files and compare fixed
even donor offsets with identical eligibility. A candidate closure label is
a count and bit-endpoint observation, with no physical coordinate implied.
"""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import word_end
from motif_ordinal_repeat import adjacent_motif_edges
from motif_single_width_repair import repairs
from motif_two_bit_steps import read_bits
from strip_start_audit import independent_strips, startup_zeros


OFFSETS = (0, -16, -8, -4, -2, 2, 4, 8, 16)
EXACT = "exact"
TERMINAL = "terminal_one_bit"
OTHER = "other_failure"


def classify(bits, target):
    if len(bits) == 6 * target and bits[::6].count("1") == target:
        return EXACT
    cursor = words = last_length = 0
    while cursor < len(bits):
        end = word_end(bits, cursor)
        if end is None:
            break
        last_length = end - cursor
        cursor = end
        words += 1
    if words == target:
        if cursor == len(bits):
            return EXACT
        if cursor + 1 == len(bits) and 6 <= last_length < 24:
            return TERMINAL
    return OTHER


def measure(payload, width, height, *, latest=False, check_ambiguity=False):
    labels = {}
    bounds = {}
    ambiguous = set()
    target = width - 6
    for tile, start, end in adjacent_motif_edges(payload, width, height, latest=latest):
        bits = read_bits(payload, start + 48, end)
        label = classify(bits, target)
        labels[tile] = label
        bounds[tile] = (start, end)
        if check_ambiguity and label != EXACT:
            choices = repairs(bits, target)[3]
            if sum(k == 6 for _, k, _ in choices) > 5100:
                ambiguous.add(tile)
    return labels, bounds, ambiguous


def compare(recipients, donors, minimum):
    """Score one donor or at least two donors on one fixed eligible roster."""
    totals = Counter()
    agreements = {offset: Counter() for offset in OFFSETS}
    for tile, status in recipients.items():
        if not all(tile + offset in donor for donor in donors for offset in OFFSETS):
            continue
        totals[status] += 1
        for offset in OFFSETS:
            votes = [donor[tile + offset] for donor in donors]
            matches = agreements[offset]
            if status != EXACT and votes.count(status) >= minimum:
                matches[status] += 1
            if sum(vote != EXACT for vote in votes) >= minimum:
                matches["exact_recipient_flagged" if status == EXACT else "any_failure"] += 1
    return {"recipient_counts": dict(totals), "agreements": agreements}


def pool(reports):
    counts = Counter()
    agreements = {offset: Counter() for offset in OFFSETS}
    for report in reports:
        counts.update(report["recipient_counts"])
        for offset, matched in report["agreements"].items():
            agreements[offset].update(matched)
    return {"recipient_counts": dict(counts), "agreements": agreements}


def summarize(classifications):
    pairwise = []
    for recipient, donor in permutations(classifications, 2):
        result = compare(classifications[recipient], [classifications[donor]], 1)
        pairwise.append({"recipient": recipient, "donor": donor, **result})
    held_out = []
    for recipient, tiles in classifications.items():
        donors = [data for name, data in classifications.items() if name != recipient]
        held_out.append({"recipient": recipient, **compare(tiles, donors, 2)})
    common_tiles = set.intersection(*(set(tiles) for tiles in classifications.values()))
    multiplicities = Counter(sum(tiles[index] != EXACT for tiles in classifications.values())
                             for index in common_tiles)
    return {
        "pairwise": pairwise,
        "pairwise_pooled": pool(pairwise),
        "two_donor_holdouts": held_out,
        "two_donor_pooled": pool(held_out),
        "common_tiles": len(common_tiles),
        "failure_multiplicity": multiplicities,
    }


def pooled_controls(classifications):
    report = summarize(classifications)
    return {key: report[key] for key in ("pairwise_pooled", "two_donor_pooled")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, action="append", required=True,
                        metavar=("PUBLIC_NAME", "FILE"))
    parser.add_argument("--sensitivity-controls", action="store_true",
                        help="also compare last motifs and omit highly ambiguous repair intervals")
    args = parser.parse_args()
    if len(args.sample) != 4 or len({name for name, _ in args.sample}) != 4:
        parser.error("four distinct public captures are required")
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    classifications = {}
    summaries = []
    first_common, last_common, unambiguous = {}, {}, {}
    control_counts = []
    geometry = None
    seen = set()
    for name, filename in args.sample:
        record = records.get(name)
        if record is None or record["licence"] != "CC0":
            parser.error(f"{name}: retained public CC0 provenance required")
        data = Path(filename).read_bytes()
        digest = sha256(data).hexdigest()
        if digest != record["sha256"] or digest in seen:
            raise ValueError(f"{name}: duplicate or mismatched SHA-256")
        seen.add(digest)
        info, payload = independent_strips(data)
        dims = info["width"], info["height"]
        if dims[0] <= 6 or startup_zeros(payload) != 39 or (geometry and dims != geometry):
            raise ValueError(f"{name}: common geometry and 39-zero marker required")
        geometry = dims
        tiles, bounds, ambiguous = measure(payload, *dims,
                                           check_ambiguity=args.sensitivity_controls)
        classifications[name] = tiles
        summaries.append({"sample": name, "sha256": digest, "counts": Counter(tiles.values())})
        if args.sensitivity_controls:
            last, last_bounds, _ = measure(payload, *dims, latest=True)
            common = tiles.keys() & last.keys()
            first_common[name] = {tile: tiles[tile] for tile in common}
            last_common[name] = {tile: last[tile] for tile in common}
            unambiguous[name] = {tile: label for tile, label in tiles.items()
                                 if tile not in ambiguous}
            control_counts.append({
                "sample": name,
                "sha256": digest,
                "coeligible_edges": len(common),
                "different_interval": sum(bounds[tile] != last_bounds[tile] for tile in common),
                "change_in_failure_category": sum(tiles[tile] != last[tile] for tile in common),
                "ambiguous_intervals_removed": len(ambiguous),
            })
    report = {"samples": summaries, "geometry": geometry, "offsets": OFFSETS,
              **summarize(classifications)}
    if args.sensitivity_controls:
        report["sensitivity_controls"] = {
            "samples": control_counts,
            "first_on_coeligible": pooled_controls(first_common),
            "last_on_coeligible": pooled_controls(last_common),
            "first_excluding_many_repairs": pooled_controls(unambiguous),
        }
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
