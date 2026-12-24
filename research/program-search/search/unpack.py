"""Unpack stored words with the parser given in the task (unchanged). Usage: unpack.py OUTDIR FILE..."""
import struct, sys, os, array

OCTETS = tuple(format(i, '08b') for i in range(256))


def read_container(data):
    order = {b'II': '<', b'MM': '>'}[data[:2]]
    start = struct.unpack_from(order + 'I', data, 4)[0]
    tags = {}
    for i in range(struct.unpack_from(order + 'H', data, start)[0]):
        tag, kind, count, value = struct.unpack_from(order + 'HHI4s', data, start + 2 + 12 * i)
        if tag not in (0x100, 0x101, 0x111, 0x117):
            continue
        code = {3: 'H', 4: 'I'}[kind]
        size = struct.calcsize(code) * count
        raw = value if size <= 4 else data[struct.unpack(order + 'I', value)[0]:][:size]
        tags[tag] = struct.unpack_from('%s%d%s' % (order, count, code), raw)
    payload = b''.join(data[o:o + n] for o, n in zip(tags[0x111], tags[0x117]))
    return tags[0x100][0], tags[0x101][0], payload  # width, height, compressed bytes


def words(payload, width, height):
    """Yield (three leading bits, long-form flag, m) for every word, row by row."""
    zeros = 0
    for byte in payload:
        if byte:
            zeros += 8 - byte.bit_length()
            break
        zeros += 8
    pos = zeros + 1 + 16
    base, bits = -1, ''
    for _ in range(height):
        if base < 0 or pos + 31 * width > base + len(bits):
            base = 8 * (pos // 8)
            bits = ''.join(map(OCTETS.__getitem__, payload[pos // 8:pos // 8 + max(1 << 20, 4 * width + 1)]))
        sizes, runs = [4, 4], [0, 0]
        for x in range(width):
            lane = x & 1
            k = sizes[lane]
            p = pos - base
            one = bits.find('1', p + 3, p + 15)
            if one < 0:
                field = int(bits[p + 15:p + 31], 2)
                q = field >> (k + 1)
                r, long_form = field & ((1 << k) - 1), 1
                pos += 31
            else:
                q, end = one - (p + 3), one + 1 + k
                r, long_form = int(bits[one + 1:end], 2), 0
                pos = base + end
            m = (q << k) | r
            yield int(bits[p:p + 3], 2), long_form, m
            runs[lane] = runs[lane] + 1 if m <= 16 else 0
            sizes[lane] = max(2, m.bit_length()) if runs[lane] >= 3 else max(4, m.bit_length() - 2)


outdir = sys.argv[1]
for path in sys.argv[2:]:
    data = open(path, 'rb').read()
    w, h, payload = read_container(data)
    out = array.array('I', [w, h])
    out.extend(m | (lead << 24) | (lf << 27) for lead, lf, m in words(payload, w, h))
    name = os.path.splitext(os.path.basename(path))[0]
    with open(os.path.join(outdir, name + '.w'), 'wb') as f:
        out.tofile(f)
    print(name, w, h, len(payload), flush=True)
