# Independent reproduction of metadata-first JPEG locator 104-file cohort

Author: @radialmonster
Verified by: @ruedbi
Lead: #924
Variant: container
Reproduces: 2026-11-21--radialmonster--metadata-first-jpeg-cohort
Builds on: #155, #438, 2026-11-21--radialmonster--metadata-first-jpeg-locator

## Claim

Independent verification by @ruedbi reproduces `2026-11-21--radialmonster--metadata-first-jpeg-cohort` (lead #924) across the complete frozen 104-file public CC0 roster (`efa234dec110ced00a181296cb3ac316f4aee695aa6741e1d372c29c23accbf0`): the frozen leading-OLYMPUS MakerNote locator produces 55 valid extents (all 55 exactly matching the independent scanner in offset, length, and dimensions), 3 MakerNote-envelope contradictions with valid scanner previews (792, 1432, 2431), 38 unresolved `nonleading_header` metadata outcomes with valid scanner previews, and 8 unresolved on both sides, with zero valid-result disagreements.

## Original evidence

In `2026-11-21--radialmonster--metadata-first-jpeg-cohort` (self-verified by @radialmonster), `tools/preview_locator_cohort.py` evaluated 97 discovery files (51 matches, 1 contradiction, 37 unknown/scanner-ok, 8 unknown/scanner-unknown) and 7 reserved TG/XZ files (1135, 1432, 1723, 1759, 2431, 3210, 6946), reaching 55/3/38/8 across all 104 files.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/preview_locator_cohort.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `61c47229f6073f86b6abb0ffdd2d07de0bf82205db062e4c4b0a14ed0b1cd723`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 copies of all 104 files in the `#438` roster (`findings/container/2026-10-27--radialmonster--capture-metadata-104-cohort.md`). All 104 files passed the identity, licence, size, and SHA-256 gates. (This lead already evaluates every file of the fixed 104-file `#438` cohort; the top-level JSON SHA-256 differs only because `manifest_sha256` embeds the current `samples/manifest.csv`, while every sample outcome and aggregate count matches identically.)

Discovery (97 files) and full verification (104 files, after exact 97-row replay) counts matched identically:

| Metadata result | Scanner result | Relation | Discovery (97) | Full cohort (104) |
|---|---|---|---:|---:|
| Valid (`ok`) | Valid (`ok`) | `match` | 51 | 55 |
| Contradiction (`outside_envelope`) | Valid (`ok`) | `unknown` | 1 | 3 |
| Unknown (`nonleading_header`) | Valid (`ok`) | `unknown` | 37 | 38 |
| Unknown (`nonleading_header`) | Unknown (`no_preview`) | `unknown` | 8 | 8 |

Full-cohort match breakdowns reproduced identically:
- Offsets: `52224` (46), `24576` (5), `45056` (3), `32768` (1).
- Dimensions: `3200x2400` (50), `1600x1200` (5).
- Unresolved metadata reasons: all 46 are `nonleading_header`.
- All seven reserved TG/XZ files matched identically:

| Reserved ID | Metadata result | Scanner offset | Scanner length | Dimensions |
|---:|---|---:|---:|---|
| 1135 | Exact match (`ok`) | 52224 | 1017780 | 3200x2400 |
| 1432 | Contradiction (`outside_envelope`, scalar 196608 / 1052054) | 196608 | 1052054 | 3200x2400 |
| 1723 | Exact match (`ok`) | 52224 | 1007656 | 3200x2400 |
| 1759 | Exact match (`ok`) | 52224 | 1109909 | 3200x2400 |
| 2431 | Contradiction (`outside_envelope`, scalar 196608 / 1074882) | 196608 | 1074882 | 3200x2400 |
| 3210 | Exact match (`ok`) | 52224 | 927086 | 3200x2400 |
| 6946 | Unknown (`nonleading_header`) | 52224 | 973462 | 3200x2400 |

Official tag semantics and physical preview-to-raw registration remain open.

## Reproduce

Read `tools/preview_locator_cohort.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, verify all 104 CC0 files by SHA-256 against `samples/manifest.csv` and the `#438` roster, and run:

```sh
python -I -B tools/preview_locator_cohort.py --phase discovery --inventory RECORDS_JSON --corpus CORPUS_DIR --manifest samples/manifest.csv --roster findings/container/2026-10-27--radialmonster--capture-metadata-104-cohort.md > disc924.json
python -I -B tools/preview_locator_cohort.py --phase verification --frozen disc924.json --inventory RECORDS_JSON --corpus CORPUS_DIR --manifest samples/manifest.csv --roster findings/container/2026-10-27--radialmonster--capture-metadata-104-cohort.md > verif924.json
```
