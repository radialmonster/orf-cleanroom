"""Test fixed one-word width changes at literal OM-3 motif landmarks.

Use the bit-40 capped k5 candidate to locate complete words between
transitively overlap-collapsed motif starts. Test only one-advance gaps
within 256 bits of declared pitch with two exact word starts and W or W+1
candidate words. Widen one ordinary word to k6 at the first start, at the
first word start at or after the literal motif ends, or at the latter only
when the quotient is nonzero.

Each rule must rejoin the original walk before or at the next anchor. If
all changed intervals close, the tool sums their word-count changes with
the unmodified head, tail, and other intervals. The measurement neither
resolves physical rows nor recovers sample values.
"""
import argparse
from bisect import bisect_left
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from literal_motif_local_pitch import collapse, nearest
from motif_interior_probe import motif_positions
from strip_start_audit import independent_strips


POLICIES = ("first", "after_motif", "after_motif_if_nonzero_q")


def marks_and_cut(bits, anchors):
    needed = set(anchors)
    seen = {}
    pos = 40
    count = 0
    while (end := word_end(bits, pos)) is not None:
        if pos in needed:
            seen[pos] = count
        pos = end
        count += 1
    return seen, pos, count


def change(bits, baseline, index):
    """One k6 decision followed by ordinary k5 until first rejoin or overrun."""
    start = baseline[index]
    stop = baseline[-1]
    at = word_end(bits, start, 6)
    if at == baseline[index + 1]:
        return 0
    used = 1
    while at is not None and at <= stop:
        j = bisect_left(baseline, at, index + 1)
        if j < len(baseline) and baseline[j] == at:
            return used - (j - index)
        at = word_end(bits, at)
        used += 1
    return None


def score(payload, width, height):
    S = 8 * len(payload)
    bits = "".join(OCTETS[b] for b in payload)
    raw = collapse(motif_positions(payload, 40, S))
    positions, final, words = marks_and_cut(bits, raw)
    metrics = {policy: Counter() for policy in POLICIES}
    eligible = Counter()
    for a, b in zip(raw, raw[1:]):
        gap = b - a
        k = nearest(gap, S, height)
        if k != 1 or abs(gap * height - S) > 256 * height or a not in positions or b not in positions:
            continue
        count = positions[b] - positions[a]
        d = count - width
        if d not in (0, 1):
            continue
        eligible[d] += 1
        baseline = [a]
        while baseline[-1] < b:
            baseline.append(word_end(bits, baseline[-1]))
        assert baseline[-1] == b and len(baseline) == count + 1
        after = bisect_left(baseline, a + 48)
        if after >= len(baseline) - 1:
            raise ValueError("incomplete_post_motif_landmark")
        for policy in POLICIES:
            if policy == "after_motif_if_nonzero_q" and bits[baseline[after]] == "1":
                delta = 0
            else:
                delta = change(bits, baseline, 0 if policy == "first" else after)
            status = "no_close" if delta is None else str(delta)
            metrics[policy][f"old{d}_delta_{status}"] += 1
    complete = {}
    for policy, counts in metrics.items():
        misses = counts["old0_delta_no_close"] + counts["old1_delta_no_close"]
        total_change = sum(int(key.rsplit("_", 1)[1]) * n
                           for key, n in counts.items() if not key.endswith("no_close"))
        complete[policy] = {"failed_required_endpoints": misses,
                            "words_if_other_intervals_stay_k5": None if misses else words + total_change}
    return {"W": width, "H": height, "anchors": len(raw), "word_anchors": len(positions),
            "complete": complete,
            "terminal_words": words, "declared_words": width * height,
            "terminal_fragment": S - final, "tested": eligible, "policies": metrics}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path, help="JSON list of verified CC0 sample records")
    parser.add_argument("files", type=Path, nargs="+")
    args = parser.parse_args()
    known = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    failed = False
    for path in args.files:
        output = {"file": path.name}
        try:
            record = known[path.name]
            if record["licence"] != "CC0" or path.stat().st_size > 128 * 1024 * 1024:
                raise ValueError("sample_outside_cc0_or_size_contract")
            raw = path.read_bytes()
            digest = sha256(raw).hexdigest()
            if digest != record["sha256"]:
                raise ValueError("sample_hash_mismatch")
            geometry, strip = independent_strips(raw)
            if geometry["strip_count"] != 1 or strip[:5] != bytes([0, 0, 0, 0, 1]):
                raise ValueError("unsupported_strip_or_marker")
            output.update(status="ok", sha256=digest, **score(strip, geometry["width"], geometry["height"]))
        except (OSError, ValueError, KeyError, IndexError) as exc:
            output.update(status="unsupported", error=type(exc).__name__)
            failed = True
        print(json.dumps(output), flush=True)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
