"""Compare literal 48-bit motif heads with six uninterrupted capped-k5 words.

Both readings start at the same raw six-field motif. The forced interpretation
starts the following W-6 words at bit 48; the all-k5 interpretation walks its
first six words to determine that position. Report equal-word-ordinal rejoins
before checking the independently enumerated next-tile receiver roster.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from motif_receiver_chains import (
    chain_summary, consecutive_hit, independent_strips, motif_positions,
    prescribed_counts, startup_zeros,
)


FOLLOWING_WORD_LIMIT = 32


def ordinary_head_end(bits, source):
    for _ in range(6):
        source = word_end(bits, source)
        if source is None:
            break
    return source


def first_equal_end(bits, ordinary, forced, limit):
    """Return the first equal position after the same number of further words."""
    if ordinary == forced:
        return 0
    for count in range(1, limit + 1):
        ordinary, forced = word_end(bits, ordinary), word_end(bits, forced)
        if ordinary is None or forced is None:
            break
        if ordinary == forced:
            return count
    return None


def measure(payload, width, origin):
    pitch = 6 * width + 12
    limit = len(payload) * 8
    positions = motif_positions(payload, origin, limit)
    receivers = set(positions)
    bits = "".join(OCTETS[byte] for byte in payload)
    pattern = prescribed_counts(width)
    forced_edges, ordinary_edges = {}, {}
    offsets = Counter()
    rejoins, shared_rejoins = Counter(), Counter()
    shared = differing = eligible = 0

    def tile(pos):
        return (pos - origin) // pitch

    def endpoint(start):
        match = pattern.match(bits, start)
        return match.end(2) if match is not None else -1

    for source in positions:
        if source + pitch > limit:
            continue
        eligible += 1
        forced_head = source + 48
        ordinary_head = ordinary_head_end(bits, source)
        forced = endpoint(forced_head)
        if consecutive_hit(source, forced, tile, receivers):
            forced_edges[source] = forced
        if ordinary_head is None:
            continue
        offsets[ordinary_head - forced_head] += 1
        step = first_equal_end(bits, ordinary_head, forced_head, FOLLOWING_WORD_LIMIT)
        label = "unreached" if step is None else str(step)
        rejoins[label] += 1
        ordinary = endpoint(ordinary_head)
        if consecutive_hit(source, ordinary, tile, receivers):
            ordinary_edges[source] = ordinary
            if source in forced_edges:
                if ordinary == forced:
                    shared += 1
                    shared_rejoins[label] += 1
                else:
                    differing += 1

    return {
        "eligible_sources": eligible,
        "complete_ordinary_heads": sum(offsets.values()),
        "ordinary_head_minus_48": dict(offsets),
        "following_word_limit": FOLLOWING_WORD_LIMIT,
        "equal_ordinal_rejoin": dict(rejoins),
        "shared_receiver_equal_ordinal_rejoin": dict(shared_rejoins),
        "shared_receivers": shared,
        "different_receivers_both_hit": differing,
        "forced": chain_summary(forced_edges, tile),
        "ordinary": chain_summary(ordinary_edges, tile),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", action="append", nargs=2, required=True, metavar=("NAME", "FILE"))
    args = parser.parse_args()
    records = {row["name"]: row for row in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, path in args.sample:
        record = records.get(name)
        if record is None or record["licence"] != "CC0":
            parser.error("sample must be present in the public CC0 provenance")
        raw = Path(path).read_bytes()
        digest = sha256(raw).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("public sample SHA-256 mismatch")
        geometry, payload = independent_strips(raw)
        width = geometry["width"]
        zeros = startup_zeros(payload)
        if width <= 6 or zeros not in (39, 47):
            raise ValueError("unexpected width or literal marker")
        report = measure(payload, width, zeros + 1)
        print(json.dumps({"sample": name, "sha256": digest, "width": width, **report},
                         sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
