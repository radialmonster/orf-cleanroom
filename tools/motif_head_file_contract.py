"""Necessary whole-strip count test for two explicit global motif-head contracts.

Ordinary: only capped-k5 words. Literal-priority: whenever the current cursor
starts six complete 100xxxxx octets, consume six eight-bit fields instead.
Start just after the literal startup marker; no other header, resets or side
bits. Hypothesize one candidate unit per TIFF-declared stored site. At N allow
0..7 arbitrary fill bits as a generous necessary condition; a pass does not
identify a codec, values, predictor, physical row origin or marker semantics.
Hash-gated public CC0 inputs; read files, print aggregates, no writes/network.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from motif_interior_probe import motif_positions
from strip_start_audit import independent_strips, startup_zeros


TOKEN = r"(?:0{0,11}1[01]{5}|0{12}[01]{12})"
BATCH_WORDS = 64
BATCH = re.compile(TOKEN + "{" + str(BATCH_WORDS) + "}")


def scan(bits, origin, sites, literal_starts=(), literal_priority=False, fast=True):
    position, units, selected, index = origin, 0, 0, 0
    target_end = origin if sites == 0 else None
    while position < len(bits):
        if literal_priority:
            while index < len(literal_starts) and literal_starts[index] < position:
                index += 1
            if index < len(literal_starts) and literal_starts[index] == position:
                if units < sites <= units + 6:
                    target_end = position + 8 * (sites - units)
                units += 6
                position += 48
                selected += 1
                continue
            limit = literal_starts[index] if index < len(literal_starts) else len(bits)
        else:
            limit = len(bits)
        # A batch cannot cross a literal candidate or the requested N boundary.
        if fast and (target_end is not None or units + BATCH_WORDS < sites):
            matched = BATCH.match(bits, position, limit)
            if matched is not None:
                position = matched.end()
                units += BATCH_WORDS
                continue
        end = word_end(bits, position)
        if end is None:
            break
        position = end
        units += 1
        if units == sites:
            target_end = position
    tail = None if target_end is None else len(bits) - target_end
    compatible = tail is not None and 0 <= tail <= 7
    return {"complete_units": units, "units_minus_declared_sites": units - sites,
            "literal_heads_selected": selected, "end_after_N": target_end,
            "bits_after_N": tail, "last_complete_endpoint": position,
            "residual_bits": len(bits) - position,
            "count_and_byte_fill_compatible": compatible,
            "exact_N_endpoint": tail == 0,
            "all_ones_byte_fill": compatible and "0" not in bits[target_end:]}


def measure(payload, origin, sites, fast=True):
    bits = "".join(OCTETS[b] for b in payload)
    starts = motif_positions(payload, origin, len(bits))
    return {"literal_starts_available": len(starts),
            "ordinary": scan(bits, origin, sites, fast=fast),
            "literal_priority": scan(bits, origin, sites, starts, True, fast)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, action="append", required=True, metavar=("NAME", "FILE"))
    parser.add_argument("--no-batch", action="store_true", help="verify by walking every ordinary word separately")
    args = parser.parse_args()
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = records.get(name)
        if record is None or record.get("licence") != "CC0":
            parser.error("retained public CC0 provenance required")
        raw = Path(filename).read_bytes()
        digest = sha256(raw).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("retained public sample hash mismatch")
        geometry, payload = independent_strips(raw)
        zeros = startup_zeros(payload)
        if zeros not in (39, 47):
            raise ValueError("unexpected literal startup")
        sites = geometry["width"] * geometry["height"]
        print(json.dumps({"sample": name, "sha256": digest,
                          "width": geometry["width"], "height": geometry["height"],
                          "declared_sites": sites, "origin": zeros + 1,
                          "payload_bits": 8 * len(payload),
                          "batched": not args.no_batch,
                          **measure(payload, zeros + 1, sites, fast=not args.no_batch)}, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
