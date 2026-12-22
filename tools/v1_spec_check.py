#!/usr/bin/env python3
"""Decode compressed ORF files from specs/V1.md section S0 alone, and print aggregates.

Written by an AI agent that was given only the text of that section and three input
files, with no decoder code and no expected hashes (lead #1414). It is kept as written,
as a second implementation to compare with samples/conformance-compressed.csv. It
writes no files. Standard library only.
"""
import argparse
import array
import hashlib
import struct
import sys

SIZES = {1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 6: 1, 7: 1, 8: 2, 9: 4, 10: 8, 11: 4, 12: 8, 13: 4}


def parse(buf):
    e = {b'II': '<', b'MM': '>'}[buf[:2]]
    magic = struct.unpack_from(e + 'H', buf, 2)[0]
    assert magic in (42, 0x4F52, 0x5352), hex(magic)
    todo = [struct.unpack_from(e + 'I', buf, 4)[0]]
    seen = set()
    dirs = []
    while todo:
        off = todo.pop(0)
        if off == 0 or off in seen:
            continue
        seen.add(off)
        n = struct.unpack_from(e + 'H', buf, off)[0]
        tags = {}
        for i in range(n):
            p = off + 2 + 12 * i
            tag, typ, cnt = struct.unpack_from(e + 'HHI', buf, p)
            if tag not in (0x100, 0x101, 0x103, 0x111, 0x117, 0x14A):
                continue
            size = SIZES[typ] * cnt
            vp = p + 8 if size <= 4 else struct.unpack_from(e + 'I', buf, p + 8)[0]
            fmt = {3: 'H', 4: 'I', 13: 'I'}[typ]
            tags[tag] = list(struct.unpack_from(e + str(cnt) + fmt, buf, vp))
        todo.extend(tags.get(0x14A, []))
        todo.append(struct.unpack_from(e + 'I', buf, off + 2 + 12 * n)[0])
        dirs.append(tags)
    best = max((d for d in dirs if 0x117 in d), key=lambda d: sum(d[0x117]))
    W, H = best[0x100][0], best[0x101][0]
    payload = b''.join(buf[o:o + c] for o, c in zip(best[0x111], best[0x117]))
    print('byteorder %s magic %#x dirs %d strips %d payload %d compression %s' % (
        buf[:2].decode(), magic, len(dirs), len(best[0x111]), len(payload), best.get(0x103)))
    return W, H, payload


def decode(path):
    with open(path, 'rb') as f:
        buf = f.read()
    print('input sha256', hashlib.sha256(buf).hexdigest())
    W, H, payload = parse(buf)
    del buf
    total = len(payload) * 8
    # header: zeros, one bit, 16 more bits
    i = 0
    while payload[i] == 0:
        i += 1
    start = i * 8 + (8 - payload[i].bit_length()) + 1 + 16
    data = payload + bytes(64)
    pos = start >> 2 >> 3 << 2  # 32-bit aligned byte position
    acc = int.from_bytes(data[pos:pos + 8], 'big')
    pos += 8
    n = 64 - (start - (pos - 8) * 8)
    acc &= (1 << n) - 1

    sha = hashlib.sha256()
    vmin, vmax = 1 << 30, -(1 << 30)
    prev2 = prev1 = None
    maxk = 0
    bad_marker = 0
    from_bytes = int.from_bytes
    for y in range(H):
        row = [0] * W
        ks = [4, 4]
        runs = [0, 0]
        states = [0, 0]
        for x in range(W):
            lane = x & 1
            k = ks[lane]
            if n < 32:
                acc = ((acc & ((1 << n) - 1)) << 32) | from_bytes(data[pos:pos + 4], 'big')
                pos += 4
                n += 32
            n -= 3
            side = (acc >> n) & 7
            z = (acc >> (n - 12)) & 0xFFF
            if z:
                q = 12 - z.bit_length()
                n -= q + 1
            else:
                n -= 12
                b = 15 - k
                n -= b
                q = (acc >> n) & ((1 << b) - 1)
                n -= 1
                if not (acc >> n) & 1 or q < 12:
                    bad_marker += 1
            n -= k
            m = (q << k) | ((acc >> n) & ((1 << k) - 1))

            run = runs[lane] + 1 if m <= 16 else 0
            runs[lane] = run
            if run >= 3:
                nk = m.bit_length()
                if nk < 2:
                    nk = 2
            else:
                nk = m.bit_length() - 2
                if nk < 4:
                    nk = 4
            ks[lane] = nk
            if nk > maxk:
                maxk = nk
                if nk > 12:
                    raise ValueError('k=%d at row %d col %d' % (nk, y, x))

            t = ~m if side & 4 else m
            st = states[lane]
            h = st + t
            diff = 4 * h + (side & 3)
            states[lane] = (3 * h + st) >> 5

            if y < 2:
                pred = row[x - 2] if x >= 2 else 0
            elif x < 2:
                pred = prev2[x]
            else:
                w = row[x - 2]
                nn = prev2[x]
                nw = prev2[x - 2]
                lo, hi = (w, nn) if w < nn else (nn, w)
                if nw >= hi:
                    pred = lo
                elif nw <= lo:
                    pred = hi
                elif -32 <= w - nw <= 32 and -32 <= nn - nw <= 32:
                    pred = (w + nn) >> 1
                else:
                    pred = w + nn - nw
            row[x] = pred + diff
        lo, hi = min(row), max(row)
        if lo < vmin:
            vmin = lo
        if hi > vmax:
            vmax = hi
        if lo < 0 or hi > 65535:
            raise ValueError('value out of u16 range at row %d: %d %d' % (y, lo, hi))
        a = array.array('H', row)
        if sys.byteorder == 'big':
            a.byteswap()
        sha.update(a.tobytes())
        prev2, prev1 = prev1, row
        if pos > len(payload) + 16:
            raise ValueError('ran past payload at row %d' % y)

    consumed = pos * 8 - n
    left = total - consumed
    tail_ok = None
    if 0 <= left <= 64:
        tail = int.from_bytes(payload, 'big') if False else None
        tail_ok = all((payload[b >> 3] >> (7 - (b & 7))) & 1 for b in range(consumed, total))
    print('W %d H %d min %d max %d' % (W, H, vmin, vmax))
    print('output sha256', sha.hexdigest())
    print('bits left %d all ones %s maxk %d bad_escapes %d' % (left, tail_ok, maxk, bad_marker))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('file', help='a compressed ORF file')
    decode(parser.parse_args(argv).file)


if __name__ == '__main__':
    main()
