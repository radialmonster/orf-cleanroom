#!/usr/bin/env python3
"""Test a two-lane candidate grammar against stored W x H and strip fill.

Builds on #197, #338, #951, #961, #1179, #1375 and #1376. This is a
retrospective framing test. Side bits are opaque and row boundaries are
hypotheses. No sample values, predictor or variant assignment are inferred.

Use --cohort DIR with the public files in one directory, or give individual
paths. Only content matching retained CC0 records is measured. Output is
one JSON object per input and a final summary. Nonzero exit on any failure.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from strip_start_audit import independent_strips, startup_zeros

RECORDS = (
    "e-m5-mk-ii-dark-338-provenance.json",
    "om3-flat-338-provenance.json",
    "om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json",
    "om1ii-high-res-bit-depth-24859879-provenance.json",
)
OCTETS = tuple(format(i, "08b") for i in range(256))
FLAT = re.compile(r"(?:[01]{3}1[01]{2})+")


def provenance():
    directory = Path(__file__).resolve().parents[1] / "samples"
    records = {}
    for filename in RECORDS:
        for record in json.loads((directory / filename).read_text(encoding="utf-8")):
            if record["licence"] == "CC0":
                records[record["sha256"]] = record
    return records


def measure(payload, width, height, lanes=2, fast=True, on_word=None):
    """Track physical side-field positions, MSB first. Never resynchronize.

    on_word(row, column, side, m, long_form), if given, receives every word in
    order; side is the three side bits as 0..7, uninterpreted.
    """
    fast = fast and on_word is None
    zeros = startup_zeros(payload)
    if zeros is None:
        raise ValueError("no_start_bit")
    pos = zeros + 1 + 16
    size = 8 * len(payload)
    result = dict(width=width, height=height, start=pos, bits=size)
    escapes = below = above = large = 0

    def stop(reason, row, col):
        return dict(result, status=reason, words=row * width + col, end=pos,
                    remaining=size - pos, escapes=escapes, ones_below=below,
                    ones_above=above, over_ten_bits=large)

    # Every word spans at most 31 bits, including the three side bits.
    # Convert bounded windows once, with enough room for a complete row.
    base = -1
    bits = ""
    for y in range(height):
        if pos + 6 * width * (height - y) > size:
            return stop("insufficient_budget", y, 0)
        if base < 0 or pos + 31 * width > base + len(bits):
            offset = pos // 8
            base = 8 * offset
            chunk = payload[offset:offset + max(1 << 20, 4 * width + 1)]
            bits = "".join(map(OCTETS.__getitem__, chunk))

        widths = [4] * lanes
        runs = [0] * lanes
        x = 0
        while x < width:
            p = pos - base
            # At k=2, q=0 gives m <= 3. If all lanes are already flat,
            # these words cannot change any future width decision.
            if fast and max(widths) == 2:
                match = FLAT.match(bits, p, p + 6 * (width - x))
                if match:
                    span = match.end() - p
                    x += span // 6
                    pos += span
                    continue

            lane = x % lanes
            k = widths[lane]
            if k > 12:
                return stop("width_outside_probe", y, x)
            unary = p + 3
            long_form = False
            one = bits.find("1", unary, unary + 12)
            if one < 0:
                if p + 31 > len(bits):
                    return stop("short_long_form", y, x)
                # 12 zeros, (15-k) quotient bits, one, k remainder bits.
                field = int(bits[unary + 12:p + 31], 2)
                q = field >> (k + 1)
                if q < 12:
                    return stop("short_quotient_in_long_form", y, x)
                if not field & (1 << k):
                    return stop("missing_marker", y, x)
                below += (field >> (k - 1)) & 1
                above += (field >> (k + 1)) & 1
                escapes += 1
                r = field & ((1 << k) - 1)
                large += ((q << k) | r) >= 1024
                long_form = True
                pos += 31
            else:
                q = one - unary
                end = one + 1 + k
                if end > len(bits):
                    return stop("short_suffix", y, x)
                r = int(bits[one + 1:end], 2)
                pos = base + end

            m = (q << k) | r
            if on_word is not None:
                on_word(y, x, int(bits[p:p + 3], 2), m, long_form)
            runs[lane] = runs[lane] + 1 if m <= 16 else 0
            if runs[lane] >= 3:
                widths[lane] = max(2, m.bit_length())
            else:
                widths[lane] = max(4, m.bit_length() - 2)
            x += 1

    tail = size - pos
    if tail > 7 or (payload[-1] + 1) % (1 << tail):
        return stop("bad_fill", height, 0)
    return stop("pass", height, 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path)
    parser.add_argument("--cohort", type=Path, metavar="DIR",
                        help="read every named file from the four provenance lists")
    parser.add_argument("--lanes", type=int, choices=(1, 2, 3), default=2,
                        help="use 1 or 3 for wrong-lag controls")
    parser.add_argument("--scalar", action="store_true", help="disable flat-run skipping")
    args = parser.parse_args()
    if bool(args.paths) == bool(args.cohort):
        parser.error("give paths or --cohort DIR")
    records = provenance()
    paths = args.paths or [args.cohort / r["name"] for r in records.values()]
    seen = set()
    totals = dict(files=len(paths), passed=0, lanes=args.lanes, words=0, rows=0,
                  escapes=0, ones_below=0, ones_above=0, over_ten_bits=0)
    for index, path in enumerate(paths):
        output = dict(index=index, lanes=args.lanes)
        try:
            data = path.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            if digest not in records:
                raise ValueError("unknown_cc0_hash")
            record = records[digest]
            output.update(name=record["name"], sha256=digest, source=record["public_source_url"])
            if digest in seen:
                raise ValueError("duplicate_content")
            seen.add(digest)
            geometry, payload = independent_strips(data)
            if geometry["strip_count"] != 1:
                raise ValueError("requires_single_strip")
            result = measure(payload, geometry["width"], geometry["height"],
                             args.lanes, not args.scalar)
            output.update(result)
            if result["status"] == "pass":
                totals["passed"] += 1
                totals["rows"] += result["height"]
                for key in ("words", "escapes", "ones_below", "ones_above", "over_ten_bits"):
                    totals[key] += result[key]
        except OSError:
            output["status"] = "unreadable"
        except ValueError as exc:
            output["status"] = str(exc)
        print(json.dumps(output, sort_keys=True), flush=True)
    print(json.dumps({"summary_for_passes": totals}, sort_keys=True))
    return int(totals["passed"] != len(paths))


if __name__ == "__main__":
    sys.exit(main())
