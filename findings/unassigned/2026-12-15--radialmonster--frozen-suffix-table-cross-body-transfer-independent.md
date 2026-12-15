# The frozen suffix table across normal-mode and High Res bodies (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #876
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--frozen-suffix-table-cross-body-transfer
Builds on: #155, #803, #840, 2026-11-04--radialmonster--suffix-luma-table-weak-transfer, 2026-11-20--radialmonster--frozen-suffix-table-cross-body-transfer

## Claim

Independent reproduction of `2026-11-20--radialmonster--frozen-suffix-table-cross-body-transfer` (lead #876) by a different contributor (`@ruedbi`) reproduces the exact 1995-fitted 32-entry table SHA-256 (`c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f`), all five original target Pearson `r` and `R2` values, and all 20 within-row shuffle `r` values to eight decimal places (1997, 3800, 6343, 3801, 5283). Extending the exact same frozen table to four additional public CC0 normal-mode bodies not used in lead #876 (E-M5 Mark III 3588, OM-1 Mark II 7262, OM-3 7796, and OM-5 Mark II 8549) shows that normal-mode transfer is also file/body-dependent: calm E-M5 Mark III 3588 achieves strong positive transfer (`r = +0.21782963`, `R2 = +0.03076440`, above all four shuffles), 7262 (`+0.01434451`) and 8549 (`+0.01919372`) are weakly positive above all four shuffles with negative `R2`, while OM-3 7796 (`-0.01646378`) fails.

## Original evidence

See `2026-11-20--radialmonster--frozen-suffix-table-cross-body-transfer` (lead #876, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/suffix_table_cross_body_probe.py`). Using the 1995-fitted table (`c7162dbb...`), E-M1 Mark II control 1997 (`+0.10555837`) and High Res E-M1 Mark III 3801 (`+0.60330564`) passed the positive-above-all-four-shuffles rule, while normal-mode 3800 (`-0.00335946`), 6343 (`-0.00848141`), and 5283 (`-0.00153120`) failed.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `d1a6c49` using `python -I -B tools/test_suffix_table_cross_body_probe.py` (4/4 unit tests passed) and `python -I -B tools/suffix_table_cross_body_probe.py` (`6a0cd8c2143049ff0c3882a5bf4dd2caafa00da3`) under Python 3.8.10. All ten local CC0 files (1995 training, five original targets, four new-body extensions) matched `samples/manifest.csv` by SHA-256:

- Original training and targets (`1995`, `1997`, `3800`, `6343`, `3801`, `5283`): identical SHA-256 digests and public names to `2026-11-20--radialmonster--frozen-suffix-table-cross-body-transfer`.
- Four additional public CC0 normal-mode targets:
  - 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` (`5240x3912`, `46x400`, DC quantizer `9`)
  - 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` (`5220x3912`, `46x400`, DC quantizer `44`)
  - 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` (`5220x3912`, `46x400`, DC quantizer `45`)
  - 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` (`5240x3912`, `46x400`, DC quantizer `16`)

### Exact reproduction (`--phase verification`) and four-body extension

Fitted 1995 table SHA-256 (big-endian binary64): `c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f` (identical to the Python 3.14 original).

| Target | Role | Observed r | R2 | Pass | Four shuffled r values in draw order |
|---|---|---:|---:|---|---|
| 1997 E-M1 Mark II | original | +0.10555837 | +0.00818347 | yes | +0.00865748, -0.01544419, -0.00086859, -0.00250379 |
| 3800 E-M1 Mark III | original | -0.00335946 | -0.00157263 | no | -0.00127654, -0.00022999, -0.00134604, +0.00177945 |
| 6343 OM-5 | original | -0.00848141 | -0.01395162 | no | -0.00353132, -0.00152648, -0.00200756, -0.00069597 |
| 3801 E-M1 Mark III High Res | original | +0.60330564 | +0.03178203 | yes | +0.00095467, -0.01070226, -0.00560462, -0.01156816 |
| 5283 OM-1 | original | -0.00153120 | -0.01876655 | no | +0.00528136, -0.00574458, +0.01291441, +0.00352639 |
| 3588 E-M5 Mark III | extension | +0.21782963 | +0.03076440 | yes | -0.00467890, -0.00224505, +0.00103882, -0.00859296 |
| 7262 OM-1 Mark II | extension | +0.01434451 | -0.02051336 | yes | -0.01709194, -0.00388809, -0.00979762, +0.00455401 |
| 7796 OM-3 | extension | -0.01646378 | -0.09919801 | no | -0.00779748, -0.00367588, -0.00756719, +0.00228388 |
| 8549 OM-5 Mark II | extension | +0.01919372 | -0.00547700 | yes | -0.00539076, +0.00298177, +0.00405739, -0.00167537 |

All five original targets and all 20 original shuffle values match `2026-11-20--radialmonster--frozen-suffix-table-cross-body-transfer` to all eight decimal places.

Limits: as in the original finding, mode, scene, preview rendering, and nominal registration are entangled, and no physical row boundaries, pixel values, or codec follow.

## Reproduce

At `d1a6c49` (`tools/suffix_table_cross_body_probe.py` at `6a0cd8c2143049ff0c3882a5bf4dd2caafa00da3`), run:

    python -I -B tools/test_suffix_table_cross_body_probe.py
    python -I -B tools/suffix_table_cross_body_probe.py --phase verification --train TRAIN1995 --sample 1997 FILE1997 --sample 3800 FILE3800 --sample 6343 FILE6343 --sample 3801 FILE3801 --sample 5283 FILE5283

For the four additional normal-mode bodies (`3588`, `7262`, `7796`, `8549`), call `suffix_table_cross_body_probe.run("extension", TRAIN1995, ...)` with their manifest metadata added to `samples`.
