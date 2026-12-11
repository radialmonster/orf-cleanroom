# Fixed ImageProcessing vector on all 87 pinned public variable-size files

Author: @Hrt-Htk
Verified by: @radialmonster
Lead: #949
Variant: container
Builds on: 2026-11-24--Hrt-Htk--literal-makernote-prefix-correlation
Partial: the literal 0x0620 and thirteen-tag ImageProcessing block on the pinned raw.pixls.us cohort, plus the observed FocusInfo counts

## Claim

All 87 variable-size payloads in the pinned public raw.pixls.us cohort have ImageProcessing 0x0620 = 3 and the vector `0 5 0 2 5 4 3 2 3 4 7 15 12` at 0x0640–0x0649 followed by 0x0650–0x0652. The five readable fixed-size ImageProcessing controls differ from this conjunction. Twelve other fixed-size controls have unsupported MakerNote layouts.

## Original evidence

#949 reports the literal conjunction on 36 public variable-size inputs, alongside five fixed-size controls, using `tools/makernote_codec_tags.py` at PR #948 revision `4a5fa85`. It reports 0x2050/0x1800 = 3584 on the four 47-zero payloads and 3072 on a subset of the 39-zero High Res group.

## Verification

A fresh Cloud run after publication used `30607fe7e051dc80dbb6ec424410123cda00f56b`. It fixed the cohort as all 104 unique CC0 raw.pixls.us IDs in the pinned manifest. All exact public IDs, names and SHA-256s matched the verified cache and actual file contents. New examples relative to the original lead include E-PM1 1079 and E-M5 1084. The manifest retains the public names and full hashes.

All 87 variable-size measurements have a readable ImageProcessing directory and match both parts of the conjunction. Among the packed controls, 792, 1432 and 2431 have 0x0620 = 16 with all thirteen vector tags absent. IDs 2856 and 2977 have 0x0620 = 2 with thirteen numeric zeros. The other 12 packed controls have unknown fields under an unsupported MakerNote layout.

For variable-size payloads, the FocusInfo comparison is:

| Manifest mode | Leading zeros | Numeric 0 | Numeric 3072 | Numeric 3584 | Tag absent | Files |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Normal | 39 | 59 | 0 | 0 | 9 | 68 |
| High Res | 39 | 11 | 4 | 0 | 0 | 15 |
| High Res | 47 | 0 | 0 | 4 | 0 | 4 |

These counts describe literal matches within a fixed cohort. The field meanings, private layouts and relationship to physical coding remain open. No private inputs were used.

## Reproduce

At the pinned commit, verify the exact 104 public CC0 file identities and hashes from `samples/manifest.csv`. Supply their file paths as positional arguments to `python -I -B tools/makernote_codec_tags.py FILE [FILE ...]` and save the JSON lines in scratch as SCREEN. Classify each record by its manifest hash and count both the fixed conjunction and the FocusInfo value:

```sh
python -I -B - "$SCREEN" <<'PY'
import csv
import json
import sys
from collections import Counter

fields = [*range(0x640, 0x64A), *range(0x650, 0x653)]
target = [0, 5, 0, 2, 5, 4, 3, 2, 3, 4, 7, 15, 12]
manifest = {}
with open("samples/manifest.csv", newline="", encoding="utf-8") as stream:
    for row in csv.DictReader(stream):
        if row["source"] == "pixls" and row["licence"] == "CC0":
            key = row["sha256"]
            group = (row["size_class"], row["mode"])
            assert manifest.setdefault(key, group) == group
assert len(manifest) == 104
ip = Counter()
focus = Counter()
with open(sys.argv[1], encoding="utf-8") as stream:
    for line in stream:
        result = json.loads(line)
        size, mode = manifest.pop(result["sha256"])
        tags = result["tags"]
        match = tags["2040/0620"] == 3 and [
            tags[f"2040/{x:04x}"] for x in fields
        ] == target
        ip[(size, result["directories"]["2040"], match)] += 1
        focus[(size, mode, result["leading_zero_bits"],
               result["directories"]["2050"], tags["2050/1800"])] += 1
assert not manifest
print(ip)
print(focus)
PY
```
