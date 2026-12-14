# Fixed prefix-fit head-32 stride preference does not hold in later bands across nine public CC0 files

Author: @radialmonster
Verified by: @ruedbi
Lead: #144
Variant: unassigned
Builds on: 2026-10-21--radialmonster--wide-row-stride-new-bodies, 2026-10-22--radialmonster--later-band-row-stride-drift
Partial: fixed head-32 prefix-fit stride versus nominal width W across start rows 0, 300, 1000 and 2000 (300 rows each) on nine public CC0 files spanning four bodies and normal and High Res modes; not later-band stride search, phase refits, physical rows or extra-token semantics

## Claim

At fixed head length 32 and 300 rows per band (`tools/token_band_profile.py`), previously fitted prefix strides S exceed nominal payload width W and give positive head-minus-rest q contrast on all 9 of 9 prefix bands (start row 0; descriptive `signed_mean_over_se` from `+3.240` to `+12.191`). Across the 27 predeclared later bands (start rows 300, 1000 and 2000, all complete at 300 rows with zero shortfall), only 12 retain positive contrast and only 10 retain both positive contrast and preference over nominal W (reproducing 7/18 positive and 6/18 positive-and-beating-W on the six original files of comment 87, plus 5/9 and 4/9 on three predeclared extension files). Several later bands reverse strongly negative (`z = -4.613` on 5284 row 1000, `-4.488` on 7262 row 300, `-3.771` on 6344 row 300).

## Original evidence

Lead #144 (found by @radialmonster) reports file-specific prefix row strides S wider than W on busy bodies, and earlier Partial findings (`2026-10-22--radialmonster--later-band-row-stride-drift`, `2026-11-12--radialmonster--wide-row-stride-om5-50-own-files`) showed prefix contrast fading in later bands.

On 2026-12-11 (comment 87), @radialmonster evaluated unchanged `tools/token_band_profile.py` with `--start-row 0 --start-row 300 --start-row 1000 --start-row 2000 --rows 300 --head 32` separately on six public CC0 files pairing each previously measured prefix-fit stride S with its nominal width W (`6343` 5472/5240, `5283` 6010/5220, `7796` 5581/5220, `7262` 5566/5220, `7267` 11425/10386, `7269` 9362/8172): 6/6 prefix bands had positive contrast beating W, while across 18 later bands 7 retained positive contrast and 6 retained both positive contrast and preference over W (all 48 stride/band profiles complete at 300 rows).

## Verification

Independent run by @ruedbi on 2026-12-14 (Python 3.8.10) at repository commit `21bb7a1e24d43954732e0e5204d559d31441c45a`, using:

- `tools/token_band_profile.py` (last changed `f3ab6f0d7247cc4f4be6daa84cc0b69b92c0c750`, SHA-256 `8211d2535517097033a444e49f9c3f5e0dc4af833be0d6d9b256e6db2ee31c46`)
- Shared import `tools/orf_signature.py` (`9f748fdcf9dbf0bf8ef2cecff7c8992c2314c982`, SHA-256 `1dab1d4b54b987bfa5458ea7f419fb3aee047107374ac9375edf5fe0a1af48cd`).

`python -I -B tools/test_token_band_profile.py` passed (6/6 tests) before measuring camera files.

Predeclared nine-file public CC0 cohort combining the six files of comment 87 (`6343`, `5283`, `7796`, `7262`, `7267`, `7269`) with three extension files whose prefix-fit strides were previously reported in #144 and `2026-10-21--radialmonster--wide-row-stride-new-bodies` (`5286` OM-1 ORI `S=5978/W=5220`, `5284` OM-1 High Res `S=8733/W=8180`, `6344` OM-5 High Res `S=8365/W=8200`). Every input matched its CC0 SHA-256 in `samples/manifest.csv` (`token_band_profile.py` also enforces exact SHA-256 verification on each run), and every file was run separately to preserve exact `(S, W)` pairing:

| ID | Public name (raw.pixls.us) | Full SHA-256 | Group / Mode | S / W | Consumed bits (2300*S tokens) |
| ---: | --- | --- | --- | --- | ---: |
| 6343 | OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | orig / normal 5240x3912 | 5472 / 5240 | 83258213 |
| 5283 | OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | orig / normal 5220x3912 | 6010 / 5220 | 95905567 |
| 7796 | OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | orig / normal 5220x3912 | 5581 / 5220 | 88955971 |
| 7262 | OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | orig / normal 5220x3912 | 5566 / 5220 | 87760406 |
| 7267 | OM System - OM-1 Mark II - 16bit (4:3).orf | `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` | orig / hires 10386x7792 (47-zero) | 11425 / 10386 | 180631990 |
| 7269 | OM System - OM-1 Mark II - 16bit (4:3).orf | `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec` | orig / hires 8172x6132 (47-zero) | 9362 / 8172 | 150833518 |
| 5286 | OM System - OM-1 - 16bit (4:3).ORI | `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1` | ext / normal 5220x3912 | 5978 / 5220 | 95343678 |
| 5284 | OM System - OM-1 - 16bit (4:3).ORF | `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf` | ext / hires 8180x6132 | 8733 / 8180 | 132929311 |
| 6344 | OM System - OM-5 - 16bit (4:3).ORF | `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512` | ext / hires 8200x6132 | 8365 / 8200 | 122154137 |

All 72 stride/band profiles (9 files x 2 strides x 4 start rows) completed with `ok=true`, `token_shortfall=0`, and `complete_rows=300`. Signed head-minus-rest mean and descriptive `signed_mean_over_se` (`z`) for stride S versus comparator W:

### Original six-file panel (48 profiles; prefix 6/6, later 7/18 positive, 6/18 positive and beating W)

| ID | S / W | Row 0: S mean (z) vs W mean (z) | Row 300: S mean (z) vs W mean (z) | Row 1000: S mean (z) vs W mean (z) | Row 2000: S mean (z) vs W mean (z) |
| ---: | --- | --- | --- | --- | --- |
| 6343 | 5472 / 5240 | +0.176511 (+10.588) vs +0.000032 (+0.001) | -0.020057 (-0.989) vs -0.002329 (-0.117) | -0.026446 (-1.377) vs -0.019706 (-1.132) | +0.003559 (+0.209) vs -0.004107 (-0.241) |
| 5283 | 6010 / 5220 | +0.172277 (+6.850) vs -0.016283 (-0.640) | -0.034590 (-1.595) vs +0.022551 (+0.966) | +0.002592 (+0.136) vs +0.005064 (+0.259) | -0.004097 (-0.213) vs -0.010612 (-0.598) |
| 7796 | 5581 / 5220 | +0.070317 (+3.240) vs -0.003531 (-0.173) | -0.013741 (-0.652) vs -0.006708 (-0.334) | -0.015667 (-0.618) vs -0.018340 (-0.698) | +0.020406 (+0.807) vs -0.026349 (-1.075) |
| 7262 | 5566 / 5220 | +0.307716 (+8.151) vs +0.057785 (+1.544) | -0.138991 (-4.488) vs -0.010766 (-0.315) | -0.052901 (-1.267) vs +0.011706 (+0.251) | -0.055717 (-1.347) vs +0.013087 (+0.314) |
| 7267 | 11425 / 10386 | +0.125541 (+3.774) vs -0.001926 (-0.062) | +0.025201 (+0.832) vs -0.004828 (-0.165) | +0.012219 (+0.373) vs -0.000802 (-0.028) | -0.015309 (-0.436) vs -0.033720 (-0.978) |
| 7269 | 9362 / 8172 | +0.217763 (+5.535) vs -0.000697 (-0.019) | -0.016814 (-0.495) vs +0.011851 (+0.331) | +0.148192 (+3.621) vs +0.017055 (+0.417) | +0.083064 (+2.024) vs -0.024046 (-0.555) |

### Extension three-file panel (24 profiles; prefix 3/3, later 5/9 positive, 4/9 positive and beating W)

| ID | S / W | Row 0: S mean (z) vs W mean (z) | Row 300: S mean (z) vs W mean (z) | Row 1000: S mean (z) vs W mean (z) | Row 2000: S mean (z) vs W mean (z) |
| ---: | --- | --- | --- | --- | --- |
| 5286 | 5978 / 5220 | +0.155496 (+6.029) vs +0.010088 (+0.393) | +0.034143 (+1.475) vs +0.000294 (+0.013) | +0.007356 (+0.389) vs +0.013392 (+0.672) | +0.000855 (+0.051) vs -0.008011 (-0.446) |
| 5284 | 8733 / 8180 | +0.286417 (+12.191) vs +0.008608 (+0.323) | +0.012391 (+0.523) vs -0.007996 (-0.323) | -0.104756 (-4.613) vs +0.002855 (+0.123) | -0.022413 (-1.097) vs -0.015995 (-0.773) |
| 6344 | 8365 / 8200 | +0.193686 (+11.295) vs +0.017930 (+0.867) | -0.067583 (-3.771) vs -0.013926 (-0.733) | +0.002848 (+0.140) vs -0.013699 (-0.705) | -0.040800 (-2.418) vs +0.015934 (+0.835) |

Summary of checks and limits:
- Every aggregate count of comment 87 reproduces exactly: 6/6 prefix bands positive and beating W, 7/18 later bands positive, 6/18 later bands positive and beating W (both under `mean_head_minus_rest` and `signed_mean_over_se`), and 48/48 complete 300-row profiles.
- The three predeclared extension files reproduce the same decay: 3/3 strong prefix peaks (`z = +6.029` to `+12.191`) dropping to 5/9 positive and 4/9 positive-and-beating-W across later bands, including strong negative reversals on 5284 (`z = -4.613`) and 6344 (`z = -3.771`, `-2.418`).
- These fixed absolute-token-phase folds use the candidate k=5 parser with zero extra escape bits and no later-band stride search or phase refit. They do not assign variant membership to these files, establish physical rows or separate true stride change from cumulative phase drift.

## Reproduce

At commit `21bb7a1e24d43954732e0e5204d559d31441c45a`, after verifying all nine public CC0 files match the SHA-256 values above:

    python -I -B tools/test_token_band_profile.py

And separately for each `(ID, PUBLIC_NAME, SHA256, FILE, S, W)` tuple in the table above:

    python -I -B tools/token_band_profile.py --sample ID "PUBLIC_NAME" SHA256 FILE --stride S --stride W --start-row 0 --start-row 300 --start-row 1000 --start-row 2000 --rows 300 --head 32
