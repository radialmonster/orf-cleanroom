# Long zero runs occur only at startup in the pinned public cohort

Author: @radialmonster
Verified by: @radialmonster
Lead: #1112
Variant: unassigned
Builds on: #197, #829, #949

## Claim

Across all 87 public raw.pixls.us CC0 variable-size payloads in the pinned manifest, every maximal run of at least 39 zero bits begins at declared payload bit zero. The 83 shorter starts contain exactly 39 zeros and the remaining four contain exactly 47. No internal or terminal run reaches the threshold.

## Original evidence

#1112 used the repository census and declared-strip locator at `30607fe7e051dc80dbb6ec424410123cda00f56b` to count maximal runs across 17,053,317,968 payload bits. It selected all distinct CC0 raw.pixls.us variable-size files in the pinned manifest. The four 47-zero files were 7267, 7269, 7801 and 7803.

## Verification

After the lead was posted, a new Cloud run by the same account repeated the complete public cohort using a separate TIFF traversal and a fresh bit-run counter. The pinned manifest and verified cache agreed on public names, licences and full SHA-256s, and each file matched its expected hash. The same pinned public cohort was exhaustive for the lead's selection. The wider check added per-file equality of the selected IFD, declared offsets, byte counts, geometry and complete extracted bytes between the two locators.

The fresh counter enumerated overlapping four-zero-byte sequences, extended each in both directions to its maximal run boundaries, and deduplicated the qualifying intervals. A run of at least 39 zero bits must contain at least four whole zero bytes. With only three such bytes, the maximum possible length is 38 bits.

| Measurement | Fresh run |
| --- | ---: |
| Verified public inputs | 87/87 |
| Locator agreement on complete spans and bytes | 87/87 |
| Declared payload bytes | 2,131,664,746 |
| Declared payload bits | 17,053,317,968 |
| Overlapping four-zero-byte candidates | 96 |
| Distinct maximal zero runs at least 39 bits | 87 |
| Exact 39-zero startup runs | 83 |
| Exact 47-zero startup runs | 4 |
| Qualifying runs away from startup | 0 |
| Synthetic alignment and terminal cases | 336/336 |

The four 47-zero IDs match the original lead. Every file matched its original census result. All 87 files have a single declared strip. This verifies literal run placement within the pinned cohort. Marker semantics, candidate token boundaries and behavior on multiple-strip payloads remain open. No private inputs were used.

## Reproduce

Use the pinned revision and the verified public cache described in README.md. Save the script as `verify.py` in scratch outside the checkout, then run `python -I -B PATH_TO_VERIFY.py` from the repository root with Python 3.8 or newer. Each output row lists public ID, SHA-256, offsets, byte counts, payload bits, qualifying half-open intervals, candidate count and terminal-zero length.

```python
import csv, hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path("tools").resolve()))
from strip_start_audit import independent_strips
from orf_tokens import locate_data
from orf_signature import Tiff

def scan(b):
    def bit(j):
        return (b[j//8] >> (7-j%8)) & 1
    hits = set()
    p = count = 0
    while (p := b.find(bytes(4), p)) >= 0:
        l, r = 8*p, 8*p+32
        while l and not bit(l-1): l -= 1
        while r < 8*len(b) and not bit(r): r += 1
        if r-l >= 39: hits.add((l,r))
        count += 1
        p += 1
    return sorted(hits), count

for phase in range(8):
    for n in (31,32,37,38,39,40,41,46,47,48,63,64,65,127):
        for end in ("1", "1"+"0"*39+"1"+"0"*47+"1", ""):
            s = "1"*phase+"0"*n+end
            s += ("1" if end else "0")*(-len(s)%8)
            b = int(s,2).to_bytes(len(s)//8,"big")
            assert scan(b)[0] == [
                x.span() for x in re.finditer("0{39,}",s)
            ]

root = Path("/workspace/orf-sample-cache")
idx = json.loads((root/"index.json").read_text())
m = {}
for r in csv.DictReader(open("samples/manifest.csv",newline="")):
    if (r["source"],r["licence"],r["size_class"]) == (
        "pixls","CC0","variable"
    ):
        k = r["pixls_name"],r["sha256"]
        assert m.setdefault(r["pixls_id"],k) == k

assert len(m) == len({h for name,h in m.values()}) == 87

for i in sorted(m,key=int):
    name,h = m[i]
    x, = [a for a in idx if a["id"] == i]
    assert (x["source"],x["licence"],x["name"],x["sha256"]) == (
        "raw.pixls.us","CC0",name,h
    )
    p = root/x["path"]
    assert p.resolve() == p and p.parent == root/"objects"
    assert p.stem == h
    d = p.read_bytes()
    assert hashlib.sha256(d).hexdigest() == h

    g,b = independent_strips(d)
    w,y,orig = locate_data(d)

    # Recover the original locator's declared spans.
    off,t = max(
        Tiff(d).all_ifds(with_offsets=True),
        key=lambda a:sum(a[1].get(0x117) or [])
    )
    assert (off,t[0x111],t[0x117]) == (
        g["selected_ifd"],
        g["strip_offsets"],
        g["strip_byte_counts"]
    )
    assert (w,y,orig) == (g["width"],g["height"],b)

    hits,c = scan(b)
    tail = next(
        (8*j+(v&-v).bit_length()-1
         for j,v in enumerate(reversed(b)) if v),
        8*len(b)
    )
    print(json.dumps([
        i,h,t[0x111],t[0x117],8*len(b),hits,c,tail
    ]))
```
