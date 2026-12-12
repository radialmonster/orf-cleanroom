"""Count exact single-ordinary-word width repairs in failed motif intervals.

Pick the leftmost raw motif in each nominal tile. Keep both source and
destination bit positions fixed. For interior intervals that fail under
ordinary k5 with a 24-bit cap, try one ordinary word at k4 or k6 and return
to k5 immediately. A repair must have the exact endpoint and W-6 words.
The backward suffix ledger counts complete words only on exact suffixes.
"""
import argparse
from array import array
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import word_end
from motif_ordinal_repeat import adjacent_motif_edges, complete_events
from motif_two_bit_steps import read_bits
from strip_start_audit import independent_strips, startup_zeros


def exact_suffixes(bits):
    terminal = len(bits)
    words = array("i", [-1]) * (terminal + 1)
    words[terminal] = 0
    for pos in range(terminal - 1, -1, -1):
        end = word_end(bits, pos)
        if end is not None and words[end] >= 0:
            words[pos] = 1 + words[end]
    return words


def repairs(bits, target):
    suffixes = exact_suffixes(bits)
    terminal = len(bits)
    pos = count = 0
    final_start = None
    choices = []
    while pos < terminal:
        unary_end = bits.find("1", pos, min(pos + 12, terminal))
        if unary_end >= 0:
            for width in (4, 6):
                end = unary_end + 1 + width
                if end <= terminal and suffixes[end] >= 0 and count + 1 + suffixes[end] == target:
                    choices.append((pos, width, unary_end - pos))
        end = word_end(bits, pos)
        if end is None:
            break
        final_start = pos
        pos = end
        count += 1
    return count, pos, final_start, choices


def audit(payload, width, height):
    target = width - 6
    failures = Counter()
    choice_counts = Counter()
    repair_widths = Counter()
    terminal_one_bit = Counter()
    available = 0
    for _, first, last in adjacent_motif_edges(payload, width, height):
        available += 1
        bits = read_bits(payload, first + 48, last)
        if complete_events(bits, target) is not None:
            continue
        count, end, final_start, choices = repairs(bits, target)
        remaining = len(bits) - end
        failures[count - target, remaining] += 1
        choice_counts[len(choices)] += 1
        widths = tuple(sorted({k for _, k, _ in choices}))
        repair_widths[widths] += 1
        if count == target and remaining == 1:
            terminal_widening = any(p == final_start and k == 6 for p, k, _ in choices)
            terminal_one_bit[bits[end], terminal_widening, len(choices) == 1] += 1
    return {
        "available": available,
        "leftmost_failures": sum(failures.values()),
        "baseline_count_error_residual_frequency": [
            [difference, residual, frequency]
            for (difference, residual), frequency in sorted(failures.items())
        ],
        "repair_choice_count_frequency": choice_counts,
        "repair_widths_frequency": [
            [list(widths), frequency] for widths, frequency in sorted(repair_widths.items())
        ],
        "expected_count_and_one_residual_bit": [
            [bit, last_word_k6_closes, unique_repair, frequency]
            for (bit, last_word_k6_closes, unique_repair), frequency in sorted(terminal_one_bit.items())
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, required=True, action="append", metavar=("NAME", "FILE"))
    args = parser.parse_args()
    records = {record["name"]: record for record in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = records.get(name)
        if record is None or record["licence"] != "CC0":
            parser.error("sample must be in the public CC0 provenance")
        data = Path(filename).read_bytes()
        digest = sha256(data).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("public sample SHA-256 mismatch")
        geometry, payload = independent_strips(data)
        width, height = geometry["width"], geometry["height"]
        if width <= 6 or startup_zeros(payload) != 39:
            raise ValueError("unexpected width or literal marker")
        print(json.dumps({"sample": name, "sha256": digest, **audit(payload, width, height)},
                         sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
