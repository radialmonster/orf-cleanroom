#!/usr/bin/env python3
"""Measure the literal ImageProcessing 0600/0606 arithmetic in lead #1118.

Read SHORT/count-four arrays in stored order and test 0600 == 0606//4.
Report tuples and remainders only; do not infer units, CFA order or sample
black levels. Exact retained public CC0 hashes are required. No writes,
network, decoded data or fitted component permutation.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from orf_active_area import maker_note, olympus_tags


def compare(a, b):
    if a[:2] != (3, 4) or b[:2] != (3, 4):
        raise ValueError('expected_SHORT_count_four')
    lower, upper = a[3], b[3]
    return dict(tag_0600=list(lower), tag_0606=list(upper),
                floor_matches=sum(x == y // 4 for x, y in zip(lower, upper)),
                components=4, remainders=[y - 4*x for x, y in zip(lower, upper)])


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
        tags = olympus_tags(maker_note(data))['image_processing']
        print(json.dumps(dict(name=name, sha256=digest,
                              **compare(tags[0x0600], tags[0x0606])), sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
