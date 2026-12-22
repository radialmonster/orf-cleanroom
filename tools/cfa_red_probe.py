#!/usr/bin/env python3
"""Which non-green Bayer site is red: compare raw values with the camera's own preview.

For each chroma block of the preview, Cr - Cb is correlated with (R - B) / (R + B) of the
raw values over the same fraction of the frame, R and B at the sites Exif CFAPattern
declares. Uncompressed files only. A control shuffles the preview blocks.
Prints aggregates only and writes no file.
Usage: python -I -B tools/cfa_red_probe.py FILE [FILE ...]
"""
import argparse
import hashlib
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'decoder'))
import orf_decode  # noqa: E402
from cfa_order_probe import declared_pattern  # noqa: E402
from jpeg_chroma_dc import largest_preview  # noqa: E402


def correlation(a, b):
    """Pearson correlation, or None if either side is constant."""
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((y - mb) ** 2 for y in b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (va * vb) ** 0.5 if va and vb else None


def site_blocks(rows, width, height, pattern, across, down):
    """(R - B) / (R + B) per block of an across x down grid; rows is an iterable of rows."""
    sites = {colour: divmod(pattern.index(colour), 2) for colour in (0, 2)}
    total = {colour: [0] * (across * down) for colour in (0, 2)}
    count = {colour: [0] * (across * down) for colour in (0, 2)}
    edges = [2 * (i * width // across // 2) for i in range(across + 1)]
    for y, row in enumerate(rows):
        base = y * down // height * across
        for colour, (dy, dx) in sites.items():
            if y & 1 != dy:
                continue
            for i in range(across):
                values = row[edges[i] + dx:edges[i + 1]:2]
                total[colour][base + i] += sum(values)
                count[colour][base + i] += len(values)
    out = []
    for r, nr, b, nb in zip(total[0], count[0], total[2], count[2]):
        red, blue = r / max(nr, 1), b / max(nb, 1)
        out.append((red - blue) / (red + blue) if red + blue else 0.0)
    return out


def measure(path):
    """(sha256, model, correlation, shuffled correlation) or a reason string."""
    with open(path, 'rb') as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    pattern = declared_pattern(data)
    preview = largest_preview(data)
    if pattern is None or preview is None or len(preview[2]) != 3:
        return digest, 'no pattern or preview'
    decoded = orf_decode.decode_file(path)
    if decoded.get('variant') != 'V0':
        return digest, 'not an uncompressed file'
    w, h, packing = decoded['width'], decoded['height'], decoded['packing']
    across, down, cb = preview[2][1]
    cr = preview[2][2][2]
    payload = orf_decode.Payload(path)
    size = orf_decode.row_bytes(packing, w)
    with open(path, 'rb') as f:
        def rows():
            for y in range(h):
                raw = payload.read(f, orf_decode.stored_row(y, h, decoded['row_layout']) * size, size)
                yield orf_decode.unpack_row(packing, decoded['order'], raw, w)[0]
        ratio = site_blocks(rows(), w, h, pattern, across, down)
    chroma = [r - b for r, b in zip(cr, cb)]
    shuffled = chroma[:]
    random.Random(0).shuffle(shuffled)
    return digest, decoded['model'], correlation(ratio, chroma), correlation(ratio, shuffled)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('files', nargs='+')
    for path in parser.parse_args(argv).files:
        found = measure(path)
        if len(found) == 2 or found[2] is None:
            print(found[0][:16], found[-1] if len(found) == 2 else 'constant')
        else:
            print(found[0][:16], found[1], 'correlation %+.3f shuffled %+.3f' % found[2:], flush=True)


if __name__ == '__main__':
    main()
