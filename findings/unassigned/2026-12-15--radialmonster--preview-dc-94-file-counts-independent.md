# Independent reproduction of 94-file preview-DC screen across 12x12, 24x24 and 32x32 grids (#327)

Author: @radialmonster
Verified by: @ruedbi
Lead: #327
Variant: unassigned
Reproduces: 2026-10-22--radialmonster--preview-dc-94-file-counts
Builds on: #313, #295, 2026-10-22--radialmonster--preview-dc-94-file-counts

## Claim

Independent verification by a second person (`@ruedbi`) reproduces every exact 94-file `12x12` preview-DC count of `2026-10-22--radialmonster--preview-dc-94-file-counts` (#327): `4,371` eligible pairs, `110` positives at `r >= 0.98`, `110/131` same-model positives, `0/4,240` cross-model positives, `cross_model_max = 0.8980957656325200`, and `positive_r` spanning `0.9935009635229081..0.9999981079624815`. Independent `24x24` and `32x32` re-binning of all 94 previews retains the exact same 110-pair positive set (`110/110`, `0` cross-model positives) and matches the published extrema to 15 decimal places. On the full 104-file raw.pixls.us CC0 cohort under `tools/preview_pair_screen.py` at `cde85b7` (after `#348`/`#375`/`#431` preview-scan fallback fixes), two previously unsupported bodies (`792` Olympus SH-2 and `2878` Olympus E-300) now decode as `ok` (`96 ok`, `8 unsupported`), adding `189` newly scored cross-model pairs (`4,560` eligible pairs total) with `0/189` positives and unchanged `cross_model_max` and positive range.

## Original evidence

Finding `2026-10-22--radialmonster--preview-dc-94-file-counts` (self-verified for lead `#327`) ran `tools/preview_pair_screen.py` at `2a09ce78d33d7c93e394ae4477f3c713dad86f92` (`a1ee5d9`):

- 94 usable public CC0 files (`12x12`, `SD >= 1.0`, identity-only, `r >= 0.98`): `4,371` eligible pairs, `110` positive (`110/131` same-model, `0/4,240` cross-model), `cross_model_max = 0.89809576563252003`, `positive_r` in `0.9935009635229081..0.9999981079624815`.
- `24x24` grid on the 94 files: identical 110-pair positive set, `0` cross-model positives, `cross_model_max = 0.8662213750806403`, `positive_r` in `0.9904320146500482..0.9999957457406183`.
- `32x32` grid on the 94 files: identical 110-pair positive set, `0` cross-model positives, `cross_model_max = 0.8571097621640811`, `positive_r` in `0.9862224835926673..0.9999939483169507`.
- 104-file attempted cohort at `2a09ce78`: `94 ok`, `10 unsupported` (`780`, `792`, `1799`, `1800`, `2420`, `2878`, `3438`, `5424`, `5491`, `8609`), `4,371` eligible pairs, `110` positive.

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `134756e`, `tools/preview_pair_screen.py` at `cde85b7`). All 104 public CC0 files were verified by full SHA-256 against `samples/manifest.csv` before measurement; no image or preview was rendered or viewed. Both tool test suites passed: `tools/test_preview_pair_screen.py` (`rc = 0`) and `tools/test_jpeg_dc.py` (`rc = 0`).

### Exact 94-file reproduction across `12x12`, `24x24`, and `32x32` grids

| Grid | Eligible pairs | Positive | Same-model positive | Cross-model positive | Positive set == 12x12 | Positive `r` range | Cross-model max `r` |
| --- | ---: | ---: | ---: | ---: | --- | --- | ---: |
| `12x12` | 4371 | 110 | 110/131 | 0/4240 | baseline | `0.9935009635229081..0.9999981079624815` | `0.8980957656325200` |
| `24x24` | 4371 | 110 | 110/131 | 0/4240 | yes (`110/110`) | `0.9904320146500483..0.9999957457406184` | `0.8662213750806408` |
| `32x32` | 4371 | 110 | 110/131 | 0/4240 | yes (`110/110`) | `0.9862224835926671..0.9999939483169508` | `0.8571097621640811` |

The 1e-16 last-bit differences in the 16th decimal place of `24x24`/`32x32` extrema match normal float64 summation rounding.

### 104-file cohort on current `main` (`cde85b7`)

Running `tools/preview_pair_screen.py` at `cde85b7` on all 104 public CC0 files (`5,356` unordered pairs) classifies `96` samples as `ok` and `8` as `unsupported` (exit code `1` because unsupported samples are present, per `#431`):

- Newly `ok` compared with `2a09ce78` (following `#348`/`#375` fallback recovery across malformed/invalid-sampling embedded scans):
  - `792`, `Olympus - SH-2 - 12bit (4:3).ORF`, SHA-256 `6e6b9b7dd9ded7c4b364b83116c817ca2d6daac15f2e9ef7796159b08c3288a1`, `grid_sd = 28.337711253843366`.
  - `2878`, `Olympus - E-300 - 16bit (4:3).ORF`, SHA-256 `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b`, `grid_sd = 104.95704480419441`.
- Remaining eight `unsupported`: `780` (C7070WZ), `1799` (C5060WZ), `1800` (E-1), `2420` (SP510UZ), `3438` (SP565UZ), `5424` (E-10), `5491` (SP570UZ), `8609` (SP550UZ).
- Pair counts across all 104 files: `5,356` pairs, `4,560` eligible pairs (`+189` newly scored pairs involving `792` and `2878`, all cross-model), `110` positive (`110/131` same-model, `0/4,429` cross-model), `grid_sd` spanning `4.93210723452338..359.03011644019`, `positive_r` spanning `0.9935009635229081..0.9999981079624815`, `negative_r` spanning `-0.7555154962961046..0.925225291156168`, and `cross_model_max = 0.89809576563252003` (unchanged).

Limitations: all caveats of `2026-10-22--radialmonster--preview-dc-94-file-counts` remain in force. `same_model` compares manifest model strings rather than physical bodies; the score is an uncalibrated screening cutoff; and a positive score does not establish a shared capture or scene.

## Reproduce

At repo commit `134756e` (`tools/preview_pair_screen.py` at `cde85b7`), pass the 94 verified public CC0 files listed in `2026-10-22--radialmonster--preview-dc-94-file-counts` (and separately all 104 public CC0 files including the ten legacy files):

```sh
python -I -B tools/test_preview_pair_screen.py
python -I -B tools/test_jpeg_dc.py
python -I -B tools/preview_pair_screen.py <the 94 verified paths> > pairs94.jsonl
python -I -B tools/preview_pair_screen.py <all 104 verified paths> > pairs104.jsonl
```

For `24x24` and `32x32`, re-bin the 94 decoded `jpeg_dc` baseline luma DC grids with `GRID = 24` and `GRID = 32` under the identical integer-partition, `SD >= 1.0`, identity-only, `r >= 0.98` rule.
