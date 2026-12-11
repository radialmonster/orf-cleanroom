#!/usr/bin/env python3
"""Classify every literal six-field motif against the fixed #1051 word walk.

q<12 zeros, one, five suffix bits; otherwise twelve zeros and twelve raw bits.
Walk W*H words after the literal leading zero-run and one. Classify motif
starts by candidate word columns <24, >=24, or off-word. A full motif may
cross a word/block boundary; its start assigns it to a block. Blocks are
candidate counts, not physical rows. Report [2,cut) and [cut,H) separately.
Only complete blocks enter region summaries; a partial block is separate.
A fixed 64-KiB block byte shuffle preserves startup bytes and local byte
histograms, then reruns both searches. One draw is descriptive, not a p-value.
Print aggregates only; public CC0 identities must be verified by the caller.
"""
import argparse
import bisect
import hashlib
import json
import os
from pathlib import Path
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capped_prefix_counts import word_end
from strip_start_audit import independent_strips, startup_zeros

MOTIF = re.compile(r'(?=(?:100[01]{5}){6})')
OCTETS = tuple(format(i, '08b') for i in range(256))
SEED = 20261205
CHUNK = 65536
KINDS = ('early', 'late', 'off_word')


def shuffle(payload, marker_bits):
    keep = (marker_bits + 7) // 8
    result = bytearray(payload[:keep])
    rng = random.Random(SEED)
    for at in range(keep, len(payload), CHUNK):
        block = bytearray(payload[at:at + CHUNK])
        rng.shuffle(block)
        result.extend(block)
    return bytes(result)


def summarize(records):
    out = {'blocks': len(records), 'bits': sum(r[2] - r[1] for r in records)}
    for i, kind in enumerate(KINDS, 3):
        out[kind + '_matches'] = sum(r[i] for r in records)
        out[kind + '_blocks'] = sum(r[i] > 0 for r in records)
    out['any_motif_blocks'] = sum(any(r[3:]) for r in records)
    return out


def classify(payload, width, height, cut, records=None):
    zeros = startup_zeros(payload)
    if zeros is None:
        raise ValueError('no_initial_one')
    start = zeros + 1
    bits = ''.join(OCTETS[b] for b in payload)
    positions = [m.start() for m in MOTIF.finditer(bits)]
    j = bisect.bisect_left(positions, start)
    before = j
    pos = start
    blocks = []
    incomplete = False
    for b in range(height):
        begin = pos
        counts = [0, 0, 0]
        for col in range(width):
            end = word_end(bits, pos)
            if end is None:
                incomplete = True
                break
            while j < len(positions) and positions[j] < end:
                kind = (0 if col < 24 else 1) if positions[j] == pos else 2
                counts[kind] += 1
                j += 1
            pos = end
        if incomplete:
            break
        blocks.append([b, begin, pos] + counts)
    if records is not None:
        records.extend(blocks)
    return {'status': 'incomplete' if incomplete else 'ok', 'W': width, 'H': height,
            'cut': cut, 'start_bit': start, 'parsed_end_bit': pos,
            'payload_bits': len(bits), 'tail_bits': len(bits) - pos,
            'blocks_complete': len(blocks), 'motifs_before_start': before,
            'partial_block': None if not incomplete else
            {'block': b, 'complete_words': col, 'bits': pos - begin,
             'matches': dict(zip(KINDS, counts))},
            'motifs_at_or_after_parsed_end': len(positions) - j,
            'body': summarize(blocks[2:]), 'before_cut': summarize(blocks[2:cut]),
            'from_cut': summarize(blocks[cut:])}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--sample', nargs=4, action='append', required=True,
                    metavar=('PUBLIC_NAME', 'SHA256', 'CUT', 'FILE'))
    a = ap.parse_args(argv)
    for name, digest, cutoff, path in a.sample:
        cut = int(cutoff)
        if (not name or not name.isascii() or not name.isprintable()
                or any(c in name for c in '/\\') or not re.fullmatch('[0-9a-f]{64}', digest)):
            ap.error('invalid public identity')
        data = Path(path).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError('input_hash_mismatch')
        g, payload = independent_strips(data)
        if not 2 <= cut < g['height']:
            ap.error('cut must be inside body blocks')
        real = classify(payload, g['width'], g['height'], cut)
        control = shuffle(payload, real['start_bit'])
        null = classify(control, g['width'], g['height'], cut)
        print(json.dumps({'name': name, 'sha256': digest, 'real': real,
                          'block_byte_shuffle': null, 'shuffle_seed': SEED,
                          'shuffle_chunk_bytes': CHUNK}, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
