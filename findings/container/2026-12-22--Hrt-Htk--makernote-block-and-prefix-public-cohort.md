# The MakerNote block, prefix values and V0 contrasts hold on all 104 public files

Author: @Hrt-Htk
Verified by: @radialmonster
Lead: #949
Variant: container
Builds on: 2026-11-24--Hrt-Htk--literal-makernote-prefix-correlation, 2026-12-11--Hrt-Htk--public-cohort-maker-prefix-association, 2026-12-11--Hrt-Htk--public-imageprocessing-vector, 2026-11-24--mszyndel--legacy-maker-top-byte-blocks

## Claim

On the 104 CC0 raw.pixls.us files of `samples/manifest.csv`:

1. All 87 variable-size payloads have `0x2040/0x0620 = 3` and `0 5 0 2 5 4 3 2 3 4 7 15 12` at `0x0640..0x0649, 0x0650..0x0652`. The V0 files 2856 and 2977 have `0x0620 = 2` and thirteen zeros; 1432 has `0x0620 = 16` and none of the thirteen tags. 1799 has no `0x2040` or `0x2050` entry in its top MakerNote directory, and 1800 has both as UNDEFINED byte blocks (counts 1320 and 600).
2. The four 47-zero payloads (7267, 7269, 7801, 7803) have first `0x0611 = 14`, `0x0653 = 6` and `0x2050/0x1800 = 3584`; the other 83 have 12 and 5. `0x2050/0x1800` is 3072 on 7263, 7265, 7797 and 7799, and 0 or absent on the remaining variable-size files.
3. `8 * 0x0653 - 1` equals the leading zero-bit count on all 87 variable-size payloads.

These are literal associations. They establish no tag meaning, cause or codec.

## Original evidence

Lead #949 by @Hrt-Htk reports these on 41 public files with `tools/makernote_codec_tags.py` at PR #948. Its table is reproduced in full, row by row, in `2026-11-24--Hrt-Htk--literal-makernote-prefix-correlation`.

## Verification

New run by @radialmonster on 2026-12-22, plan recorded on #949 before running: all 104 raw.pixls.us files, downloaded with `tools/pixls_samples.py download` (CC0 and SHA-256 checked), measured with `tools/makernote_codec_tags.py` as of c1e8e31. 28 of the lead's 41 files are in this cohort; the other 76 files are not in the lead.

| Group | Files | Result |
|---|---:|---|
| variable-size, `0x0620 = 3` and the thirteen values | 87 | 87 match |
| variable-size, `8 * 0x0653 - 1` = leading zeros | 87 | 87 match |
| 39 zeros, `0x0611` 12, `0x0653` 5, `0x1800` 0 | 70 | |
| 39 zeros, `0x0611` 12, `0x0653` 5, `0x1800` 3072 | 4 | 7263, 7265, 7797, 7799 |
| 39 zeros, `0x0611` 12, `0x0653` 5, `0x1800` absent | 9 | |
| 47 zeros, `0x0611` 14, `0x0653` 6, `0x1800` 3584 | 4 | 7267, 7269, 7801, 7803 |

The other fixed-size files with a readable block (792, 1432, 2431) have `0x0620 = 16`. Twelve fixed-size files, including 1799 and 1800, have a leading layout this tool reports as unsupported; 1799 and 1800 were checked with `tools/legacy_maker_directory.py`, which reports `absent_top_entry` for both tags on 1799 and `present_uninterpreted` on 1800 (type 7, counts 1320 and 600).

Not rerun here: the lead's 13 OM-3 files hosted outside raw.pixls.us, including the two 3072 High Res files PB040042 and PB040043. Their rows were reproduced by @mszyndel in the 2026-11-24 finding.

## Reproduce

```
python -I -B tools/pixls_samples.py download DIR
python -I -B tools/makernote_codec_tags.py FILE [FILE ...]
python -I -B tools/legacy_maker_directory.py --records RETAINED_CC0_JSON --sample 1799 FILE1799 --sample 1800 FILE1800
```

`DIR` is a scratch folder outside the repository. Group the JSON lines of the second command by each file's `size_class` in `samples/manifest.csv`. The records file of the third command lists id, name, sha256 and licence for the two files.
