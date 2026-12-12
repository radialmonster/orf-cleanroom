"""Compare fixed and local pitch on adjacent literal OM-3 motif gaps.

Collapse transitively overlapping six-octet motifs to their first bit position.
The fixed pitch is declared strip bits divided by declared height. A gap is
accepted if its nearest integer advance is 1-4 and its error is at most
256 bits per advance. The local control uses the median of the previous or
next eight raw gaps whose nearest fixed-pitch advance is one. It never uses
the measured gap to estimate its own pitch or changes its integer advance.

The separate capped k5 walk supplies ordinal differences only where both
literal starts coincide with candidate word starts. All reported quantities
are candidate geometry and aggregate counts. No sensor coordinates or
sample values are produced.
"""
import argparse
from collections import Counter, deque
from hashlib import sha256
import json
from pathlib import Path
from statistics import median
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_interior_probe import motif_positions
from strip_start_audit import independent_strips


def collapse(points):
    anchors = []
    previous = -48
    for p in points:
        if p - previous >= 48:
            anchors.append(p)
        previous = p
    return anchors


def ordinals(payload, anchors):
    raw = payload + bytes(3)
    end = len(payload) * 8
    result = {}
    at, ordinal, cursor = 40, 0, 0
    while cursor < len(anchors) and at + 6 <= end:
        p = anchors[cursor]
        while p < at:
            cursor += 1
            if cursor == len(anchors):
                return result
            p = anchors[cursor]
        if p == at:
            result[at] = ordinal
        byte, shift = divmod(at, 8)
        window = (raw[byte] << 16) | (raw[byte + 1] << 8) | raw[byte + 2]
        prefix = (window >> (12 - shift)) & 4095
        count = prefix.bit_length()
        at += 18 - count if count else 24
        ordinal += 1
    return result


def nearest(gap, numerator, denominator):
    return (2 * denominator * gap + numerator) // (2 * numerator)


def prospective(gaps, strip_bits, height):
    history = deque(maxlen=8)
    out = []
    for gap in gaps:
        # The current gap is scored before any possibly relevant update.
        out.append(median(history) if len(history) == history.maxlen else None)
        if nearest(gap, strip_bits, height) == 1:
            history.append(gap)
    return out


def counts(rows, select):
    n = word_eligible = exact = matched = conflict = advances = 0
    for r in rows:
        if not select(r):
            continue
        n += 1
        raw_k = r["k"]
        advances += raw_k
        if r["both_words"]:
            word_eligible += 1
            exact += r["word_error"] == 0
            matched += r["word_k"] == raw_k
            conflict += r["word_k"] != raw_k
    return {"gaps": n, "advances": advances, "word_eligible": word_eligible,
            "word_agree": matched, "word_conflict": conflict, "exact_kw": exact}


def control_gaps(gaps, numerator, denominator):
    accepted = 0
    for gap in gaps:
        k = nearest(gap, numerator, denominator)
        if 1 <= k <= 4 and abs(gap * denominator - k * numerator) <= 256 * k * denominator:
            accepted += 1
    return accepted


def measure(payload, width, height):
    N = len(payload) * 8
    positions = motif_positions(payload, 40, N)
    anchors = collapse(positions)
    indices = ordinals(payload, anchors)
    gaps = [b - a for a, b in zip(anchors, anchors[1:])]
    early = prospective(gaps, N, height)
    late = list(reversed(prospective(list(reversed(gaps)), N, height)))
    rows = []
    for index, (a, b, gap) in enumerate(zip(anchors, anchors[1:], gaps)):
        k = nearest(gap, N, height)
        residual = abs(gap * height - k * N)
        fixed = 1 <= k <= 4 and residual <= 256 * k * height
        both = a in indices and b in indices
        word_gap = indices[b] - indices[a] if both else None
        local_f = early[index]
        local_r = late[index]
        row = {
            "k": k, "fixed": fixed, "range_only": 5 <= k <= 8 and residual <= 256 * k * height,
            "both_words": both,
            "word_k": nearest(word_gap, width, 1) if both else None,
            "word_error": word_gap - k * width if both else None,
            "over_tolerance": 1 <= k <= 4 and residual > 256 * k * height,
            "forward": 1 <= k <= 4 and local_f is not None and abs(gap - k * local_f) <= 256 * k,
            "reverse": 1 <= k <= 4 and local_r is not None and abs(gap - k * local_r) <= 256 * k,
        }
        rows.append(row)
    rejected = [r for r in rows if not r["fixed"]]
    return {
        "motifs": len(positions), "collapsed": len(anchors), "word_starts": len(indices),
        "fixed": counts(rows, lambda r: r["fixed"]),
        "fixed_7_8_control_accepted": control_gaps(gaps, N * 7, height * 8),
        "fixed_9_8_control_accepted": control_gaps(gaps, N * 9, height * 8),
        "rejected": counts(rejected, lambda r: True),
        "rejected_k": Counter(r["k"] for r in rejected),
        "tolerance_reject": counts(rejected, lambda r: r["over_tolerance"]),
        "range_only_recovery": counts(rejected, lambda r: r["range_only"]),
        "forward_recovery": counts(rejected, lambda r: r["forward"]),
        "reverse_recovery": counts(rejected, lambda r: r["reverse"]),
        "both_local_recovery": counts(rejected, lambda r: r["forward"] and r["reverse"]),
        "forward_lost_fixed": counts(rows, lambda r: r["fixed"] and not r["forward"]),
        "reverse_lost_fixed": counts(rows, lambda r: r["fixed"] and not r["reverse"]),
        "local_lattice": counts(rows, lambda r: r["forward"] and r["reverse"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path, help="JSON list of verified CC0 sample records")
    parser.add_argument("files", type=Path, nargs="+")
    args = parser.parse_args()
    provenance = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    failed = False
    for path in args.files:
        row = {"file": path.name}
        try:
            record = provenance[path.name]
            if record["licence"] != "CC0" or path.stat().st_size > 128 * 1024 * 1024:
                raise ValueError("sample_outside_cc0_or_size_contract")
            raw = path.read_bytes()
            digest = sha256(raw).hexdigest()
            if digest != record["sha256"]:
                raise ValueError("sample_hash_mismatch")
            g, payload = independent_strips(raw)
            if g["strip_count"] != 1 or payload[:5] != bytes([0, 0, 0, 0, 1]):
                raise ValueError("unsupported_strip_or_marker")
            w, h = g["width"], g["height"]
            row.update(status="ok", sha256=digest, width=w, height=h, **measure(payload, w, h))
        except (OSError, ValueError, KeyError, IndexError) as exc:
            failed = True
            row.update(status="unsupported", error=type(exc).__name__)
        print(json.dumps(row), flush=True)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
