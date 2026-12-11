# MakerNote prefix association across the public raw.pixls.us cohort

Author: @Hrt-Htk
Verified by: @radialmonster
Lead: #949
Variant: container
Builds on: 2026-11-24--Hrt-Htk--literal-makernote-prefix-correlation, 2026-12-11--Hrt-Htk--om5ii-maker-prefix-extension
Partial: the 0x0611 and 0x0653 association with 39- and 47-bit startup runs on the pinned raw.pixls.us cohort

## Claim

On 87 variable-size payloads in the pinned public CC0 raw.pixls.us cohort, the first 0x2040/0x0611 value and 0x2040/0x0653 were 12 and 5 on each of 83 payloads that start with 39 zeros, and 14 and 6 on each of four that start with 47 zeros. The latter were all High Res. Fifteen other High Res payloads started with 39 zeros.

## Original evidence

@Hrt-Htk measured the tags and leading zeros with `tools/makernote_codec_tags.py` at PR #948 revision `4a5fa85`. The original cohort included 36 variable-size payloads (32 at 39 zeros, four at 47) and five fixed-size controls. The four original 47-zero files are raw.pixls.us IDs 7267, 7269, 7801 and 7803. Their public names and SHA-256s are listed on #949 and in the pinned manifest.

## Verification

A fresh Cloud run after publication used commit `30607fe7e051dc80dbb6ec424410123cda00f56b`. The run fixed the input set as every CC0 raw.pixls.us file in that revision's `samples/manifest.csv`. All 104 unique public IDs, names and full SHA-256s agreed with the verified cache and actual bytes. All 104 scans completed. The broader cohort includes files absent from the original lead, including E-PM1 1079 and E-M5 1084. The manifest supplies their full identities and hashes.

The manifest classified 17 files as fixed-size and 87 as variable-size. Among the variable-size files, the unchanged probe reported these combinations. Tag values are decimal.

| Leading zeros | 0x0611 | 0x0653 | Normal | High Res | Total |
| ---: | --- | ---: | ---: | ---: | ---: |
| 39 | [12, 0] | 5 | 68 | 15 | 83 |
| 47 | [14, 0] | 6 | 0 | 4 | 4 |

There were no other or unknown combinations among the 87. The four 47-zero IDs match the original lead. New inputs extend the 39-zero cohort. All four 47-zero files were already known. This verifies a literal association within the pinned cohort. Tag semantics, the rest of the MakerNote block and the roles of geometry and payload bitrate remain open in this run. No private inputs were used.

## Reproduce

At the pinned commit, make a UTF-8 path list in scratch with one file per line for every unique public `source=pixls`, `licence=CC0` manifest entry, in ascending numeric ID order. Confirm the verified catalogue names and licence and hash each file against that row. Reuse the verified download metadata for matching bytes. In Bash, with FILES and SCREEN set to paths in scratch:

```bash
mapfile -t paths < "$FILES"
python -I -B tools/makernote_codec_tags.py "${paths[@]}" > "$SCREEN"
python -I -B - "$SCREEN" <<'PY'
import csv
import json
import sys
from collections import Counter

manifest = {}
with open("samples/manifest.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["source"] == "pixls" and row["licence"] == "CC0":
            key = row["sha256"]
            value = (row["pixls_id"], row["size_class"], row["mode"])
            assert manifest.setdefault(key, value) == value

assert len(manifest) == 104
counts = Counter()
ids_47 = []
with open(sys.argv[1], encoding="utf-8") as f:
    for line in f:
        row = json.loads(line)
        sample_id, size, mode = manifest.pop(row["sha256"])
        if size != "variable":
            counts["fixed-size"] += 1
            continue
        zeros = row["leading_zero_bits"]
        tags = row["tags"]
        counts[(zeros, repr(tags["2040/0611"]), tags["2040/0653"], mode)] += 1
        if zeros == 47:
            ids_47.append(sample_id)

assert not manifest
for key, count in counts.items():
    print(key, count)
print("47-zero IDs", sorted(ids_47, key=int))
PY
```
