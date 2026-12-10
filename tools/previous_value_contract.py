#!/usr/bin/env python3
"""Frozen whole-strip previous-coded-value k contract for #197/#951.

Hypothesis: marker 39 zeros and one; initial k=5; ordinary q<12 zeros,
one and k suffix bits; otherwise twelve zeros and twelve arbitrary raw bits.
Next k=max(5,M.bit_length()-1). No side bits, resets or terminal fill.
Exactly declared W*H words must consume the complete declared strip sequence.
The patent's corrected-error/flatness state is not implemented by this law.
All outputs are aggregates; no pixels, local paths, writes or network access.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from strip_start_audit import independent_strips

SAMPLES = {
    'PA200010.ORF': 'b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4',
    'PA210010.ORF': 'd055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e',
    'PB040041.ORF': '49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f',
    'PA200011.ORF': 'a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3',
    'PB040038.ORF': '6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb',
    'PB040039.ORF': '48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3',
}
DISCOVERY = ('PA200010.ORF', 'PA210010.ORF', 'PB040041.ORF')
COHORTS = {'discovery': DISCOVERY, 'verification': tuple(SAMPLES)}
MARKER = '0'*39 + '1'


def take(data, start, count):
    end = start + count
    value = int.from_bytes(data[start//8:(end+7)//8], 'big')
    return (value >> ((-end) % 8)) & ((1 << count)-1)


def scan(data, count, adaptive=True, nbits=None, collect=False):
    size = len(data)*8 if nbits is None else nbits
    if size < 40 or take(data, 0, 40) != 1:
        return {'status': 'contradiction_marker', 'payload_bits': size}, []
    pos, k, completed = 40, 5, 0
    ordinary = capped = q_sum = suffix_sum = below = 0
    ks, qs = Counter(), Counter()
    ledger, truncation = [], None
    while completed < count:
        start = pos
        available = min(12, size-pos)
        prefix = take(data, pos, available) if available else 0
        q = available-prefix.bit_length() if prefix else available
        if q < 12 and not prefix:
            stage = 'unary'
            end = size+1
        elif q == 12:
            stage = 'escape'
            end = pos+24
        else:
            stage = 'suffix'
            end = pos+q+1+k
        if end > size:
            truncation = {'word_index': completed, 'word_start': start,
                          'examined_position': size, 'stage': stage}
            break
        if q == 12:
            value = take(data, pos+12, 12)
            capped += 1
            below += value < (12 << k)
        else:
            value = (q << k) + take(data, pos+q+1, k)
            ordinary += 1
            q_sum += q
            suffix_sum += k
        ks[k] += 1
        qs[q] += 1
        if collect:
            ledger.append((start, end, value, k))
        completed += 1
        pos = end
        k = max(5, value.bit_length()-1) if adaptive else 5
    assert pos == 40 + ordinary + q_sum + suffix_sum + 24*capped
    # Count the actual unread suffix, including a rejected incomplete word.
    boundary = min(size, (pos+7)//8*8)
    tail_ones = sum((data[b//8] >> (7-b%8)) & 1 for b in range(pos,boundary))
    byte_end = size//8
    tail_ones += sum(byte.bit_count() if hasattr(int, 'bit_count') else bin(byte).count('1')
                     for byte in data[boundary//8:byte_end])
    if boundary < size and size % 8:
        tail_ones += sum((data[b//8] >> (7-b%8)) & 1 for b in range(byte_end*8,size))
    tail = size-pos
    status = ('contradiction_truncated_' + truncation['stage'] if truncation else
              'strict_pass' if tail == 0 else 'contradiction_tail')
    return {'status': status, 'payload_bits': size, 'target_words': count,
            'complete_words': completed, 'ordinary_words': ordinary,
            'capped_words': capped, 'ordinary_q_sum': q_sum,
            'ordinary_suffix_bits': suffix_sum, 'complete_endpoint': pos,
            'unread_bits': tail, 'unread_ones': tail_ones,
            'escape_below_patent_minimum': below,
            'k_histogram': dict(sorted(ks.items())),
            'q_histogram': dict(sorted(qs.items())),
            'first_truncation': truncation, 'next_k': k}, ledger


def encode(values):
    pieces, ledger, pos, k = [MARKER], [], 40, 5
    for value in values:
        q = value >> k
        if q < 12:
            word = '0'*q + '1' + format(value & ((1 << k)-1), '0%db' % k)
        else:
            if value >= 4096:
                raise ValueError('raw branch needs twelve-bit value')
            word = '0'*12 + format(value, '012b')
        ledger.append((pos,pos+len(word),value,k))
        pos += len(word)
        pieces.append(word)
        k = max(5,value.bit_length()-1)
    return ''.join(pieces), ledger


def pack(bits):
    padded = bits+'0'*(-len(bits)%8)
    return bytes(int(padded[i:i+8],2) for i in range(0,len(padded),8))


def reference(bits, count):
    """Independent per-bit synthetic reader, never used on camera inputs."""
    pos, k, ledger = 40, 5, []
    for _ in range(count):
        start, q = pos, 0
        while pos < len(bits) and bits[pos] == '0' and q < 12:
            pos += 1
            q += 1
        width = 12 if q == 12 else k
        if q < 12:
            if pos == len(bits):
                break
            pos += 1
        if pos+width > len(bits):
            break
        value = int(bits[pos:pos+width],2)
        if q < 12:
            value += q << k
        pos += width
        ledger.append((start,pos,value,k))
        k = max(5,value.bit_length()-1)
    return ledger


def synthetic():
    fixtures = {'equivalent_small': [0,1,2,31]*16,
                'alternating': [0,4095]*32,
                'all_d12': list(range(4096)),
                'unclipped_ordinary': [4095,8000,16000,1]}
    results = []
    for name, values in fixtures.items():
        bits, truth = encode(values)
        data = pack(bits)
        report, actual = scan(data,len(values),nbits=len(bits),collect=True)
        wrong, fixed = scan(data,len(values),False,nbits=len(bits),collect=True)
        assert actual == truth == reference(bits,len(values))
        assert report['status'] == 'strict_pass'
        if name == 'alternating':
            assert fixed != truth
        truncated, short = scan(pack(bits[:-1]),len(values),nbits=len(bits)-1,collect=True)
        assert short == truth[:-1]
        assert truncated['first_truncation'] is not None
        results.append({'fixture': name, 'words': len(values), 'bits': len(bits),
                        'adaptive_matches_truth': actual == truth,
                        'fixed_matches_truth': fixed == truth,
                        'adaptive': report, 'fixed': wrong,
                        'truncated_last_word': truncated})
    return {'status':'synthetic_checks_passed','fixtures':results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--phase',required=True,choices=('synthetic',)+tuple(COHORTS))
    parser.add_argument('--sample',nargs=2,action='append',metavar=('NAME','PATH'))
    args = parser.parse_args()
    if args.phase == 'synthetic':
        print(json.dumps(synthetic(),sort_keys=True))
        return 0
    inputs = dict(args.sample or [])
    if set(inputs) != set(COHORTS[args.phase]) or len(inputs) != len(args.sample or []):
        parser.error('exact declared cohort required')
    failed = False
    for name in COHORTS[args.phase]:
        row = {'name':name,'sha256':SAMPLES[name]}
        try:
            with open(inputs[name],'rb') as stream:
                data = stream.read()
            if hashlib.sha256(data).hexdigest() != SAMPLES[name]:
                raise ValueError('hash_mismatch')
            geometry,payload = independent_strips(data)
            n = geometry['width']*geometry['height']
            row.update(status='measured',width=geometry['width'],height=geometry['height'],
                       strip_count=geometry['strip_count'],payload_bits=len(payload)*8)
            row['adaptive'] = scan(payload,n)[0]
            row['fixed5'] = scan(payload,n,False)[0]
        except (OSError,ValueError,IndexError,KeyError,TypeError) as exc:
            row.update(status='unknown',reason=type(exc).__name__)
            failed = True
        print(json.dumps(row,sort_keys=True),flush=True)
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
