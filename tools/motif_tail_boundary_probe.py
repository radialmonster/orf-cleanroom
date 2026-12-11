#!/usr/bin/env python3
"""Compare fixed candidate parses after the #1051 W*H boundary.

The original block walker fixes the start of the tail. Compare literal and
capped k=4/5 at the strip end and at the start of its maximal terminal-one
run, without searching for a fit. The second interval is unscored if empty
or if no ones are removed. These are conditional endpoints, not padding,
physical framing or decoded values. Public CC0 provenance is verified by
the caller; file contents must match the named SHA-256.
"""
import argparse
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from motif_block_walk import MAX_BYTES, walk
from motif_interior_probe import interior
from strip_start_audit import independent_strips

READINGS = (("literal_k4", 4, False), ("literal_k5", 5, False),
            ("capped_k4", 4, True), ("capped_k5", 5, True))


def terminal_ones(payload):
    """Length of the maximal all-one suffix of the declared payload."""
    length = 0
    for b in reversed(payload):
        if b == 255:
            length += 8
        else:
            zeros = b ^ 255
            return length + (zeros & -zeros).bit_length() - 1
    return length


def parse_interval(payload, start, end):
    results = {}
    for name, k, capped in READINGS:
        r = interior(payload, start, end, k, capped)
        r["unconsumed_bits"] = 0 if r["endpoint"] else end - r["word_start"]
        results[name] = r
    return {"end": end, "bits": end - start, "readings": results}


def tails(payload, start):
    end = 8 * len(payload)
    if not 0 <= start <= end:
        raise ValueError("tail_outside_payload")
    run = terminal_ones(payload)
    cut = end - run
    return {"tail_start": start, "terminal_ones": run,
            "strip_end": parse_interval(payload, start, end) if start < end else None,
            "before_terminal_ones": parse_interval(payload, start, cut) if start < cut < end else None}


def measure(data):
    geometry, payload = independent_strips(data)
    width, height = geometry["width"], geometry["height"]
    r = walk(payload, width, height)
    out = {"W": width, "H": height, "strip_count": geometry["strip_count"],
           "walk_status": r["status"], "blocks_complete": r.get("blocks_complete", 0)}
    if r["status"] != "ok":
        return out
    out.update(tail_bits=r["tail_bits"], tail_ones=r["tail_ones"],
               **tails(payload, r["payload_bits"] - r["tail_bits"]))
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", nargs=3, action="append", required=True,
                        metavar=("PUBLIC_NAME", "SHA256", "FILE"))
    args = parser.parse_args(argv)
    failed = False
    for name, digest, path in args.sample:
        if (not re.fullmatch(r"[A-Za-z0-9_.-]+", name)
                or not re.fullmatch(r"[0-9a-f]{64}", digest)):
            parser.error("invalid public name or SHA-256")
        out = {"name": name, "sha256": digest}
        try:
            with open(path, "rb") as stream:
                data = stream.read(MAX_BYTES + 1)
            if len(data) > MAX_BYTES or hashlib.sha256(data).hexdigest() != digest:
                raise ValueError("size_or_hash")
            out.update(measure(data))
        except (OSError, ValueError, TypeError, IndexError, KeyError) as exc:
            out.update(walk_status="unknown", reason=type(exc).__name__)
            failed = True
        print(json.dumps(out, sort_keys=True), flush=True)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
