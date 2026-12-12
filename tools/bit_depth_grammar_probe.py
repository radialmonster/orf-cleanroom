#!/usr/bin/env python3
"""Compare four fixed candidate grammars on controlled bit-depth inputs.

After the literal initial zeros and one, use q<12 zeros, one, k suffix bits;
twelve zeros instead start an escape with D raw bits. Freeze (k,D) to
(5,12), (5,14), (6,12), (6,14) by default. An explicit list can replace
these pairs. All escape values are accepted for counting;
separately report the first violation of the strict v >= 12*2**k floor.
Only a caller-selected payload prefix is parsed. The entire declared payload
supplies a minimum-bit-budget check for one word per stored site, and optional
caller-supplied active dimensions. These are assumptions, not physical rows,
pixel values, metadata meanings or an identified codec. No fitting or images.
Inputs need verified public CC0 identities and complete SHA-256 values.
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

OCTETS = tuple(format(i, '08b') for i in range(256))
GRAMMARS = ((5, 12), (5, 14), (6, 12), (6, 14))


def scan(bits, start, k, raw_bits):
    """Count complete bounded words; retain only aggregate escape evidence."""
    pos = start
    words = ordinary = escapes = below_floor = 0
    first_bad = None
    lengths = {}
    while pos < len(bits):
        stop = bits.find('1', pos, min(pos + 12, len(bits)))
        escape = stop < 0
        end = pos + 12 + raw_bits if escape else stop + 1 + k
        if end > len(bits):
            break
        length = end - pos
        lengths[length] = lengths.get(length, 0) + 1
        if escape:
            escapes += 1
            if (int(bits[pos + 12:end], 2) >> k) < 12:
                below_floor += 1
                if first_bad is None:
                    first_bad = {'word_index': words, 'payload_bit': pos}
        else:
            ordinary += 1
        pos = end
        words += 1
    return {'words': words, 'ordinary': ordinary, 'escapes': escapes,
            'escapes_below_strict_floor': below_floor,
            'first_strict_floor_violation': first_bad,
            'consumed_through_bit': pos, 'residual_bits': len(bits) - pos,
            'word_length_histogram': lengths}


def minimum_budget(payload_bits, marker_bits, sites, k):
    """Signed remaining budget if every site needs at least k+1 bits."""
    return payload_bits - marker_bits - sites * (k + 1)


def probe(payload, width, height, prefix_bytes, active=None, grammars=GRAMMARS):
    zeros = startup_zeros(payload)
    if zeros is None:
        raise ValueError('no_initial_one')
    start = zeros + 1
    bits = ''.join(OCTETS[b] for b in payload[:prefix_bytes])
    if start > len(bits):
        raise ValueError('prefix_does_not_include_initial_one')
    full_bits = 8 * len(payload)
    hypotheses = []
    for k, raw_bits in grammars:
        result = scan(bits, start, k, raw_bits)
        result.update(k=k, escape_raw_bits=raw_bits,
                      min_bits_per_word=k + 1,
                      stored_minimum_budget_bits=minimum_budget(full_bits, start, width * height, k),
                      active_minimum_budget_bits=None if active is None else
                      minimum_budget(full_bits, start, active[0] * active[1], k))
        hypotheses.append(result)
    return {'stored_dimensions': [width, height],
            'caller_active_dimensions': active,
            'payload_bits': full_bits, 'marker_bits': start,
            'parsed_prefix_bits': len(bits), 'requested_prefix_bytes': prefix_bytes,
            'hypotheses': hypotheses}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix-bytes', required=True, type=int)
    parser.add_argument('--grammar', type=int, nargs=2, action='append',
                        metavar=('SUFFIX_BITS', 'ESCAPE_BITS'),
                        help='replace default pairs with one or more fixed pairs')
    parser.add_argument('--active', type=int, nargs=2, metavar=('WIDTH', 'HEIGHT'),
                        help='optional independently reported active dimensions, not inferred')
    parser.add_argument('--sample', nargs=3, action='append', required=True,
                        metavar=('PUBLIC_NAME', 'SHA256', 'FILE'))
    args = parser.parse_args(argv)
    if args.prefix_bytes < 1 or (args.active is not None and min(args.active) < 1):
        parser.error('prefix and active dimensions must be positive')
    grammars = args.grammar or GRAMMARS
    if any(min(k, raw_bits) < 1 for k, raw_bits in grammars):
        parser.error('grammar widths must be positive')
    for name, digest, path in args.sample:
        if (not name or not name.isascii() or not name.isprintable()
                or any(c in name for c in '/\\') or not re.fullmatch('[0-9a-f]{64}', digest)):
            parser.error('invalid public identity or digest')
        data = Path(path).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError('input_hash_mismatch')
        geometry, payload = independent_strips(data)
        result = probe(payload, geometry['width'], geometry['height'],
                       args.prefix_bytes, args.active, grammars)
        result.update(name=name, sha256=digest, strip_count=geometry['strip_count'])
        print(json.dumps(result, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
