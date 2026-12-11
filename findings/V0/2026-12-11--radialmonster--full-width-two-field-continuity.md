# Full-width row continuity reproduces the IIRS two-field contrast

Author: @radialmonster
Verified by: @radialmonster
Lead: #77
Variant: V0
Builds on: 2026-10-21--radialmonster--two-field-row-layout-reproduction
Partial: full-width row continuity and strip-gap geometry on the six original IIRS packed-12 files

## Claim

Across the complete raster width of all six public IIRS packed-12 inputs, the even-first two-field layout gives lower distance-two than distance-one row differences. Natural order reverses that inequality on all six. The strip gap follows row `ceil(height/2)` in all six.

## Original evidence

Lead #77 measured sampled starts and 400 centre columns using `tools/layout_probe.py` at `683842a`. The prior verification extended the centre-column comparison to all eligible interior rows. The public raw.pixls.us sample names and full SHA-256s are in that finding and the pinned manifest.

## Verification

A separate Cloud run after publication at `30607fe7e051dc80dbb6ec424410123cda00f56b` verified the public CC0 identities, manifest hashes and actual bytes of all six files. The pinned public cohort contains six IIRS packed-12 inputs, all used by the lead, so the new run widened the scored area to every column and all valid row pairs. No additional public IIRS packed-12 sample was available in that cohort. The three IIRO controls in the pinned manifest were outside this run.

Scores are means of the original normalized absolute row differences, with D2 comparing rows two apart and D1 comparing adjacent rows. The same full-width D2 and D1 denominators apply to the natural and even-first mappings. The paired counts are the number of eligible starts, each scored over the full width.

| Public ID | Width × height | Gap bytes / split row | D2 / D1 row pairs | Natural D2 / D1 | Even-first D2 / D1 |
| ---: | --- | --- | --- | --- | --- |
| 1799 | 2608 × 1949 | 1224 / 975 | 1947 / 1948 | 0.163739 / 0.119924 | 0.119308 / 0.464001 |
| 780 | 3088 × 2309 | 1464 / 1155 | 2307 / 2308 | 0.193215 / 0.116335 | 0.115797 / 0.617654 |
| 2420 | 3088 × 2309 | 1464 / 1155 | 2307 / 2308 | 0.231132 / 0.162398 | 0.161940 / 0.470836 |
| 8609 | 3088 × 2309 | 1464 / 1155 | 2307 / 2308 | 0.196115 / 0.131799 | 0.131289 / 0.466709 |
| 3438 | 3664 × 2741 | 1624 / 1371 | 2739 / 2740 | 0.114183 / 0.086268 | 0.085639 / 0.540324 |
| 5491 | 3664 × 2741 | 1624 / 1371 | 2739 / 2740 | 0.141788 / 0.108366 | 0.108042 / 0.518519 |

The even-first mapping covers the complete odd-height raster. Swapping fields while keeping the same split drops one row from valid support on each file. The gap and half-height rules agree on every input, leaving the general selector and physical row origin unresolved. No private samples were used.

## Reproduce

At the pinned commit, verify the six CC0 sample identities and hashes against the manifest and pass their paths in the table order. Run this from the repository root. It retains values in memory and prints only geometry and aggregate scores.

```bash
python -I -B - FILE1799 FILE780 FILE2420 FILE8609 FILE3438 FILE5491 <<'PY'
import sys
from pathlib import Path

sys.path.insert(0, str(Path("tools").resolve()))
from layout_probe import D, od

for file in sys.argv[1:]:
    payload = od.Payload(Path(file))
    w, h = (payload.sig[k] for k in ("payload_w", "payload_h"))
    packing = payload.sig["size_class"]
    assert payload.header == "IIRS" and packing == "packed-12"
    stride = od.row_bytes(packing, w)
    assert payload.nbytes == h * stride
    gaps = [
        (payload.starts[j] // stride, offset - prev - size)
        for j, ((prev, size), (offset, _)) in
        enumerate(zip(payload.strips, payload.strips[1:]), 1)
        if offset != prev + size
    ]
    print(w, h, gaps)
    with open(file, "rb") as stream:
        rows = [
            od.unpack_row(packing, "plain", payload.read(stream, y * stride, stride), w)[0]
            for y in range(h)
        ]
    for mapping in (
        list(range(h)),
        [od.stored_row(y, h, "two-field") for y in range(h)],
    ):
        for lag in (2, 1):
            scores = [
                D(rows[mapping[y]], rows[mapping[y + lag]], 0, w)
                for y in range(h - lag)
            ]
            print(lag, len(scores), len(scores) * w, round(sum(scores) / len(scores), 6))
PY
```
