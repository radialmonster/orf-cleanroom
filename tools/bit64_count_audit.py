#!/usr/bin/env python3
"""Audit the frozen bit-64 capped-k5 site count of lead #1130.

Require a 39-zero/one marker and a 24-bit capped word before bit 64.
Count q<12 zeros, one and five suffix bits, or twelve zeros and twelve
arbitrary raw bits, through the exact declared strip end. Report target
and exhaustion separately, plus the bit-40 comparator. No tail convention,
physical sample, value map or codec is inferred. Public CC0 hash-gated
inputs; aggregate output only, with no writes, network or parameter search.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strip_start_audit import independent_strips

# The first one in these twelve bits supplies q; zero denotes the capped branch.
LENGTH = tuple(18 - value.bit_length() if value else 24 for value in range(4096))
ONES = tuple(bin(value).count('1') for value in range(256))


def ones(payload, first, last):
    total = 0
    while first < last and first % 8:
        total += (payload[first // 8] >> (7 - first % 8)) & 1
        first += 1
    byte_end = last // 8
    total += sum(ONES[b] for b in payload[first // 8:byte_end])
    for pos in range(max(first, byte_end * 8), last):
        total += (payload[pos // 8] >> (7 - pos % 8)) & 1
    return total


def scan(payload, sites, nbits=None):
    stop = len(payload) * 8 if nbits is None else nbits
    if sites < 1 or stop < 64 or stop > len(payload) * 8:
        raise ValueError('invalid_target_or_extent')
    if payload[:5] != b'\0\0\0\0\1' or payload[5] or payload[6] >> 4:
        raise ValueError('unexpected_literal_startup')
    padded = payload + bytes(3)
    pos, count = 64, 0
    target = None
    comparator = 40 if sites == 1 else None
    while stop - pos >= 6:
        byte, shift = divmod(pos, 8)
        window = (padded[byte] << 16) | (padded[byte + 1] << 8) | padded[byte + 2]
        prefix = (window >> (12 - shift)) & 4095
        length = LENGTH[prefix]
        if pos + length > stop:
            break
        pos += length
        count += 1
        if count == sites - 1:
            comparator = pos
        if count == sites:
            target = pos
    return dict(payload_bits=stop, declared_sites=sites, complete_words=count,
                excess_words=count-sites, complete_endpoint=pos,
                terminal_bits=stop-pos, terminal_ones=ones(payload, pos, stop),
                target_endpoint=target,
                target_tail_bits=None if target is None else stop-target,
                target_tail_ones=None if target is None else ones(payload, target, stop),
                extra_complete_word=None if target is None else count > sites,
                bit40_target_endpoint=comparator,
                bit40_target_tail_bits=None if comparator is None else stop-comparator)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('provenance', type=Path)
    parser.add_argument('--sample', nargs=2, action='append', required=True,
                        metavar=('PUBLIC_NAME', 'FILE'))
    args = parser.parse_args(argv)
    records = {r['name']: r for r in json.loads(args.provenance.read_text(encoding='utf-8'))}
    for name, filename in args.sample:
        record = records.get(name)
        if record is None or record['licence'] != 'CC0':
            parser.error('sample must have retained public CC0 provenance')
        data = Path(filename).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if digest != record['sha256']:
            raise ValueError('public_sample_hash_mismatch')
        geometry, payload = independent_strips(data)
        result = scan(payload, geometry['width'] * geometry['height'])
        print(json.dumps(dict(name=name, sha256=digest, width=geometry['width'],
                              height=geometry['height'], strip_count=geometry['strip_count'],
                              **result), sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
