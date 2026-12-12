"""Compare literal motif alternatives with a continuous capped-k5 candidate walk.

Group complete literal motifs by fixed nominal pitch from the end of the
literal startup marker. Compare earliest starts, last starts in changed tiles, and
all displaced alternatives against an uninterrupted candidate word walk.
This reports candidate boundaries without assigning physical coordinates.
"""
import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from motif_interior_probe import motif_positions
from strip_start_audit import independent_strips, startup_zeros


FAST_WORDS = 64


def boundary_brackets(bits, origin, positions, *, k=5, fast=True):
    """Map reached queries to their bracketing (bit, word ordinal) pairs."""
    brackets = {}
    cursor = origin
    ordinal = 0
    previous = (cursor, ordinal)
    step = k + 1
    minimum_batch_bits = FAST_WORDS * step
    token = rf"(?:0{{0,11}}1[01]{{{k}}}|0{{12}}[01]{{12}})"
    batch = re.compile(rf"{token}{{{FAST_WORDS}}}") if fast else None
    for position in sorted(set(positions)):
        while cursor < position:
            if batch and position - cursor >= minimum_batch_bits:
                # The anchored, prefix-free group never consumes a queried boundary.
                matched = batch.match(bits, cursor, position)
                if matched:
                    cursor = matched.end()
                    ordinal += FAST_WORDS
                    continue
            end = word_end(bits, cursor, k)
            if end is None:
                return brackets, cursor
            previous = (cursor, ordinal)
            cursor = end
            ordinal += 1
        current = (cursor, ordinal)
        brackets[position] = (current, current) if cursor == position else (previous, current)
    return brackets, cursor


def boundary_locations(bits, origin, positions, *, k=5, fast=True):
    """Return exact query hits and the last complete candidate boundary reached."""
    brackets, cursor = boundary_brackets(bits, origin, positions, k=k, fast=fast)
    matches = {position for position, (left, _) in brackets.items() if left[0] == position}
    return matches, cursor


def summarize_positions(positions, matches, cursor):
    return {"queries": len(positions),
            "reached": sum(pos <= cursor for pos in positions),
            "on_boundary": sum(pos in matches for pos in positions)}


def gap_report(tiles, brackets, width):
    signed_nearest = Counter()
    joint_distances = Counter()
    nearest_ordinals = {}
    opposite_ordinals = {}
    native = set()
    later_hits = 0
    for tile, hits in tiles.items():
        first = hits[0]
        if first not in brackets:
            continue
        before, after = brackets[first]
        backward, forward = first - before[0], after[0] - first
        nearest = before if backward <= forward else after
        nearest_ordinals[tile] = nearest[1]
        if not backward:
            native.add(tile)
            continue
        opposite_ordinals[tile] = after[1] if nearest == before else before[1]
        signed_nearest[nearest[0] - first] += 1
        joint_distances[backward, forward] += 1
        later_hits += any(pos in brackets and brackets[pos][0][0] == pos for pos in hits[1:])

    intervals = defaultdict(Counter)
    steps = Counter()
    for tile, start_ordinal in nearest_ordinals.items():
        next_tile = tile + 1
        if next_tile not in nearest_ordinals:
            continue
        key = ("both_exact" if tile in native and next_tile in native else
               "source_off" if next_tile in native else
               "destination_off" if tile in native else "both_off")
        intervals[key]["eligible_edges"] += 1
        step = nearest_ordinals[next_tile] - start_ordinal
        steps[step] += 1
        if step == width:
            intervals[key]["nearest_exact_width"] += 1
        # Switch one missed endpoint only. In the two-miss case switch the source.
        if tile in opposite_ordinals:
            control_width = nearest_ordinals[next_tile] - opposite_ordinals[tile]
        elif next_tile in opposite_ordinals:
            control_width = opposite_ordinals[next_tile] - start_ordinal
        else:
            continue
        intervals[key]["opposite_bracket_exact_width"] += control_width == width
    return {
        "earliest_reached": len(nearest_ordinals),
        "earliest_off_boundary": sum(signed_nearest.values()),
        "off_boundary_with_later_literal_hit": later_hits,
        "signed_nearest_offset": signed_nearest,
        "backward_forward_distances": [
            [backward, forward, count]
            for (backward, forward), count in sorted(joint_distances.items())
        ],
        "adjacent_interval_groups": intervals,
        "nearest_ordinal_step": {
            "minimum": min(steps, default=None),
            "maximum": max(steps, default=None),
            "width_minus_one": steps[width - 1],
            "width": steps[width],
            "width_plus_one": steps[width + 1],
        },
    }


def boundary_selected_intervals(tiles, brackets, width):
    """Choose the first literal hit on the candidate walk, without projection."""
    selected = {}
    for tile, hits in tiles.items():
        for pos in hits:
            if pos in brackets and brackets[pos][0][0] == pos:
                selected[tile] = pos, brackets[pos][0][1]
                break
    counts = Counter(tiles_with_boundary_choice=len(selected))
    for tile, (source, ordinal) in selected.items():
        receiver = selected.get(tile + 1)
        if receiver is None:
            continue
        end, end_ordinal = receiver
        changed = source != tiles[tile][0] or end != tiles[tile + 1][0]
        counts["adjacent_edges"] += 1
        counts["any_later_choice"] += changed
        if end_ordinal - ordinal == width:
            counts["exact_width"] += 1
            counts["exact_width_with_later_choice"] += changed
    return counts


def measure(payload, width, height, origin, *, compare_widths=False, audit_gaps=False):
    pitch = 6 * width + 12
    tiles = defaultdict(list)
    for pos in motif_positions(payload, origin, len(payload) * 8):
        tile = (pos - origin) // pitch
        if tile < height:
            tiles[tile].append(pos)
    earliest = [hits[0] for hits in tiles.values()]
    changed_first = []
    changed_last = []
    displaced = defaultdict(list)
    for hits in tiles.values():
        if len(hits) < 2:
            continue
        first = hits[0]
        changed_first.append(first)
        changed_last.append(hits[-1])
        for pos in hits[1:]:
            displaced[pos - first].append(pos)
    queries = earliest + [pos for positions in displaced.values() for pos in positions]
    bits = "".join(OCTETS[byte] for byte in payload)

    def score(k):
        brackets, cursor = boundary_brackets(bits, origin, queries, k=k)
        matches = {pos for pos, (left, _) in brackets.items() if left[0] == pos}
        metrics = {
            "earliest": summarize_positions(earliest, matches, cursor),
            "changed_first": summarize_positions(changed_first, matches, cursor),
            "changed_last": summarize_positions(changed_last, matches, cursor),
            "alternatives_by_displacement": {
                offset: summarize_positions(positions, matches, cursor)
                for offset, positions in displaced.items()
            },
        }
        if audit_gaps and k == 5:
            metrics["gap_audit"] = gap_report(tiles, brackets, width)
            metrics["boundary_selected_intervals"] = boundary_selected_intervals(tiles, brackets, width)
        return metrics

    report = {
        "nominal_pitch": pitch,
        "last_displacements": Counter(b - a for a, b in zip(changed_first, changed_last)),
        **score(5),
    }
    if compare_widths:
        report["width_controls"] = {k: score(k) for k in (4, 6)}
    return report


def manifest_record(rows, sample_id):
    identities = {(row["pixls_name"], row["sha256"], row["payload_w"], row["payload_h"])
                  for row in rows if row["source"] == "pixls" and row["pixls_id"] == sample_id
                  and row["licence"] == "CC0"}
    if len(identities) != 1:
        raise ValueError(f"{sample_id}: missing or conflicting public CC0 manifest identities")
    name, digest, width, height = identities.pop()
    return {"licence": "CC0", "sha256": digest, "public_name": name,
            "dimensions": (int(width), int(height))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path, nargs="?")
    parser.add_argument("--manifest", type=Path, help="use public CC0 pixls IDs from a manifest CSV")
    parser.add_argument("--sample", nargs=2, action="append", required=True,
                        metavar=("PUBLIC_NAME_OR_ID", "FILE"))
    parser.add_argument("--compare-widths", action="store_true",
                        help="also walk fixed k4 and k6 with the same 24-bit cap")
    parser.add_argument("--audit-gaps", action="store_true",
                        help="also score earliest-motif gaps and nearest-boundary intervals")
    args = parser.parse_args()
    if bool(args.provenance) == bool(args.manifest):
        parser.error("provide one provenance JSON or --manifest CSV")
    if args.manifest:
        with args.manifest.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        records = {name: manifest_record(rows, name) for name, _ in args.sample}
    else:
        records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = records.get(name)
        if not record or record["licence"] != "CC0":
            parser.error(f"{name}: retained public CC0 provenance required")
        data = Path(filename).read_bytes()
        digest = sha256(data).hexdigest()
        if digest != record["sha256"]:
            raise ValueError(f"{name}: SHA-256 mismatch")
        info, payload = independent_strips(data)
        width, height = info["width"], info["height"]
        zeros = startup_zeros(payload)
        if width <= 6 or zeros not in (39, 47):
            raise ValueError(f"{name}: unexpected geometry or literal marker")
        if args.manifest and (width, height) != record["dimensions"]:
            raise ValueError(f"{name}: stored geometry disagrees with the CC0 manifest")
        report = measure(payload, width, height, zeros + 1, compare_widths=args.compare_widths,
                         audit_gaps=args.audit_gaps)
        if args.manifest:
            report["public_name"] = record["public_name"]
        if args.manifest or zeros == 47:
            report["startup_zeros"] = zeros
        print(json.dumps({"sample": name, "sha256": digest, "width": width,
                          "height": height, **report}, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
