#!/usr/bin/env python3
"""Where the picture area starts: fit the camera preview onto the stored values.

For each file the middle 60% of the preview's luma blocks is matched against raw means
over the same areas, searching the centre and scale that maximise the correlation of
neighbouring-block differences. The fitted start (centre - half the declared size) is
compared with MakerNote 0x0612/0x0613, with a centred crop and with 0,0. Compressed
files are read with the unverified decoder. A control pairs the preview with the raw
values of the previous file. Prints aggregates only and writes no file.
Usage: python -I -B tools/crop_start_probe.py FILE FILE [FILE ...]
"""
import argparse
import hashlib
import os
import sys
from array import array

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'decoder'))
import orf_decode  # noqa: E402
from compressed_decode import decode_rows  # noqa: E402
from jpeg_chroma_dc import largest_preview  # noqa: E402
from orf_active_area import maker_note, olympus_tags  # noqa: E402


class Raw:
    """Integral image of the sums of 2x2 cells."""

    def __init__(self, path):
        p = orf_decode.Payload(path)
        w, h = p.sig['payload_w'], p.sig['payload_h']
        self.across = w // 2
        self.sat = [array('d', bytes(8 * (self.across + 1)))]
        held = []

        def take(row):
            held.append(row)
            if len(held) == 2:
                top, bottom = held
                line, running, above = array('d', [0.0]), 0.0, self.sat[-1]
                for i in range(self.across):
                    running += top[2 * i] + top[2 * i + 1] + bottom[2 * i] + bottom[2 * i + 1]
                    line.append(running + above[i + 1])
                self.sat.append(line)
                held.clear()

        with open(path, 'rb') as f:
            if p.sig['size_class'] == 'variable':
                decode_rows(p.read(f, 0, p.nbytes), w, h, take)
            else:
                d = orf_decode.decode_file(path)
                size = orf_decode.row_bytes(d['packing'], w)
                for y in range(h):
                    raw = p.read(f, orf_decode.stored_row(y, h, d['row_layout']) * size, size)
                    take(orf_decode.unpack_row(d['packing'], d['order'], raw, w)[0])

    def at(self, x, y):
        """Integral up to raw position (x, y), interpolated."""
        x = min(max(x / 2, 0.0), self.across - 1e-6)
        y = min(max(y / 2, 0.0), len(self.sat) - 1 - 1e-6)
        i, j = int(x), int(y)
        fx, fy = x - i, y - j
        a, b = self.sat[j], self.sat[j + 1]
        return ((a[i] * (1 - fx) + a[i + 1] * fx) * (1 - fy)
                + (b[i] * (1 - fx) + b[i + 1] * fx) * fy)


def samples(preview, step):
    """(block x, block y, luma difference to the right, difference downward), middle 60%."""
    across, down, luma = preview[2][0]
    out = []
    for by in range(down // 5, 4 * down // 5, step):
        for bx in range(across // 5, 4 * across // 5, step):
            v = luma[by * across + bx]
            out.append((bx, by, luma[by * across + bx + 1] - v, luma[(by + 1) * across + bx] - v))
    return out


def score(raw, points, block, cx, cy, scale, mid):
    """Correlation for a fit: preview position mid maps to raw (cx, cy)."""
    step = block * scale
    ox, oy = cx - mid[0] * scale, cy - mid[1] * scale
    a, b = [], []
    for bx, by, dx, dy in points:
        x, y = ox + bx * step, oy + by * step
        xs, ys = (x, x + step, x + 2 * step), (y, y + step, y + 2 * step)

        def mean(i, j):
            s = raw.at(xs[i + 1], ys[j + 1]) - raw.at(xs[i], ys[j + 1]) - raw.at(xs[i + 1], ys[j]) + raw.at(xs[i], ys[j])
            return max(s, 0.0) ** 0.5

        v = mean(0, 0)
        a.append(mean(1, 0) - v)
        b.append(dx)
        a.append(mean(0, 1) - v)
        b.append(dy)
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    va = sum((v - ma) ** 2 for v in a)
    vb = sum((v - mb) ** 2 for v in b)
    return sum((p - ma) * (q - mb) for p, q in zip(a, b)) / (va * vb) ** 0.5 if va and vb else 0.0


def fit(raw, preview, size, active):
    """(correlation, centre x, centre y, scale) by coordinate search."""
    mid = (preview[0] / 2, preview[1] / 2)
    coarse, fine = samples(preview, 5), samples(preview, 2)
    base = min(active[0] / preview[0], active[1] / preview[1])
    best = max((score(raw, coarse, 8, size[0] / 2 + i, size[1] / 2 + j, base * k, mid),
                size[0] / 2 + i, size[1] / 2 + j, base * k)
               for i in range(-48, 49, 8) for j in range(-48, 49, 8)
               for k in (0.96, 0.98, 1.0, 1.02))
    move = [4.0, 4.0, base * 0.008]
    best = (score(raw, fine, 8, *best[1:], mid),) + best[1:]
    while move[0] >= 0.5:
        improved = False
        for axis in range(3):
            for sign in (-1, 1):
                trial = list(best[1:])
                trial[axis] += sign * move[axis]
                s = score(raw, fine, 8, *trial, mid)
                if s > best[0]:
                    best, improved = (s, *trial), True
        if not improved:
            move = [m / 2 for m in move]
    return best


def declared(data):
    """(left, top, width, height) from ImageProcessing 0x0612..0x0615, or None."""
    note = maker_note(data)
    tags = olympus_tags(note).get('image_processing', {}) if note else {}
    values = [tags.get(t, (0, 0, b'', None))[3] for t in (0x0612, 0x0613, 0x0614, 0x0615)]
    if any(v is None for v in values):
        return None
    return tuple(v[0] if isinstance(v, tuple) else v for v in values)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('files', nargs='+')
    paths = parser.parse_args(argv).files
    previous = None
    for path in paths:
        with open(path, 'rb') as f:
            data = f.read()
        area, preview = declared(data), largest_preview(data)
        name = hashlib.sha256(data).hexdigest()[:16]
        if area is None or preview is None:
            print(name, 'no declared area or preview')
            continue
        left, top, aw, ah = area
        raw = Raw(path)
        size = (2 * raw.across, 2 * (len(raw.sat) - 1))
        r, cx, cy, scale = fit(raw, preview, size, (aw, ah))
        x, y = cx - aw / 2, cy - ah / 2
        choices = {'declared': left, 'centred': (size[0] - aw) / 2, 'zero': 0}
        nearest = min(choices, key=lambda k: abs(x - choices[k]))
        control = ''
        if previous is not None:
            control = ' control %+.3f' % fit(previous, preview, size, (aw, ah))[0]
        print('%s %s corr %+.3f start %.1f,%.1f declared %d,%d centred %.0f,%.0f scale %.4f nearest %s%s' % (
            name, orf_decode.Payload(path).sig['model'], r, x, y, left, top,
            (size[0] - aw) / 2, (size[1] - ah) / 2, scale, nearest, control), flush=True)
        previous = raw
    return 0


if __name__ == '__main__':
    sys.exit(main())
