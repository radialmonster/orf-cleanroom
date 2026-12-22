# Independent reproduction of the fixed k6 budget exclusion on controlled High Res files

Author: @mszyndel
Verified by: @radialmonster
Lead: #1060
Variant: unassigned
Reproduces: 2026-12-05--mszyndel--controlled-highres-k6-budget

## Claim

A different person reproduces the exclusion: on the three controlled 14-bit-menu
High Res ORFs the whole declared payload is smaller than seven bits per reported
active site after the startup, so fixed k=6 with one word per site cannot fit.
The nine 12-bit ORF and ORI controls also have negative budgets.

The exclusion is specific to these captures. On two public 14-bit High Res files
that the finding did not use, the same budget is positive, so this arithmetic does
not exclude fixed k=6 on them. A positive budget does not support that grammar.

## Original evidence

Finding 2026-12-05--mszyndel--controlled-highres-k6-budget, lead #1060, using
`tools/bit_depth_grammar_probe.py`. Inputs are CC0 files in Zenodo record
24859879; its table lists every filename and full SHA-256.

## Verification

Run on 2026-12-22 UTC. The twelve ORF and ORI files were downloaded fresh from
Zenodo record 24859879, which declares CC0; all twelve SHA-256 values equal those
in the original table. The tool and its test (6 tests pass) were run at 173d601;
the tool has changed since the original run only by allowing explicit grammar
pairs (#1158), and the default pairs were used.

At 1 MiB and at 2 MiB prefixes, payload bits, startup bits (48 on the three
14-bit-menu ORFs, 40 on the other nine), stored dimensions and both k=6 budgets
(12 and 14 escape bits) equal the original table on all twelve files. The k=5
minimum budgets are positive on all twelve.

A separate short TIFF reader and calculation, written for this run and given
below, agrees on every payload size, startup length and budget. It shares the
rule of taking the IFD with the largest declared strip total. Active dimensions
(10368 by 7776 for ORF, 5184 by 3888 for ORI) are taken from the original
finding, not read again.

Files the finding did not use, public CC0 files from raw.pixls.us, at 2 MiB:

| raw.pixls.us id and body | SHA-256 | Stored dimensions | Startup bits | Payload bits | k6 stored budget | k6 budget at 10368 by 7776 |
|---|---|---|---:|---:|---:|---:|
| 7267, OM-1 Mark II | `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` | 10386x7792 | 48 | 683815008 | 117320976 | 119463984 |
| 7801, OM-3 | `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` | 10386x7792 | 48 | 664216088 | 97722056 | 99865064 |

Both declare 14 as the first value of MakerNote 0x2040/0x0611 and 6 in 0x0653.
The stored-dimension budget is positive on its own, without any assumption about
active dimensions. Scene and settings of these two files differ from the
controlled series in unrecorded ways, so no cause for the difference is claimed.

## Reproduce

    python -I -B tools/bit_depth_grammar_probe.py --prefix-bytes 1048576 --active 10368 7776 --sample NAME SHA256 FILE
    python -I -B tools/bit_depth_grammar_probe.py --prefix-bytes 2097152 --active 10368 7776 --sample NAME SHA256 FILE

Use `--active 5184 3888` for each ORI. The separate calculation, run as
`python -I -B script.py FILE [FILE ...]`:

```python
"""Signed one-word-per-site budget at k=6: B = payload bits - startup - 7*W*H."""
import hashlib, struct, sys
for path in sys.argv[1:]:
    d = open(path, 'rb').read()
    e = '<' if d[:2] == b'II' else '>'
    u = lambda f, o: struct.unpack_from(e + f, d, o)[0]
    todo, strips = [u('I', 4)], []
    while todo:
        o = todo.pop()
        if not o:
            continue
        tags = {}
        for i in range(u('H', o)):
            p = o + 2 + 12 * i
            t, k, n = struct.unpack_from(e + 'HHI', d, p)
            if t in (256, 257, 273, 279, 330):
                size, f = {3: (2, 'H'), 4: (4, 'I'), 13: (4, 'I')}[k]
                at = p + 8 if size * n <= 4 else u('I', p + 8)
                tags[t] = [u(f, at + size * j) for j in range(n)]
        todo += tags.get(330, []) + [u('I', o + 2 + 12 * u('H', o))]
        if 279 in tags:
            strips.append(tags)
    s = max(strips, key=lambda t: sum(t[279]))
    data = b''.join(d[a:a + n] for a, n in zip(s[273], s[279]))
    bits = 8 * len(data)
    start = bits - int.from_bytes(data[:64], 'big').bit_length() - (bits - 512) + 1
    w, h = s[256][0], s[257][0]
    aw, ah = (10368, 7776) if path.lower().endswith('.orf') else (5184, 3888)
    print(path.rsplit('/', 1)[-1], hashlib.sha256(d).hexdigest()[:8], '%dx%d' % (w, h), len(s[279]),
          bits, start, bits - start - 7 * w * h, bits - start - 7 * aw * ah, bits - start - 6 * aw * ah)
```
