"""Compare literal motif alternatives with a continuous capped-k5 candidate walk.

Group complete literal motifs by fixed nominal pitch from the end of the
39-zero marker. Compare earliest starts, last starts in changed tiles, and
all displaced alternatives against an uninterrupted candidate word walk.
This reports candidate boundaries without assigning physical coordinates.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from motif_interior_probe import motif_positions
from strip_start_audit import independent_strips, startup_zeros


FAST_WORDS = 64
FAST_BITS = FAST_WORDS * 6


def boundary_locations(bits, origin, positions, *, fast=True):
    """Return exact query hits and the last complete candidate boundary reached."""
    matches = set()
    cursor = origin
    for position in sorted(set(positions)):
        while cursor < position:
            # The ones at six-bit spacings confirm a group of q=0 words.
            if fast and position - cursor >= FAST_BITS and (
                    bits[cursor:cursor + FAST_BITS:6].count("1") == FAST_WORDS):
                cursor += FAST_BITS
                continue
            end = word_end(bits, cursor)
            if end is None:
                return matches, cursor
            cursor = end
        if cursor == position:
            matches.add(position)
    return matches, cursor


def summarize_positions(positions, matches, cursor):
    return {"queries": len(positions),
            "reached": sum(pos <= cursor for pos in positions),
            "on_boundary": sum(pos in matches for pos in positions)}


def measure(payload, width, height, origin):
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
    matches, cursor = boundary_locations(bits, origin, queries)
    return {
        "nominal_pitch": pitch,
        "earliest": summarize_positions(earliest, matches, cursor),
        "changed_first": summarize_positions(changed_first, matches, cursor),
        "changed_last": summarize_positions(changed_last, matches, cursor),
        "last_displacements": Counter(b - a for a, b in zip(changed_first, changed_last)),
        "alternatives_by_displacement": {
            offset: summarize_positions(positions, matches, cursor)
            for offset, positions in displaced.items()
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, action="append", required=True,
                        metavar=("PUBLIC_NAME", "FILE"))
    args = parser.parse_args()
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
        if width <= 6 or startup_zeros(payload) != 39:
            raise ValueError(f"{name}: unexpected geometry or literal marker")
        report = measure(payload, width, height, 40)
        print(json.dumps({"sample": name, "sha256": digest, "width": width,
                          "height": height, **report}, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
