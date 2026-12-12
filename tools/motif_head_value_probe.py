"""Compare a frozen adjacent-suffix diagnostic inside two literal motif heads.

Use the #961 candidate function on six values beginning at the literal motif,
under the forced eight-bit fields and six ordinary capped-k5 words. Pair each
with a six-value window starting at ordinal 64. Include only sources that have
the same independently enumerated next-tile receiver under both readings and
an equal-ordinal rejoin within 32 following words. Report aggregate values.
Optionally exchange the second suffix across a fixed circular source shift.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from motif_head_rejoin import FOLLOWING_WORD_LIMIT, first_equal_end, ordinary_head_end
from motif_receiver_chains import (
    consecutive_hit, independent_strips, motif_positions, prescribed_counts, startup_zeros,
)
from value_field_independent_audit import assembled


CONTROL_ORDINAL = 64
WINDOW_VALUES = 6
LARGE_VALUE = 8
PARTNER_SHIFTS = (-127, -1, 0, 1, 127)


def ordinary_suffixes(bits, start, words):
    suffixes = []
    for _ in range(words):
        end = word_end(bits, start)
        if end is None:
            break
        suffixes.append(None if end - start == 24 else int(bits[end - 5:end], 2))
        start = end
    return suffixes


def paired_suffix_windows(bits, source, window_values=WINDOW_VALUES):
    forced_end = source + 48
    forced = [int(bits[at + 3:at + 8], 2) for at in range(source, forced_end, 8)]
    forced += ordinary_suffixes(bits, forced_end, window_values + 1 - len(forced))
    ordinary = ordinary_suffixes(bits, source, CONTROL_ORDINAL + window_values + 1)
    control = ordinary[CONTROL_ORDINAL:]
    windows = {"forced_head": forced, "ordinary_head": ordinary[:window_values + 1],
               "later_control": control}
    if any(len(values) != window_values + 1 or None in values for values in windows.values()):
        return None
    return windows


def assemble_window(left, right):
    return [assembled(a, b) for a, b in zip(left, right[1:])]


def summarize(histogram):
    return {
        "count": sum(histogram.values()),
        "sum": sum(value * count for value, count in histogram.items()),
        "sum_squares": sum(value * value * count for value, count in histogram.items()),
        "abs_at_least_eight": sum(count for value, count in histogram.items()
                                  if abs(value) >= LARGE_VALUE),
    }


def shifted_partners(windows):
    size = len(windows)
    controls = {}
    for shift in PARTNER_SHIFTS:
        counts = Counter()
        for index, left in enumerate(windows):
            right = windows[(index + shift) % size]
            counts.update(assemble_window(left, right))
        controls[shift] = {**summarize(counts), "effective_shift": shift % size if size else None}
    return controls


def shared_early_receivers(payload, width, origin, bits):
    """Return the eligible source count and lazy iterator of matching receiver edges."""
    pitch = 6 * width + 12
    limit = 8 * len(payload)
    anchors = motif_positions(payload, origin, limit)
    receivers = set(anchors)
    eligible = [source for source in anchors if source + pitch <= limit]
    pattern = prescribed_counts(width)

    def tile(pos):
        return (pos - origin) // pitch

    def endpoint(start):
        match = pattern.match(bits, start)
        return match.end(2) if match is not None else -1

    def shared():
        for source in eligible:
            forced_head = source + 48
            forced = endpoint(forced_head)
            if not consecutive_hit(source, forced, tile, receivers):
                continue
            ordinary_head = ordinary_head_end(bits, source)
            if ordinary_head is None or endpoint(ordinary_head) != forced:
                continue
            if first_equal_end(bits, ordinary_head, forced_head, FOLLOWING_WORD_LIMIT) is not None:
                yield source, forced

    return len(eligible), shared()


def measure(payload, width, origin, partner_controls=False):
    bits = "".join(OCTETS[byte] for byte in payload)
    eligible, edges = shared_early_receivers(payload, width, origin, bits)
    totals = Counter()
    histograms = {name: [Counter() for _ in range(WINDOW_VALUES)]
                  for name in ("forced_head", "ordinary_head", "later_control")}
    collected = {name: [] for name in histograms}
    for source, _ in edges:
        totals["shared_early_receivers"] += 1
        windows = paired_suffix_windows(bits, source)
        if windows is None:
            continue
        totals["complete_paired_windows"] += 1
        for label, suffixes in windows.items():
            for histogram, value in zip(histograms[label], assemble_window(suffixes, suffixes)):
                histogram[value] += 1
            if partner_controls:
                collected[label].append(suffixes)

    results = {}
    for label, slots in histograms.items():
        combined = Counter()
        for slot in slots:
            combined.update(slot)
        results[label] = {**summarize(combined), "slots": [summarize(slot) for slot in slots]}
    report = {
        "eligible_sources": eligible,
        "shared_early_receivers": totals["shared_early_receivers"],
        "complete_paired_windows": totals["complete_paired_windows"],
        "control_ordinal": CONTROL_ORDINAL,
        "window_values": WINDOW_VALUES,
        "summaries": results,
    }


    if partner_controls:
        report["partner_controls"] = {name: shifted_partners(windows)
                                      for name, windows in collected.items()}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", action="append", nargs=2, required=True, metavar=("NAME", "FILE"))
    parser.add_argument("--partner-controls", action="store_true",
                        help="compare circular source-rank partner shifts 0, ±1 and ±127")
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
        if width <= CONTROL_ORDINAL + WINDOW_VALUES or zeros not in (39, 47):
            raise ValueError("unexpected width or literal marker")
        result = measure(payload, width, zeros + 1, partner_controls=args.partner_controls)
        print(json.dumps({"sample": name, "sha256": digest, "width": width, **result},
                         sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
