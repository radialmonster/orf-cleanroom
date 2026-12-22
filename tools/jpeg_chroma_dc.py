#!/usr/bin/env python3
"""Read the block averages (DC terms) of a baseline JPEG: a 1/8 scale picture in memory.

Written from the public standard ITU-T T.81 (sequential DCT, Huffman coding), from memory
of that standard; no other reader's code was used. Used to compare raw values with the
camera's own preview. Prints sizes only and writes no file.
Unlike tools/jpeg_dc.py (luma only), this returns all three components.
Usage: python -I -B tools/jpeg_chroma_dc.py FILE [FILE ...]
"""
import argparse
import struct


def _huffman(counts, symbols):
    """(length, code) -> symbol, built as in T.81 Annex C."""
    table, code, k = {}, 0, 0
    for length in range(1, 17):
        for _ in range(counts[length - 1]):
            table[length, code] = symbols[k]
            code += 1
            k += 1
        code <<= 1
    return table


def decode_dc(data, start=0):
    """Decode the JPEG at data[start:]. Returns (width, height, planes, end).

    planes is a list of (across, down, values) per component, one value per 8x8 block:
    the block's mean sample. `end` is the offset after the end-of-image marker.
    Raises ValueError for anything that is not a baseline, single-scan JPEG.
    """
    if data[start:start + 2] != b'\xff\xd8':
        raise ValueError('no start of image')
    pos, quant, huff, frame, restart = start + 2, {}, {}, None, 0
    while True:
        if pos + 4 > len(data) or data[pos] != 0xFF:
            raise ValueError('bad marker')
        marker = data[pos + 1]
        if marker == 0xFF:
            pos += 1
            continue
        size = struct.unpack_from('>H', data, pos + 2)[0]
        body = data[pos + 4:pos + 2 + size]
        pos += 2 + size
        if marker == 0xDB:
            i = 0
            while i < len(body):
                wide, ident = body[i] >> 4, body[i] & 15
                quant[ident] = struct.unpack_from('>H', body, i + 1)[0] if wide else body[i + 1]
                i += 1 + 64 * (wide + 1)
        elif marker == 0xC4:
            i = 0
            while i < len(body):
                counts = body[i + 1:i + 17]
                total = sum(counts)
                huff[body[i] >> 4, body[i] & 15] = _huffman(counts, body[i + 17:i + 17 + total])
                i += 17 + total
        elif marker in (0xC0, 0xC1):
            if body[0] != 8:
                raise ValueError('not 8-bit')
            height, width = struct.unpack_from('>HH', body, 1)
            frame = [(body[6 + 3 * i], body[7 + 3 * i] >> 4, body[7 + 3 * i] & 15, body[8 + 3 * i])
                     for i in range(body[5])]
        elif 0xC2 <= marker <= 0xCF and marker != 0xC8:
            raise ValueError('not a baseline frame')
        elif marker == 0xDD:
            restart = struct.unpack_from('>H', body)[0]
        elif marker == 0xDA:
            break
    if frame is None or body[0] != len(frame):
        raise ValueError('not a single interleaved scan')
    tables = {body[1 + 2 * i]: (body[2 + 2 * i] >> 4, body[2 + 2 * i] & 15) for i in range(body[0])}
    hmax = max(f[1] for f in frame)
    vmax = max(f[2] for f in frame)
    mx = (width + 8 * hmax - 1) // (8 * hmax)
    my = (height + 8 * vmax - 1) // (8 * vmax)
    planes = [(mx * h, my * v, [0] * (mx * h * my * v)) for _, h, v, _ in frame]

    buf, have = 0, 0

    def bit():
        nonlocal buf, have, pos
        if not have:
            byte = data[pos]
            if byte == 0xFF:
                if data[pos + 1] != 0:
                    raise ValueError('marker inside entropy data')
                pos += 1
            pos += 1
            buf, have = byte, 8
        have -= 1
        return (buf >> have) & 1

    def bits(n):
        value = 0
        for _ in range(n):
            value = value << 1 | bit()
        return value

    def symbol(table):
        code = 0
        for length in range(1, 17):
            code = code << 1 | bit()
            found = table.get((length, code))
            if found is not None:
                return found
        raise ValueError('unused Huffman code')

    last = [0] * len(frame)
    for unit in range(mx * my):
        if restart and unit and unit % restart == 0:
            have = 0
            if data[pos] != 0xFF or not 0xD0 <= data[pos + 1] <= 0xD7:
                raise ValueError('missing restart marker')
            pos += 2
            last = [0] * len(frame)
        uy, ux = divmod(unit, mx)
        for c, (ident, h, v, q) in enumerate(frame):
            dc, ac = huff[0, tables[ident][0]], huff[1, tables[ident][1]]
            for by in range(v):
                for bx in range(h):
                    n = symbol(dc)
                    value = bits(n)
                    if n and value < 1 << (n - 1):
                        value -= (1 << n) - 1
                    last[c] += value
                    k = 1
                    while k < 64:
                        s = symbol(ac)
                        if s & 15:
                            k += (s >> 4) + 1
                            bits(s & 15)
                        elif s == 0xF0:
                            k += 16
                        else:
                            break
                    planes[c][2][(uy * v + by) * mx * h + ux * h + bx] = last[c] * quant[q] / 8 + 128
    if data[pos:pos + 2] != b'\xff\xd9':
        raise ValueError('data left before end of image')
    return width, height, planes, pos + 2


def largest_preview(data):
    """The largest baseline JPEG found anywhere in the file, decoded, or None."""
    found, at = [], data.find(b'\xff\xd8\xff')
    while at >= 0:
        size, pos = None, at + 2
        while pos + 9 < len(data) and data[pos] == 0xFF and data[pos + 1] != 0xDA:
            if data[pos + 1] == 0xC0:
                height, width = struct.unpack_from('>HH', data, pos + 5)
                size = width * height
            pos += 2 + struct.unpack_from('>H', data, pos + 2)[0] if data[pos + 1] != 0xFF else 1
        if size:
            found.append((size, at))
        at = data.find(b'\xff\xd8\xff', at + 2)
    for _, at in sorted(found, reverse=True):
        try:
            return decode_dc(data, at)
        except (ValueError, KeyError, IndexError, struct.error):
            continue
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('files', nargs='+')
    for path in parser.parse_args(argv).files:
        with open(path, 'rb') as f:
            found = largest_preview(f.read())
        if found is None:
            print('no baseline preview')
        else:
            print('preview %dx%d, block grids %s' % (found[0], found[1], [p[:2] for p in found[2]]))


if __name__ == '__main__':
    main()
