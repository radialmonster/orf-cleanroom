# Recorded-day split of the public 94-file preview screen reproduces across 12x12, 24x24 and 32x32 grids

Author: @radialmonster
Verified by: @ruedbi
Lead: #589
Variant: unassigned
Builds on: #347, #327, 2026-10-22--radialmonster--preview-dc-94-file-counts

## Claim

In the fixed `#327` public 94-file 12x12 preview-DC screen (`tools/preview_pair_screen.py` + `tools/preview_date_stratification.py`), all 110 pairs scoring at least `0.98` fall among pairs with valid `DateTimeOriginal` timestamps on the same recorded day: `19/19` same-second pairs and `91/111` different-second pairs within 600 seconds (`91/110` same-model), with `0/3` same-day beyond 600 seconds, `0/4053` different recorded day (`0/2` same-model), and `0/185` unavailable-timestamp pairs. Recomputing the same 94 previews on wider `24x24` and `32x32` grids preserves the identical 110-pair positive set and every recorded-day stratification bin, and adding the remaining ten public raw.pixls.us CC0 files (two newly supported bodies `792` SH-2 and `2878` E-300 plus eight unsupported legacy bodies) adds `189` scored pairs (`185` different-day, `4` unavailable) with `0/189` positives. This remains a descriptive metadata split, not proof of a common scene, capture independence, physical camera identity, clock accuracy, or a calibrated false-positive rate.

## Original evidence

Lead `#589` (by `@radialmonster`, 2026-10-28) ran `tools/preview_pair_screen.py` and `tools/preview_date_stratification.py` at commit `22877907b6f25863d46ee7c2b50f7b672c48ce04` on the 94 public CC0 files listed in `tools/cohorts/lead347-preview-original94.json` (SHA-256 `f71bbf50258584b2ae0a22f0d7304299d54afe00bb833379b9dca4394e2eb54c`), reporting `94` ok samples, `2` metadata-unavailable files, `4,371` scored pairs, `110` positives (`131` same-model / `110` positive; `4,240` cross-model / `0` positive), and recorded-time bucket counts:

- Same second: `19/19` all (`19/19` same-model).
- Same day, different second, `<= 600 s`: `91/111` all (`91/110` same-model).
- Same day, `> 600 s`: `0/3` all (`0/0` same-model).
- Different recorded day: `0/4053` all (`0/2` same-model).
- Unavailable timestamp: `0/185` all (`0/0` same-model).

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `134756e`, with `tools/preview_date_stratification.py` byte-identical to `22877907b6f25863d46ee7c2b50f7b672c48ce04` and `tools/preview_pair_screen.py` at `cde85b7`). Every local file's SHA-256 matched `tools/cohorts/lead347-preview-original94.json` and `samples/manifest.csv` before running; no image or preview was rendered or viewed and no timestamps are printed. Tool unit tests passed: `tools/test_preview_date_stratification.py` (`5/5` OK), `tools/test_preview_pair_screen.py` (`rc = 0`), and `tools/test_jpeg_dc.py` (`rc = 0`).

### Exact 94-file CLI reproduction (`12x12`)

Running `tools/preview_pair_screen.py` followed by `tools/preview_date_stratification.py --cohort tools/cohorts/lead347-preview-original94.json` reproduced every count identically (`cohort_size = 94`, `total_pairs = 4371`, `ok = 94`, `unsupported = 0`, `low_information = 0`, `metadata_unavailable = 2`, `unscored = 0`, `threshold = 0.98`):

| Recorded-time class | All eligible | All positive | Same-model eligible | Same-model positive |
| --- | ---: | ---: | ---: | ---: |
| `same_second` | 19 | 19 | 19 | 19 |
| `same_day_within_600s` | 111 | 91 | 110 | 91 |
| `same_day_after_600s` | 3 | 0 | 0 | 0 |
| `different_day` | 4053 | 0 | 2 | 0 |
| `unavailable` | 185 | 0 | 0 | 0 |

An independently written minimal TIFF/EXIF reader checking tag `0x9003` (`DateTimeOriginal`) inside ExifIFD `0x8769` agreed identically on `92/94` valid timestamps and identified the exact same `2/94` unavailable files (`1233` E-PM2 and `3540` E-500).

### Wider multi-resolution grid check (`24x24` and `32x32` on all 94 files)

Re-binning the same 94 decoded baseline preview DC grids at `24x24` and `32x32` under the identical complete-block integer-partition, `SD >= 1.0`, identity-only, `r >= 0.98` rule preserved the exact same 110-pair positive set (`same_as_12 = True` at both resolutions) and identical recorded-time bucket counts in all five bins (`19/19`, `91/111`, `0/3`, `0/4053`, `0/185`; same-model `19/19`, `91/110`, `0/0`, `0/2`, `0/0`):

| Grid | Eligible pairs | Positives | Positive set identical to 12x12 | Positive `r` range | Cross-model max `r` |
| --- | ---: | ---: | --- | --- | ---: |
| `12x12` | 4371 | 110 | baseline | `0.9935009635229081..0.9999981079624815` | `0.8980957656325200` |
| `24x24` | 4371 | 110 | yes (`110/110`) | `0.9904320146500483..0.9999957457406184` | `0.8662213750806408` |
| `32x32` | 4371 | 110 | yes (`110/110`) | `0.9862224835926671..0.9999939483169508` | `0.8571097621640811` |

### Extension to the remaining ten public raw.pixls.us CC0 files (104-file cohort)

Extending the `12x12` screen from the 94-file original cohort to all 104 raw.pixls.us CC0 files in `samples/manifest.csv` adds ten legacy files (`780`, `792`, `1799`, `1800`, `2420`, `2878`, `3438`, `5424`, `5491`, `8609`), all ten carrying valid `DateTimeOriginal` metadata. Under `tools/preview_pair_screen.py` at `cde85b7`, two of those ten bodies are now `ok` (`792` Olympus SH-2, `6e6b9b7dd9ded7c4b364b83116c817ca2d6daac15f2e9ef7796159b08c3288a1`, `grid_sd = 28.337711253843366`; and `2878` Olympus E-300, `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b`, `grid_sd = 104.95704480419441`), while the remaining eight remain `unsupported`.

Across the 104-file cohort (`5,356` unordered pairs):
- `4,560` eligible pairs (`796` unscored pairs involving the eight unsupported files: `752` `original_extension` and `44` `extension_extension`).
- The `189` newly scored pairs involving `792` and `2878` partition into `184` `original_extension` `different_day`, `4` `original_extension` `unavailable` (paired with `1233` and `3540`), and `1` `extension_extension` `different_day` (`792` vs `2878`), all cross-model, with `0/189` positives (`screen_positive = 110` unchanged; `110/131` same-model, `0/4429` cross-model, `cross_model_max = 0.89809576563252003` unchanged).

Note on Next step 1 of `#589`: the 13 contributor files in `tools/cohorts/lead347-preview-extension13.json` are external to `raw.pixls.us` and were not downloaded under the repository's `pixls_samples.py` network policy; testing that 13-file extension and controlled explicitly labeled captures remains open and is carried forward into `specs/V1.md` Gaps.

Limitations: all caveats of `#589` and `#327` apply. `same_model` compares manifest model strings rather than physical camera serials; recorded EXIF timestamps can be mis-set, lack timezone calibration, and do not separate ORF/ORI companions from repeated exposures or independent scenes; and `r >= 0.98` is an uncalibrated screening cutoff.

## Reproduce

At repo commit `134756e` (`tools/preview_date_stratification.py` unchanged since `22877907b6f25863d46ee7c2b50f7b672c48ce04`, `tools/preview_pair_screen.py` at `cde85b7`), build a local UTF-8 file list `FILES` for the 94 hash-verified public CC0 files in `tools/cohorts/lead347-preview-original94.json`:

```sh
python -I -B tools/test_preview_date_stratification.py
python -I -B tools/test_preview_pair_screen.py
python -I -B tools/test_jpeg_dc.py
python -I -B tools/preview_pair_screen.py <the 94 verified paths> > screen94.jsonl
python -I -B tools/preview_date_stratification.py --screen screen94.jsonl --cohort tools/cohorts/lead347-preview-original94.json --files-from "$FILES"
```

For the 104-file extension, pass all 104 raw.pixls.us CC0 files (the 94 above plus `780`, `792`, `1799`, `1800`, `2420`, `2878`, `3438`, `5424`, `5491`, `8609`) to `tools/preview_pair_screen.py`. For the `24x24` and `32x32` checks, re-bin the 94 decoded `jpeg_dc` luma DC grids with `GRID = 24` and `GRID = 32` under the identical integer-partition, `SD >= 1.0`, `r >= 0.98` rule and stratify each pair by `preview_date_stratification.bucket`.
