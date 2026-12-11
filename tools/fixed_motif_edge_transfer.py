#!/usr/bin/env python3
"""Apply #1027's unchanged fixed-lattice audit to declared windows and inputs.

Caller supplies a public CC0 identity, complete SHA-256 and a phase fixed
before measurement. No phase/origin search or missing-anchor bridging.
This delegates to the original analyze() with explicit first/count; it does
not add a grammar, physical row interpretation or escape discriminator.
No available edges means no grammar comparison, never a negative outcome.
Print aggregates only. Licence verification is retained by the caller.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixed_motif_edge_budget import analyze, independent_strips


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--first', type=int, required=True)
    ap.add_argument('--count', type=int, required=True)
    ap.add_argument('--sample', nargs=4, action='append', required=True,
                    metavar=('PUBLIC_NAME', 'SHA256', 'PHASE', 'FILE'))
    args = ap.parse_args(argv)
    if args.first < 0 or args.count < 2:
        ap.error('invalid window')
    for name, digest, phase, path in args.sample:
        if (not name or not name.isascii() or not name.isprintable()
                or any(c in name for c in '/\\') or not re.fullmatch('[0-9a-f]{64}', digest)):
            ap.error('invalid public identity')
        data = Path(path).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError('input_hash_mismatch')
        g, payload = independent_strips(data)
        result = analyze(payload, g['width'], int(phase), args.first, args.count)
        print(json.dumps({'name': name, 'sha256': digest, 'width': g['width'],
                          'height': g['height'], 'first': args.first, 'count': args.count,
                          'result': result}, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
