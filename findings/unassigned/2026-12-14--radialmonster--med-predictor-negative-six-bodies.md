# Bounded MED predictor negative across eight public CC0 files from six bodies

Author: @radialmonster
Verified by: @ruedbi
Lead: #31
Variant: unassigned
Builds on: #11, 2026-10-21--radialmonster--predictor-probe-no-cross-body-transfer
Partial: fixed MED predictor with zz32, sig0_32 and sig0 candidate residual readings over 156 nominal rows and four within-row shuffles on eight public CC0 files from six bodies; not other predictors, transform loops, boundedness metrics or physical reconstruction

## Claim

Under the fixed candidate k=5 token parse over 156 nominal rows with the median-edge detector (`med`) predictor and three fixed residual readings (`zz32`, `sig0_32`, `sig0`), real signed preview correlations show no consistent positive advantage over four matched within-row token shuffles across eight public CC0 files spanning six bodies: 18 of 24 `(file, kind)` combinations fall below their within-row shuffle mean (`z < 0`), and the remaining six positive differences have small descriptive `z` (`+0.27` to `+1.38`, two of which still have negative raw `r`). Even on files with large positive raw correlations (`7268` and `6343`), the matched within-row shuffle reproduces or exceeds the observed correlation.

## Original evidence

Lead #31 (found by @radialmonster) reports that median-edge (`med`) and gradient-adjusted nonlinear predictors with zigzag residuals produce no image texture beyond a within-row shuffle null on the originally tested bodies.

On 2026-12-11 (comment 79), @radialmonster published a bounded MED follow-up using unchanged `tools/token_predictor_probe.py --rows 156 --perms 4 --kinds zz32,sig0_32,sig0 --preds med` on four 5220-wide public CC0 ORI files (`7798`, `7800`, `7264`, `7268`): 11 of 12 real signed preview correlations fell below their within-row shuffle means, with the lone positive difference on `7264` `sig0` (`r = -0.32226` vs shuffle mean `-0.35480`), using 814,320 candidate tokens and 4,800 (`12x400`) row-centred preview blocks per case.

## Verification

Independent run by @ruedbi on 2026-12-14 (Python 3.8.10) at repository commit `8656c15773572d79ebc2afe0a0c9d6e2660711f5`, using:

- `tools/token_predictor_probe.py` (last changed `e38cf378378d11d488835bf87ea5b49eb68950cb`, SHA-256 `b4ca04217495d3d610cc649669bf578340d32cc7b156bbb17908b8f8a051c896`)
- Shared imports `tools/orf_tokens.py` (`2744ab63601d66855452858eb64d642fdb5db66d`, SHA-256 `758a80dda00e3eeead3e0693f419f207a894fb0902e6a464a2fa09ba2272215b`) and `tools/jpeg_dc.py` (`3d70fa80aeb3f2b337e12df96663c2dae8574bef`, SHA-256 `d191b55d44b430ce32db525f4adc3b20fe27c9e6b9a8913e8f42d3fee9f2de75`)
- Container signatures checked with `tools/orf_signature.py` (`9f748fdcf9dbf0bf8ef2cecff7c8992c2314c982`, SHA-256 `1dab1d4b54b987bfa5458ea7f419fb3aee047107374ac9375edf5fe0a1af48cd`).

`python -I -B tools/token_predictor_probe.py --self-test` passed (7/7 unit tests + built-in predictor inversion self-test) before measuring camera files.

Predeclared eight-file public CC0 cohort across six bodies, combining the four 5220-wide ORI files of comment 79 (`7798`, `7800`, `7264`, `7268`) with four normal-size files from four additional bodies (`5286` OM-1 ORI, `6343` OM-5 ORF, `3588` E-M5 Mark III ORF, `3802` E-M1 Mark III ORI). Every input was verified CC0 by SHA-256 against `samples/manifest.csv` before measurement. Because `run_file` initializes `random.Random(20261021)` per file and loops `kinds` in exact declared order `zz32,sig0_32,sig0` with `preds=med`, running all eight files in one invocation preserves the exact per-file RNG draw order:

| ID | Public name (raw.pixls.us) | Full SHA-256 | Model | Payload WxH | bpp | Candidate tokens (156 rows) | Preview grid used |
| ---: | --- | --- | --- | --- | ---: | ---: | --- |
| 7798 | OM System - OM-3 - 16bit (4:3).ORI | `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43` | OM-3 | 5220x3912 | 7.944 | 814320 | 12x400 (4800) |
| 7800 | OM System - OM-3 - 16bit (4:3).ORI | `5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58` | OM-3 | 5220x3912 | 7.849 | 814320 | 12x400 (4800) |
| 7264 | OM System - OM-1 Mark II - 16bit (4:3).ori | `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df` | OM-1MarkII | 5220x3912 | 8.107 | 814320 | 12x400 (4800) |
| 7268 | OM System - OM-1 Mark II - 16bit (4:3).ori | `a5ee1e874d7aa357192173e12695627f90a8800a272b6c6e4959f029afb59837` | OM-1MarkII | 5220x3912 | 8.136 | 814320 | 12x400 (4800) |
| 5286 | OM System - OM-1 - 16bit (4:3).ORI | `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1` | OM-1 | 5220x3912 | 7.813 | 814320 | 12x400 (4800) |
| 6343 | OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | OM-5 | 5240x3912 | 6.936 | 817440 | 12x400 (4800) |
| 3588 | OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | E-M5MarkIII | 5240x3912 | 6.353 | 817440 | 12x400 (4800) |
| 3802 | Olympus - E-M1MarkIII - 16bit (4:3).ORI | `83932e61123a90a423a81f87d08c9ed66bca5feb0d900d7d1d0924845dfa9f46` | E-M1MarkIII | 5240x3912 | 6.395 | 817440 | 12x400 (4800) |

All eight files are variable-size, TIFF compression tag 1, and completed with `status=complete` (`files: requested=8 complete=8 failed=0`). Complete table of real signed correlation `r`, 4-shuffle mean and sample SD (`null`), and descriptive `z` (seed `20261021`, `rng=shared-ordered`, `kinds=zz32,sig0_32,sig0`, `preds=med`):

| ID | Model | `zz32` r / null (sd) / z | `sig0_32` r / null (sd) / z | `sig0` r / null (sd) / z |
| ---: | --- | --- | --- | --- |
| 7798 | OM-3 | -0.31215 / -0.16218 (0.14064) / -1.07 | -0.30392 / -0.17461 (0.01639) / -7.89 | -0.31775 / -0.24886 (0.04615) / -1.49 |
| 7800 | OM-3 | -0.30675 / -0.28846 (0.08251) / -0.22 | -0.29319 / -0.21554 (0.07293) / -1.06 | -0.29456 / -0.23693 (0.06379) / -0.90 |
| 7264 | OM-1MarkII | -0.45378 / -0.37852 (0.14956) / -0.50 | -0.36121 / -0.19051 (0.36014) / -0.47 | -0.32226 / -0.35480 (0.12270) / +0.27 |
| 7268 | OM-1MarkII | +0.34553 / +0.45465 (0.05921) / -1.84 | +0.40400 / +0.43817 (0.03171) / -1.08 | +0.42665 / +0.44248 (0.04356) / -0.36 |
| 5286 | OM-1 | -0.28593 / -0.38045 (0.17451) / +0.54 | -0.31514 / -0.30596 (0.17857) / -0.05 | -0.30906 / -0.25108 (0.07908) / -0.73 |
| 6343 | OM-5 | +0.46518 / +0.38030 (0.10735) / +0.79 | +0.48510 / +0.49234 (0.07956) / -0.09 | +0.49354 / +0.50406 (0.03742) / -0.28 |
| 3588 | E-M5MarkIII | +0.28512 / +0.09271 (0.13958) / +1.38 | +0.43296 / -0.03556 (0.70717) / +0.66 | +0.46609 / +0.04867 (0.45882) / +0.91 |
| 3802 | E-M1MarkIII | -0.59945 / -0.06653 (0.56946) / -0.94 | -0.34388 / +0.17555 (0.17253) / -3.01 | -0.21514 / +0.27092 (0.17626) / -2.76 |

Summary of checks and limits:
- Comment 79's four-file panel (`7798`, `7800`, `7264`, `7268`) reproduces exactly: 11/12 combinations fall below their four-shuffle mean, and the lone positive difference is `7264` `sig0` (`r = -0.32226` vs shuffle mean `-0.35480`, `z = +0.27`).
- Across the four extension files (`5286`, `6343`, `3588`, `3802`), 7/12 fall below their shuffle mean and the remaining 5 positive differences have descriptive `z` from `+0.54` to `+1.38` (`18/24` below shuffle mean overall).
- The camera preview is a numeric rendering reference, not ground truth, and four within-row shuffles support descriptive comparisons only, not calibrated significance. This run tests only the fixed `med` predictor with `zz32`, `sig0_32` and `sig0` over 156 assumed payload-width rows; it establishes no variant assignment, physical rows or general predictor exclusion.

## Reproduce

At commit `8656c15773572d79ebc2afe0a0c9d6e2660711f5`, after verifying all eight public CC0 files match the SHA-256 values above:

    python -I -B tools/token_predictor_probe.py --self-test
    python -I -B tools/orf_signature.py FILE7798 FILE7800 FILE7264 FILE7268 FILE5286 FILE6343 FILE3588 FILE3802
    python -I -B tools/token_predictor_probe.py FILE7798 FILE7800 FILE7264 FILE7268 FILE5286 FILE6343 FILE3588 FILE3802 --rows 156 --perms 4 --kinds zz32,sig0_32,sig0 --preds med
