# Whole-code zigzag and suffix bridge-energy negatives across twelve public CC0 files

Author: @radialmonster
Verified by: @ruedbi
Lead: #32
Variant: unassigned
Builds on: #11, 2026-10-21--radialmonster--six-file-suffix-bridge-range-correction, 2026-11-20--radialmonster--fixed-support-bridge-scale-ratios
Partial: q-inclusive whole-code zigzag (u=32*q+s) and suffix-only detrended bridge-energy ratios on twelve named public CC0 files (six normal and six High Res across six bodies), compared against exact within-lane permutation expectations; not undetrended growth, adaptive-k variants, physical lanes or other #32 readings

## Claim

Under the fixed 262,144-token candidate k=5 parse (128-token blocks, escape blocks with q >= 17 omitted, 1 and 2 lanes with absolute token parity), neither whole-code zigzag (`zigzag_u32` of `u = 32*q + s`) nor `signed_digit` reaches the 0.5 pooled detrended bridge-energy threshold in any of 48 comparisons across twelve public CC0 files from six bodies (six normal-size and six High Res). All 24 `zigzag_u32` ratios lie between 0.983220 and 1.129033 (straddling 1.0), and all 120 pooled ratios across all five tested mappings (`u32`, `zigzag_u32`, `signed_digit`, `signed_low3`, `unsigned_suffix`) exceed 0.5. Both independent tools (`tools/q_value_bridge_probe.py` and `tools/value_map_window_probe.py`) agree exactly on consumed-bit endpoints and retained block indices on all twelve files.

## Original evidence

Lead #32 (found by @radialmonster) lists candidate value mappings not supported on the originally tested bodies, including Rice zigzag of `u = 32*q + s` and `signed_digit = 4*(b4 b3) + (b1 b0) - 8*b2`. Earlier verified findings (`2026-10-21--radialmonster--partial-suffix-bridge-energy`, range-corrected in `2026-10-21--radialmonster--six-file-suffix-bridge-range-correction`) covered only suffix-only mappings on six files, leaving the q-inclusive `u = 32*q + s` mappings unverified in `findings/`.

On 2026-12-11, @radialmonster published public measurements on #32 using unchanged `tools/q_value_bridge_probe.py` (comments 77, 83, 85) and `tools/value_map_window_probe.py` (comment 85), including an eight-file normal/High Res panel (5283, 5284, 6343, 6344, 7262, 7263, 7796, 7797) where 0/32 `signed_digit` and `zigzag_u32` cells reached 0.5 and both tools agreed on endpoints and retained blocks, alongside individual `q_value_bridge_probe.py` ratios for 5284, 6344, 7262, 7797, 3573, 3588 and 3801.

## Verification

Independent run by @ruedbi on 2026-12-14 (Python 3.8.10) at repository commit `832effb6b24abc8726e74fc6bdd842c06ef696a0`, using:

- `tools/q_value_bridge_probe.py` (last changed `d4493a47dad7a618e05b532898e8bcc81f5df5a0`, SHA-256 `b2b8fa70d7500d0d083c468c269012858c5385314dff5e1a364fb63ab0749158`)
- `tools/value_map_window_probe.py` (last changed `ec65927a12537db7b89a05a17789f67786e76daf`, SHA-256 `ab77bc1695fd14d44d4b4728eedc0532feb972c0ab90a70cb61eb2ee831cfed9`)
- Shared imports: `tools/value_map_probe.py` (`45e964d8f831d78d975cdd89747bbaef6cb47954`, SHA-256 `969017e385bf22b10eb9d2b99c53becf5ba2e15b91d4cf918249da92fd7cb548`), `tools/suffix_joint_probe.py` (`121bbe12b663b381e9146db17d68db63a11a4d5a`, SHA-256 `c16c0f55bff91897a949cd94cc8c64d8117568d7ce215a735c6f1ae04d092f18`), `tools/orf_tokens.py` (`2744ab63601d66855452858eb64d642fdb5db66d`, SHA-256 `758a80dda00e3eeead3e0693f419f207a894fb0902e6a464a2fa09ba2272215b`), and `tools/orf_signature.py` (`9f748fdcf9dbf0bf8ef2cecff7c8992c2314c982`, SHA-256 `1dab1d4b54b987bfa5458ea7f419fb3aee047107374ac9375edf5fe0a1af48cd`).

All 16 unit tests (`test_q_value_bridge_probe.py` 13 tests, `test_value_map_window_probe.py` 3 tests) passed before measuring camera files.

Predeclared 12-file public CC0 cohort across six bodies (six normal-size and six High Res), combining the eight files of comment 85 (5283/5284 OM-1, 6343/6344 OM-5, 7262/7263 OM-1 Mark II, 7796/7797 OM-3) with four extension files from two bodies outside that eight-file panel (3800/3801 E-M1 Mark III and 3588/3573 E-M5 Mark III; 3800 was also absent from comments 77, 79, 81 and 83). Every local file was verified CC0 by SHA-256 against `samples/manifest.csv` (6343 and 6344 were freshly downloaded via `tools/pixls_samples.py download` with CC0 verification):

| ID | Public name (raw.pixls.us) | Full SHA-256 | Model | Mode / WxH | bpp | Consumed bits | Retained / 2048 blocks | Escapes |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 5283 | OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | OM-1 | normal 5220x3912 | 7.836 | 1822446 | 1787 | 313 |
| 5284 | OM System - OM-1 - 16bit (4:3).ORF | `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf` | OM-1 | hires 8180x6132 | 6.947 | 1727504 | 1973 | 83 |
| 6343 | OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | OM-5 | normal 5240x3912 | 6.936 | 1725464 | 2014 | 34 |
| 6344 | OM System - OM-5 - 16bit (4:3).ORF | `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512` | OM-5 | hires 8200x6132 | 6.494 | 1656283 | 2038 | 10 |
| 7262 | OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | OM-1MarkII | normal 5220x3912 | 8.078 | 1790936 | 1292 | 1156 |
| 7263 | OM System - OM-1 Mark II - 16bit (4:3).orf | `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba` | OM-1MarkII | hires 8180x6132 | 7.191 | 1686581 | 1948 | 105 |
| 7796 | OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | OM-3 | normal 5220x3912 | 7.764 | 1846686 | 1565 | 557 |
| 7797 | OM System - OM-3 - 16bit (4:3).ORF | `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f` | OM-3 | hires 8180x6132 | 6.993 | 1768126 | 1994 | 58 |
| 3800 | Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | E-M1MarkIII | normal 5240x3912 | 6.425 | 1725196 | 2046 | 2 |
| 3801 | Olympus - E-M1MarkIII - 16bit (4:3).ORF | `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c` | E-M1MarkIII | hires 8200x6132 | 6.033 | 1585318 | 2044 | 6 |
| 3588 | OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | E-M5MarkIII | normal 5240x3912 | 6.353 | 1595569 | 2047 | 1 |
| 3573 | Olympus - E-M5 Mark III - 16bit (4:3).ORF | `391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e` | E-M5MarkIII | hires 10400x7792 | 6.479 | 1748164 | 2045 | 5 |

All twelve files are single-strip, variable-size, TIFF compression tag 1, returned 262,144 tokens with zero shortfall, and matched exactly between `q_value_bridge_probe.py` and `value_map_window_probe.py` on `sha256`, consumed-bit endpoint, and every retained block index.

Pooled bridge-energy ratios `R_pool = sum(E) / sum(N)` (normal and High Res reported separately):

### Normal-size files (6 files, 6 bodies)

| ID | Model | `zigzag_u32` 1 / 2 lanes | `u32` 1 / 2 lanes | `signed_digit` 1 / 2 lanes | `signed_low3` 1 / 2 lanes | `unsigned_suffix` 1 / 2 lanes |
| ---: | --- | --- | --- | --- | --- | --- |
| 5283 | OM-1 | 1.024127 / 0.983598 | 1.301222 / 1.128680 | 1.014033 / 0.999012 | 1.116065 / 1.034395 | 1.163499 / 1.081964 |
| 6343 | OM-5 | 1.036757 / 1.004707 | 3.129115 / 1.989084 | 1.091014 / 1.036478 | 1.278014 / 1.094736 | 1.719142 / 1.304408 |
| 7262 | OM-1MarkII | 1.034809 / 1.024196 | 3.198206 / 2.044356 | 1.030985 / 1.025915 | 1.297901 / 1.103036 | 1.780442 / 1.351005 |
| 7796 | OM-3 | 0.993443 / 0.996186 | 1.216485 / 1.084722 | 1.031046 / 1.017159 | 1.045124 / 1.022759 | 1.158287 / 1.048426 |
| 3800 | E-M1MarkIII | 0.983220 / 0.994638 | 1.022405 / 0.971499 | 1.028278 / 0.974580 | 1.031485 / 0.966816 | 1.122688 / 1.044534 |
| 3588 | E-M5MarkIII | 1.012074 / 0.994093 | 1.692796 / 1.151370 | 0.615537 / 0.761278 | 0.782132 / 0.730240 | 1.025481 / 0.933615 |

### High Res files (6 files, 6 bodies)

| ID | Model | `zigzag_u32` 1 / 2 lanes | `u32` 1 / 2 lanes | `signed_digit` 1 / 2 lanes | `signed_low3` 1 / 2 lanes | `unsigned_suffix` 1 / 2 lanes |
| ---: | --- | --- | --- | --- | --- | --- |
| 5284 | OM-1 | 1.011852 / 0.988391 | 2.646196 / 1.760400 | 1.106821 / 1.050841 | 1.402620 / 1.160403 | 1.748783 / 1.359821 |
| 6344 | OM-5 | 1.129033 / 1.056960 | 6.258786 / 3.476468 | 1.668462 / 1.330508 | 2.314958 / 1.604270 | 3.606917 / 2.232758 |
| 7263 | OM-1MarkII | 1.047427 / 1.020878 | 4.745026 / 2.735867 | 1.370042 / 1.187255 | 2.270613 / 1.616726 | 3.161809 / 1.963486 |
| 7797 | OM-3 | 1.073210 / 1.021720 | 2.491811 / 1.702016 | 1.109169 / 1.056851 | 1.504113 / 1.238101 | 2.015641 / 1.449971 |
| 3801 | E-M1MarkIII | 1.051665 / 1.034202 | 1.702401 / 1.155304 | 0.660091 / 0.757596 | 0.819160 / 0.767421 | 0.961328 / 0.869686 |
| 3573 | E-M5MarkIII | 1.010458 / 0.985542 | 0.956586 / 0.943189 | 1.044279 / 0.991978 | 1.055741 / 0.983948 | 1.129416 / 1.075111 |

Key checks and limits:
- Every published ratio from comments 77 and 83 (7262, 5284, 6344, 7797, 3801, 3588, 3573) matches to all six reported decimal places, and comment 85's 0/32 result reproduces exactly alongside 0/16 on the four extension files (0/48 total for `signed_digit` and `zigzag_u32`; 0/120 across all five mappings).
- On low-escape files 3588 (E-M5 Mark III normal) and 3801 (E-M1 Mark III High Res), `signed_digit` drops well below 1.0 (0.615537 and 0.660091 one-lane) while `zigzag_u32` remains above 1.0 (1.012074 and 1.051665 one-lane).
- Across all twelve files, `zigzag_u32` has lower ratio than `u32` in 11/12 one-lane and 10/12 two-lane comparisons (reversing on 3573 in both lane counts and 3800 in two lanes), while remaining near or above its own exact permutation mean (0.983220..1.129033) in every case.
- Detrended bridge energy removes linear drift and compares each mapping against its own multiset permutation mean; it does not test undetrended growth, physical channels, capture independence, escape syntax or a decoder.

## Reproduce

At commit `832effb6b24abc8726e74fc6bdd842c06ef696a0`, after verifying all twelve public CC0 files match the SHA-256 values above:

    python -I -B tools/test_q_value_bridge_probe.py
    python -I -B tools/test_value_map_window_probe.py
    python -I -B tools/q_value_bridge_probe.py --sample 5283 "OM System - OM-1 - 16bit (4:3).ORF" FILE5283 --sample 5284 "OM System - OM-1 - 16bit (4:3).ORF" FILE5284 --sample 6343 "OM System - OM-5 - 16bit (4:3).ORF" FILE6343 --sample 6344 "OM System - OM-5 - 16bit (4:3).ORF" FILE6344 --sample 7262 "OM System - OM-1 Mark II - 16bit (4:3).orf" FILE7262 --sample 7263 "OM System - OM-1 Mark II - 16bit (4:3).orf" FILE7263 --sample 7796 "OM System - OM-3 - 16bit (4:3).ORF" FILE7796 --sample 7797 "OM System - OM-3 - 16bit (4:3).ORF" FILE7797 --sample 3800 "Olympus - E-M1MarkIII - 16bit (4:3).ORF" FILE3800 --sample 3801 "Olympus - E-M1MarkIII - 16bit (4:3).ORF" FILE3801 --sample 3588 "OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF" FILE3588 --sample 3573 "Olympus - E-M5 Mark III - 16bit (4:3).ORF" FILE3573

And for each of the twelve `(ID, PUBLIC_NAME, FILE)` entries above:

    python -I -B tools/value_map_window_probe.py --sample ID "PUBLIC_NAME" FILE --measured-by ruedbi --start-token 0 --max-tokens 262144
