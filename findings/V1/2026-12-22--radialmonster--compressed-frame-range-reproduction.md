# Whole-frame ranges and dark medians under the two-lane value rules

Author: @radialmonster
Verified by: @mszyndel
Lead: #1414
Variant: V1
Builds on: #1378, #1411
Reproduces: 2026-12-22--radialmonster--state-and-switching-predictor-decode-compressed-files
Partial: Whole-frame ranges, dark medians and the 1993 threshold check. Camera bit-exactness, provenance and visual appearance remain outside this check.

## Claim

The rules in #1414 give the reported whole-frame minima, medians, maxima and counts below 245 on the nine original inputs. Three additional public files also stay in their respective 12-bit or 14-bit ranges. On the first 700 rows of 1993 the count below 245 separates the recorded threshold of 32 from both adjacent integers.

## Original evidence

The issue's reproduction code gives medians of 254 on three dark frames and 316 to 343 on six scenes. The original finding from #1417 reported no negatives in 81 further files using `tools/compressed_decode.py` at `626481b`. This reproduction checks the original nine files and three more, without repeating that 81-file survey.

The issue groups the files under E-M1 Mark II and raw.pixls.us. The hashes of the three darks instead identify E-M5 Mark II files from Zenodo record 23700343 in `samples/e-m5-mk-ii-dark-338-provenance.json` and `samples/manifest.csv`. The six numbered scenes are E-M1 Mark II captures.

## Verification

A separate run on 2026-12-22 used the repository's `tools/compressed_decode.py` (last changed at `86a8305`) at tree `bda3afc`. I counted the returned values row by row with no cropping, clamping, black-level substitution or resynchronisation. Each histogram contains exactly the stored width times height values. Median is the zero-based order statistic at half the count, rounded down.

| Input | Stored size | Min | Median | Max | Below 245 | Above 4095 |
|---|---:|---:|---:|---:|---:|---:|
| P1010009.ORF | 4640 x 3472 | 248 | 254 | 327 | 0 | 0 |
| P1010011.ORF | 4640 x 3472 | 248 | 254 | 323 | 0 | 0 |
| P1010013.ORF | 4640 x 3472 | 248 | 254 | 326 | 0 | 0 |
| 1993.ORF | 5240 x 3912 | 245 | 316 | 1128 | 0 | 0 |
| 1994.ORF | 10400 x 7792 | 6 | 343 | 4095 | 1274 | 0 |
| 1995.ORI | 5240 x 3912 | 255 | 342 | 1609 | 0 | 0 |
| 1996.ORF | 10400 x 7792 | 0 | 342 | 4095 | 1362 | 0 |
| 1997.ORI | 5240 x 3912 | 251 | 342 | 1772 | 0 | 0 |
| 1998.ORF | 5240 x 3912 | 251 | 341 | 1777 | 0 | 0 |
| PB030009.ORF | 5240 x 3912 | 234 | 356 | 4095 | 34 | 0 |
| PA200012.ORF | 5220 x 3912 | 207 | 255 | 1287 | 6257 | 0 |
| 14bit-04.ORF | 10386 x 7792 | 1026 | 1856 | 6663 | 0 | 59927 |

All nine original rows match the issue on dimensions, minimum, median, maximum and count below 245. Across all twelve frames there were zero negative values in 414,246,592 samples. In the 10400-wide frames, columns 10390 through 10399 (zero-based) contain all values below 245 in both files (1,274 in 1994 and 1,362 in 1996).

The last three rows extend the test to PEN, OM-3 and OM-1 Mark II captures outside the lead and the 81-file follow-up. The PEN and OM-3 results show why a cutoff of 245 needs to be interpreted per capture. On the 14-bit capture, 59,927 values exceed 4095 and none exceeds 16383.

For 1993, `tools/compressed_rule_variants.py` at `a20cf50` gives 443,574 values below 245 at limit 31, zero at 32 and 138,882 at 33 on the first 700 rows. This tests those two alternatives only.

This is a numerical reproduction using project tools. It does not settle the origin of the rules discussed in [PROVENANCE.md](../../PROVENANCE.md), prove equality to the camera's samples, or evaluate visual quality.

### Public inputs

All are CC0. Numbered entries identify raw.pixls.us files named `Olympus - E-M1MarkII - 16bit (4:3)` with the extension shown. The retained records under `samples/` identify the other files by name and hash.

| Public identity | SHA-256 |
|---|---|
| Zenodo 23700343 P1010009.ORF | `ce4e204f1df7064076a2fffdfb32284a6a1bf05d9a04c571178710a25f137b8c` |
| Zenodo 23700343 P1010011.ORF | `d34532152c79ef24b22c60c6cf743cef41fe28196b40fe16b557c16b7a7ea03d` |
| Zenodo 23700343 P1010013.ORF | `81acdd3675c329b351a634cfb4e22228f2db8df94f36480690e04416ded0817d` |
| raw.pixls.us 1993.ORF | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` |
| raw.pixls.us 1994.ORF | `f8d04ca777b3cd4d1eed4c2971d713d6ac7397bf1254929b4097c4b619f49c23` |
| raw.pixls.us 1995.ORI | `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f` |
| raw.pixls.us 1996.ORF | `eeb589558062114c1f4db00c2341eac6741fb345be871a40f3428600f84a95a2` |
| raw.pixls.us 1997.ORI | `89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a` |
| raw.pixls.us 1998.ORF | `4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71` |
| Zenodo 23923637 PB030009.ORF | `d95afd7b8574efc72ac961931d0ce312ddbbb0b44e6d6272a1654ddaa24b89ad` |
| #338 OM-3 PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| Zenodo 24859879 14bit-04.ORF | `e2da88a480ef7d7a2531c46c009072dd89592c093437828cfb29d6a54f80cdea` |

## Reproduce

From the repository root at `bda3afc`, put the twelve files above in their own directory named `inputs`. Run the following one-off count as `python -I -B count.py inputs/*`. After the identity and hash it prints width, height, minimum, p01, median, p99, maximum, negatives, count below 245 and count above 4095. For width 10400 it also prints the count below 245 in the last ten columns.

```python
from collections import Counter
import csv, hashlib, sys
from pathlib import Path
sys.path.insert(0, "tools")
from compressed_decode import decode_rows, independent_strips

with open("samples/manifest.csv", newline="") as f:
    public = {r["sha256"]: r for r in csv.DictReader(f) if r["licence"] == "CC0"}

for path in sys.argv[1:]:
    data = Path(path).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    record = public[digest]
    g, payload = independent_strips(data)
    w, h = g["width"], g["height"]
    hist = Counter()
    if w == 10400:
        def collect(row):
            hist.update(row)
            edge.update(row[-10:])
        edge = Counter()
        decode_rows(payload, w, h, collect)
        print("edge", record["pixls_id"], sum(n for v,n in edge.items() if v < 245), flush=True)
    else:
        decode_rows(payload, w, h, hist.update)
    assert sum(hist.values()) == w*h
    def below(limit):
        return sum(n for v,n in hist.items() if v < limit)
    def quantile(index):
        for v in sorted(hist):
            index -= hist[v]
            if index < 0:
                return v
    print(record["pixls_id"] or record["pixls_name"], digest, w, h,
          min(hist), quantile(w*h//100), quantile(w*h//2), quantile(w*h*99//100),
          max(hist), below(0), below(245), w*h-below(4096), flush=True)
```

For the 700-row check, run this count as `python -I -B threshold.py inputs/1993_*` using the filename from the repository downloader.

```python
import sys
from pathlib import Path
sys.path.insert(0, "tools")
from compressed_rule_variants import independent_strips, frame_words, VARIANTS, reconstruct
g, data = independent_strips(Path(sys.argv[1]).read_bytes())
words = frame_words(data, g["width"], g["height"], 700)
for name in ("limit 31", "recorded", "limit 33"):
    rows = reconstruct(words, *VARIANTS[name])
    print(name, sum(v < 245 for row in rows for v in row), flush=True)
```
