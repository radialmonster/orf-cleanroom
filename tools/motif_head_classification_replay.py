"""Replay the frozen #1297 joint model on every complete overlapping motif.

Hash-gated public CC0 inputs only. No receiver, tile, height or word-limit
selection. Stop at the first common completed boundary or the declared strip
end; a finite unresolved tail is not an infinite-disagreement claim. Compare
the joint bit-state result with an independent merge of whole-word boundaries.
Read inputs and print aggregates only; no file output or network access.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from motif_head_automaton import BOUNDARY, MODEL, joint_step, step
from motif_interior_probe import motif_positions
from strip_start_audit import independent_strips, startup_zeros


def whole_word_outcome(bits, source):
    ordinary, literal = source, source + 48
    ordinary_count = literal_count = 6
    for _ in range(6):
        ordinary = word_end(bits, ordinary)
        if ordinary is None:
            raise AssertionError("complete literal head lacks six ordinary words")
    while ordinary != literal:
        if ordinary < literal:
            ordinary = word_end(bits, ordinary)
            ordinary_count += 1
            if ordinary is None:
                return None, None
        else:
            literal = word_end(bits, literal)
            literal_count += 1
            if literal is None:
                return None, None
    return ordinary, ordinary_count - literal_count


def joint_outcome(bits, source, cache):
    ordinary_state, ordinary_count = 0, 0
    for index in range(source, source + 48):
        ordinary_state, emitted = step(ordinary_state, int(bits[index]))
        ordinary_count += emitted
    position, pair = source + 48, (ordinary_state, 0)
    trace = []
    while pair != BOUNDARY and position < len(bits):
        key = position, pair[0], pair[1]
        if key in cache:
            end, total = cache[key]
            break
        target, weight = joint_step(pair, int(bits[position]))
        trace.append((key, weight))
        pair, position = target, position + 1
    else:
        end = position if pair == BOUNDARY else None
        total = 0
    for key, weight in reversed(trace):
        total += weight
        cache[key] = end, total
    return (end, ordinary_count - 6 + total) if end is not None else (None, None)


def measure(payload, origin):
    bits = "".join(OCTETS[byte] for byte in payload)
    sources = motif_positions(payload, origin, len(bits))
    classes, differences, lengths, initial_states = Counter(), Counter(), Counter(), Counter()
    cache = {}
    for source in sources:
        end, difference = joint_outcome(bits, source, cache)
        if (end, difference) != whole_word_outcome(bits, source):
            raise AssertionError("joint and whole-word readers disagree")
        state = 0
        for index in range(source, source + 48):
            state, _ = step(state, int(bits[index]))
        initial_states[state] += 1
        if end is None:
            classes["unresolved_finite"] += 1
        else:
            classes["equal_count" if difference == 0 else "unequal_count"] += 1
            differences[difference] += 1
            lengths[end - source - 48] += 1
    return {"literal_starts": len(sources), "reference_comparisons": len(sources),
            "classes": {k: classes[k] for k in ("equal_count", "unequal_count", "unresolved_finite")},
            "count_differences": dict(sorted(differences.items())),
            "first_common_bits_after_head": dict(sorted(lengths.items())),
            "maximum_bits_to_common_boundary": max(lengths, default=None),
            "initial_ordinary_states": dict(sorted(initial_states.items()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, action="append", required=True, metavar=("NAME", "FILE"))
    args = parser.parse_args()
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = records.get(name)
        if record is None or record.get("licence") != "CC0":
            parser.error("sample requires retained public CC0 provenance")
        raw = Path(filename).read_bytes()
        digest = sha256(raw).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("retained public sample hash mismatch")
        geometry, payload = independent_strips(raw)
        zeros = startup_zeros(payload)
        if zeros not in (39, 47):
            raise ValueError("unexpected literal startup marker")
        print(json.dumps({"sample": name, "sha256": digest, "model": MODEL,
                          "frozen_synthetic_commit": "57ea239",
                          "width": geometry["width"], "height": geometry["height"],
                          "payload_bits": 8 * len(payload), "origin": zeros + 1,
                          **measure(payload, zeros + 1)}, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
