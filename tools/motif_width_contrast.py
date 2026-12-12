"""Compare capped k5 with shifted capped k4 at independently located motif edges.

Both candidates use the same literal anchor roster. The k5 body begins after
the 48-bit source motif and must use W-6 words. The shifted k4 walk covers the
entire interval from one bit before the source motif to one bit before the
destination motif and must use W words. Each test requires an exact endpoint.
"""
import argparse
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


def exact_shifted_k4(bits, words):
    at = 0
    for _ in range(words):
        if at == len(bits):
            return False
        at = word_end(bits, at, 4)
        if at is None:
            return False
    return at == len(bits)


def contrast(payload, width, height):
    totals = Counter()
    by_gap = {}
    pitch = 6 * width + 12
    for _, first, last in adjacent_motif_edges(payload, width, height):
        body = read_bits(payload, first + 48, last)
        shifted = read_bits(payload, first - 1, last - 1)
        exact_k5 = complete_events(body, width - 6) is not None
        exact_k4 = exact_shifted_k4(shifted, width)
        result = {
            (True, True): "both", (True, False): "k5_only",
            (False, True): "shifted_k4_only", (False, False): "neither",
        }[exact_k5, exact_k4]
        totals[result] += 1
        by_gap.setdefault(last - first - pitch, Counter())[result] += 1
    return {"adjacent_edges": sum(totals.values()), "outcomes": totals, "outcomes_by_pitch_delta": by_gap}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, required=True, action="append", metavar=("NAME", "FILE"))
    args = parser.parse_args()
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = records.get(name)
        if not record or record["licence"] != "CC0":
            parser.error("sample must be present in the public CC0 provenance")
        data = Path(filename).read_bytes()
        digest = sha256(data).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("public sample SHA-256 mismatch")
        info, payload = independent_strips(data)
        width, height = info["width"], info["height"]
        if width <= 6 or startup_zeros(payload) != 39:
            raise ValueError("unexpected width or literal marker")
        print(json.dumps({"sample": name, "sha256": digest, "width": width, "height": height,
                          **contrast(payload, width, height)}, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
