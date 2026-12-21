# Marginal token-phase MI and held-out phase-context gains across twelve public CC0 files

Author: @radialmonster
Verified by: @ruedbi
Lead: #30
Variant: unassigned
Partial: marginal token-phase mutual information and held-out even/odd 128-token block phase-context log-loss gains at moduli 2 through 8 across twelve public CC0 files (first 262,144 complete tokens, zero extra escape bits, q at least 17 omitted); not #30's private conditional-context figures, physical column alignment or other #30 negatives
Builds on: #11, #153, #179, #191, #203

## Claim

Using unchanged `tools/token_phase_probe.py` and `tools/token_phase_context_probe.py` (first `262,144` complete candidate tokens from payload bit zero, `q` zeros + stop bit + 5-bit suffix, zero extra escape bits, moduli `m = 2..8`):

1. All six files of `stats/lead30-phase-public-cohort.json` (`241` E-P3, `1079` E-PM1, `1051` E-M1, `4126` E-M10 Mark IV, `4132` E-M10 Mark IV, `6946` TG-7) reproduce identically across all 42 marginal contingency tables (`plugin_mi_bits` matching within `1e-12`), confirming `1/6` (`4132` alone) meets `MI(2) > MI(3)` and `MI(2) > MI(5)`.
2. All six files of `stats/lead30-heldout-phase-public-cohort.json` reproduce identically across all 42 held-out even-block train / odd-block test contingency tables (`gain_vs_context_bits` matching within `1e-12`), confirming `0/6` meet the strict all-even-moduli-positive (`m = 2, 4, 6, 8`) held-out criterion (including `4132`, which has positive `m = 2` gain `+0.00003331` but negative `m = 4, 6, 8` gains).
3. Reproducing the `#153`/`#203` baseline (`1993` passes both criteria; `6343` fails both) and extending both tools to four additional public CC0 bodies (`3588` E-M5 Mark III, `3800` E-M1 Mark III, `7262` OM-1 Mark II, `7796` OM-3) shows that calm 5240-wide E-M5 Mark III `3588` (`1` escape in `262,144` tokens) strongly passes both criteria with even larger amplitude than `1993`: marginal `MI(2, 4, 6, 8) = 0.00147161..0.00160759` bits versus `MI(3) = 0.00000537` bits, and held-out even-modulus gains `+0.00223297`, `+0.00240877`, `+0.00213279`, and `+0.00231832` bits/target (all odd moduli strictly negative), while `3800`, `7262`, and `7796` fail both criteria (`0/3`).

Thus even-parity phase structure transfers to calm `S = W` E-M5 Mark III `3588` (at ~2.5x `1993`'s held-out gain, exceeding `#30`'s descriptive `0.0003` bit reference), while failing to transfer to `9/12` tested files on marginal MI and `10/12` on held-out all-even gains. No physical column alignment, stationarity, or decoding rule follows.

## Original evidence

Lead `#30` (by `@radialmonster`, 2026-10-19) noted that adding column modulo `m = 2..8` to the context gave zero gain (within `0.0003` bit) and that `H(b2b4 | t mod 2)` equaled `H(b2b4)` on its private tests. Subsequent unverified public cohort reports under `#30` introduced `tools/token_phase_probe.py` (`stats/lead30-phase-public-cohort.md` / `.json`, `1/6` passing `MI(2) > MI(3)` and `MI(2) > MI(5)`) and `tools/token_phase_context_probe.py` (`stats/lead30-heldout-phase-public-cohort.md` / `.json`, `0/6` passing all-even-moduli positive held-out Jeffreys log-loss gain for `Y = b2(t)`, `C = 2*b4(t-1) + b2(t-2)`).

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `44003aa`, `tools/token_phase_probe.py` at `ac8a3d1f0086d76145b05c0fc2a8b9badc7f7cf5`, `tools/token_phase_context_probe.py` at `61cbbf635ec05bf68f5b40f98326fcc9afe247fd`). All twelve public CC0 files matched their `samples/manifest.csv` SHA-256 digests before running. Tool unit tests passed: `tools/test_token_phase_probe.py` (`rc = 0`) and `tools/test_token_phase_context_probe.py` (`rc = 0`). All twelve files returned `262,144` complete tokens with `0` shortfall and `0` failures.

Exact comparison against `stats/lead30-phase-public-cohort.json` (`6/6` exact integer contingency tables, all 42 `plugin_mi_bits` within `1e-12`) and `stats/lead30-heldout-phase-public-cohort.json` (`6/6` exact retained train/test block counts and all 42 train/test tables, all 42 `gain_vs_context_bits` within `1e-12`).

### Marginal plug-in MI (`tools/token_phase_probe.py`, bits at `m = 2, 3, 4, 5, 6, 7, 8`)

| Public ID and name | SHA-256 | Escapes | `MI(2)>MI(3),MI(5)` | `m=2` | `m=3` | `m=4` | `m=5` | `m=6` | `m=7` | `m=8` |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1993, Olympus - E-M1MarkII - 16bit (4:3).ORF | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | 1 | True | 0.00101263 | 0.00000920 | 0.00107528 | 0.00003610 | 0.00104463 | 0.00006012 | 0.00110856 |
| 6343, OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | 34 | False | 0.00002667 | 0.00001230 | 0.00002685 | 0.00004085 | 0.00005652 | 0.00006128 | 0.00006836 |
| 241, Olympus - E-P3 - 16bit (4:3).ORF | `540edabdd9d4e6ef8602f56443730cc3133d714dc4d3d2c607e2f0aa6be5cbcd` | 3 | False | 0.00001491 | 0.00001349 | 0.00003754 | 0.00003114 | 0.00003537 | 0.00005743 | 0.00006138 |
| 1079, Olympus - E-PM1 - 16bit (4:3).ORF | `db8a564def35efaadf72cf74de92fa3959b2ab44bee4e0ec7876305830c59765` | 55 | False | 0.00000547 | 0.00002511 | 0.00002304 | 0.00003073 | 0.00004805 | 0.00008207 | 0.00003471 |
| 1051, Olympus - E-M1 - 16bit (4:3).orf | `19ba17e778ae802d4039f0e88bb1cd68825780788b8058c479067e32b9a63eda` | 3 | False | 0.00000335 | 0.00001403 | 0.00001511 | 0.00001905 | 0.00002872 | 0.00003576 | 0.00003291 |
| 4126, Olympus - E-M10 Mark IV - 16bit (4:3).ORF | `ce03e936cb2e8131343e7045a3249f78477bd2ae944e121ace72058b89fef509` | 1 | False | 0.00001694 | 0.00002350 | 0.00004230 | 0.00001427 | 0.00008617 | 0.00006490 | 0.00007881 |
| 4132, Olympus - E-M10 Mark IV - 16bit (4:3).ORF | `77b67d898f85d3d738cb16daf9740c0fcf078ce9662c381994604ac540ce36b4` | 3 | True | 0.00067729 | 0.00000946 | 0.00067825 | 0.00003193 | 0.00071188 | 0.00004734 | 0.00070702 |
| 6946, OM System - TG-7 - 16bit (4:3).ORF | `4f7344c67bfcfcfec45f754195ba612fc2ad6312f5fab87812bf04b9e9e7d46a` | 2235 | False | 0.00000238 | 0.00002448 | 0.00002106 | 0.00004222 | 0.00004185 | 0.00002516 | 0.00004703 |
| 3588, OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | 1 | True | 0.00147161 | 0.00000537 | 0.00157594 | 0.00002286 | 0.00151161 | 0.00004149 | 0.00160759 |
| 3800, Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | 2 | False | 0.00000920 | 0.00002409 | 0.00001749 | 0.00003523 | 0.00006482 | 0.00008335 | 0.00005513 |
| 7262, OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | 1156 | False | 0.00000301 | 0.00000834 | 0.00001679 | 0.00002192 | 0.00002105 | 0.00006579 | 0.00005586 |
| 7796, OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | 557 | False | 0.00001012 | 0.00002155 | 0.00001763 | 0.00002180 | 0.00003801 | 0.00003302 | 0.00006405 |

### Held-out phase-context gains (`tools/token_phase_context_probe.py`, bits/target at `m = 2..8`)

| Public ID | Retained train/test blocks | Baseline loss (bits) | All even > 0 | `m=2` | `m=3` | `m=4` | `m=5` | `m=6` | `m=7` | `m=8` |
| ---: | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1993 | `1023 / 1024` | 0.827177 | True | +0.00090221 | -0.00002112 | +0.00086406 | -0.00010807 | +0.00075608 | -0.00014093 | +0.00081894 |
| 6343 | `1006 / 1008` | 0.977009 | False | -0.00010664 | -0.00000356 | -0.00011982 | -0.00011690 | -0.00018450 | -0.00004070 | -0.00018232 |
| 241 | `1022 / 1023` | 0.994931 | False | -0.00002503 | -0.00001459 | -0.00002968 | -0.00002492 | -0.00007294 | -0.00005980 | -0.00004044 |
| 1079 | `997 / 1002` | 0.996412 | False | +0.00003087 | +0.00002276 | -0.00000886 | -0.00016270 | +0.00005182 | -0.00021061 | -0.00013203 |
| 1051 | `1023 / 1023` | 0.999699 | False | -0.00001636 | -0.00007740 | +0.00000270 | +0.00000385 | -0.00008744 | -0.00008883 | -0.00007827 |
| 4126 | `1023 / 1024` | 0.993201 | False | -0.00000078 | -0.00000325 | -0.00010774 | -0.00006354 | +0.00000079 | -0.00013190 | -0.00012885 |
| 4132 | `1023 / 1023` | 0.982585 | False | +0.00003331 | -0.00008074 | -0.00002836 | -0.00005269 | -0.00009251 | -0.00028880 | -0.00008258 |
| 6946 | `531 / 540` | 0.999009 | False | +0.00000674 | +0.00003115 | -0.00010288 | -0.00017875 | -0.00002185 | -0.00035532 | -0.00035327 |
| 3588 | `1023 / 1024` | 0.834960 | True | +0.00223297 | -0.00008452 | +0.00240877 | -0.00011386 | +0.00213279 | -0.00005729 | +0.00231832 |
| 3800 | `1023 / 1023` | 0.992306 | False | -0.00001297 | -0.00004418 | -0.00011673 | -0.00000057 | -0.00004693 | -0.00013667 | -0.00021831 |
| 7262 | `646 / 646` | 0.944372 | False | +0.00000257 | -0.00009251 | -0.00010719 | -0.00017281 | -0.00009847 | -0.00036417 | -0.00012605 |
| 7796 | `789 / 776` | 0.997147 | False | -0.00001143 | -0.00011927 | -0.00006334 | -0.00013168 | -0.00017035 | -0.00009338 | -0.00015480 |

Limitations: finite-sample plug-in MI has unequal degrees of freedom across moduli; adjacent even/odd 128-token blocks can remain dependent; heavy escape-block omission affects `6946`, `7262`, and `7796` without repairing post-escape framing; all twelve inputs are previously studied public CC0 files; and no calibrated significance test, physical column alignment, or decoder follows.

## Reproduce

At repo commit `44003aa` (`tools/token_phase_probe.py` at `ac8a3d1f0086d76145b05c0fc2a8b9badc7f7cf5`, `tools/token_phase_context_probe.py` at `61cbbf635ec05bf68f5b40f98326fcc9afe247fd`), run the unit tests and both tools on the twelve hash-verified public CC0 files listed above:

```sh
python -I -B tools/test_token_phase_probe.py
python -I -B tools/test_token_phase_context_probe.py
python -I -B tools/token_phase_probe.py --sample ID PUBLIC_NAME FILE [...]
python -I -B tools/token_phase_context_probe.py --sample ID PUBLIC_NAME FILE [...]
```
