# Single-suffix exact block-permutation match ratios across thirteen public CC0 bodies

Author: @radialmonster
Verified by: @ruedbi
Lead: #31
Variant: unassigned
Partial: single-suffix equality ratios against exact conditional W-block permutation means at lags 1, 2, 3, 4, W-2, W, W+2, 2W-2, 2W and 2W+2 across thirteen public CC0 bodies (first 262,144 complete tokens truncated to complete W-token blocks, zero extra escape bits, q at least 17 omitted); not #31's private shuffle figures, dictionary coding, predictors or physical rows
Builds on: #11, #89, #852

## Claim

Using unchanged `tools/suffix_match_probe.py` (first `262,144` complete candidate tokens from payload bit zero, `q` zeros + stop bit + 5-bit suffix, zero extra escape bits, truncated to complete `W`-token blocks, endpoint `q >= 17` omitted, exact conditional block-permutation expected match rate across the ten lags `1, 2, 3, 4, W-2, W, W+2, 2W-2, 2W, 2W+2`):

1. All three files of `tools/cohorts/lead31-suffix-matches-v1-helper002-replication.json` (`1803` E-3, `241` E-P3, `1051` E-M1) match `stats/lead31-suffix-matches-helper002-replication.json` identically in every exact rational ratio, rate, and count (`30/30` lag rows exact; lag 2 below `1.0` on `1/3`: `1803` `0.956282`, `241` `1.000670`, `1051` `1.000833`).
2. All six files of the earlier discovery (`3800`, `1331`, `3210`) and validation (`3573`, `3970`, `4126`) cohorts reproduce cleanly (`5/6` have lag 2 below `1.0`; `3573` E-M5 Mark III High Res has lag 2 `1.012985` above `1.0`).
3. Extending the identical metric to four additional public CC0 bodies (`3588` E-M5 Mark III normal, `7262` OM-1 Mark II, `7796` OM-3, `8549` OM-5 Mark II) yields a 13-body summary in which:
   - Lag `1` exceeds the exact conditional block-permutation mean on `13/13` bodies (`1.001928..1.213326`).
   - Lag `2` is below the conditional mean on `8/13` bodies (`0.782668..0.994487`) and above it on `5/13` bodies (`1.000670..1.074148`, including `7262` OM-1 Mark II where all four short lags `1..4` exceed `1.06`, and `7796` OM-3 at `1.024780`), confirming that a universal lag-2 deficit does not hold across bodies.
   - Across `12/13` bodies, all six `W`/`2W` lag ratios remain tight around `1.0` (`0.973438..1.033074`). On calm 5240-wide E-M5 Mark III `3588` (`1` escape in `262,144` tokens), however, lag `2` drops to `0.782668` while `2W-2`, `2W`, and `2W+2` jump to `1.131676`, `0.842350`, and `1.120691` — mirroring the `2W-2 / 2W / 2W+2` `+ / - / +` `b2` donor comb observed on `3588` under `#30`.

This verifies the descriptive single-suffix match behavior across thirteen bodies without reproducing `#31`'s unspecified private shuffle figures or establishing or excluding dictionary coding, physical row alignment, or predictors.

## Original evidence

Lead `#31` (by `@radialmonster`, 2026-10-19) listed as an unverified negative: "Suffix-match dictionary (LZ-like) at lags 1-4, W-2, W, W+2, 2W-2, 2W, 2W+2: match rates 0.030-0.051 vs shuffled baseline 0.035-0.045; lag 2 below baseline. No repeat structure." Subsequent public work (`#89` by `@mtakemoto`, merged `tools/suffix_match_probe.py`, and unverified report `stats/lead31-suffix-matches-helper002-replication.md` / `.json` by `@radialmonster`) defined the exact conditional `W`-block permutation mean on three frozen public cohorts (`discovery`: `3800`, `1331`, `3210`; `validation`: `3573`, `3970`, `4126`; `replication`: `1803`, `241`, `1051`), finding lag 2 below the mean on `5/6` discovery/validation files and `1/3` replication files.

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `134756e`, `tools/suffix_match_probe.py` at `592878583132299dff95fafb216ecea4b3f282c5`). All 13 public CC0 files matched their `samples/manifest.csv` SHA-256 digests before running. `python -I -B tools/test_suffix_match_probe.py` passed (`rc = 0`).

Comparison against `stats/lead31-suffix-matches-helper002-replication.json`: all three sample reports (`1803`, `241`, `1051`) matched identically across every exact rational lag field (`30/30` rows exact).

### Complete thirteen-body table (ratios = observed / exact conditional block-permutation mean)

| Phase | Public ID and name | SHA-256 | W (blocks, ret, esc) | Lag 1 | Lag 2 | Lag 3 | Lag 4 | `W-2`, `W`, `W+2` | `2W-2`, `2W`, `2W+2` | Obs rate range |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| discovery | 3800, Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | 5240 (50, 262000, 2) | 1.106907 | 0.959974 | 1.007012 | 1.027735 | `0.989604, 1.005650, 0.975647` | `0.985155, 0.983426, 1.003780` | `0.03077..0.03548` |
| discovery | 1331, Olympus - E-M10 - 16bit (4:3).ORF | `d7f6ac99ee1f824e81ec0e71599f0f87f9b2e2675f7ddfdb21202281b8bdc5e0` | 4640 (56, 259840, 2) | 1.098394 | 0.901693 | 1.028476 | 1.021593 | `1.008769, 1.003655, 0.990319` | `1.021893, 0.993702, 0.981972` | `0.02973..0.03621` |
| discovery | 3210, Olympus - TG-6 - 16bit (4:3).ORF | `edd6f928bc790c79852a17fce56718d26563c7a593894d22970ef0fdb86ba45f` | 4040 (64, 258560, 66) | 1.029019 | 0.985238 | 1.013619 | 1.009465 | `1.001262, 1.005493, 1.002271` | `1.005131, 0.990749, 0.997825` | `0.03118..0.03256` |
| validation | 3573, Olympus - E-M5 Mark III - 16bit (4:3).ORF | `391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e` | 10400 (25, 260000, 5) | 1.118010 | 1.012985 | 1.031558 | 0.998523 | `0.989714, 1.007429, 1.015977` | `1.025063, 0.973438, 1.033074` | `0.03105..0.03566` |
| validation | 3970, Olympus - E-PL10 - 16bit (4:3).ORF | `6911f11810545cc2c55882ef6fa6aa2f25d34674865f8ade15e47990865e37ed` | 4640 (56, 259840, 2) | 1.001928 | 0.994487 | 0.984971 | 0.989124 | `1.006560, 1.002592, 0.982592` | `1.009126, 0.999517, 1.008889` | `0.03098..0.03183` |
| validation | 4126, Olympus - E-M10 Mark IV - 16bit (4:3).ORF | `ce03e936cb2e8131343e7045a3249f78477bd2ae944e121ace72058b89fef509` | 5200 (50, 260000, 1) | 1.086120 | 0.964618 | 1.026994 | 1.028558 | `1.006232, 0.988979, 1.010532` | `1.012364, 1.019995, 1.000885` | `0.03093..0.03483` |
| replication | 1803, Olympus - E-3 - 16bit (4:3).ORF | `ba4605bbd9fe9b77971da444bcdb1698904c0ad4ebdf9dd42dd45ab255f3f6d4` | 3720 (70, 260400, 1) | 1.085478 | 0.956282 | 1.019817 | 1.014111 | `0.985928, 1.009674, 1.009559` | `1.025052, 0.998963, 0.996645` | `0.03087..0.03504` |
| replication | 241, Olympus - E-P3 - 16bit (4:3).ORF | `540edabdd9d4e6ef8602f56443730cc3133d714dc4d3d2c607e2f0aa6be5cbcd` | 4080 (64, 261120, 3) | 1.090907 | 1.000670 | 1.028081 | 1.038618 | `1.017474, 0.987439, 1.005691` | `0.998609, 0.992812, 1.008752` | `0.03158..0.03491` |
| replication | 1051, Olympus - E-M1 - 16bit (4:3).orf | `19ba17e778ae802d4039f0e88bb1cd68825780788b8058c479067e32b9a63eda` | 4640 (56, 259840, 3) | 1.077531 | 1.000833 | 1.005088 | 1.004607 | `1.003881, 0.992769, 0.998831` | `0.981189, 0.997553, 1.023855` | `0.03113..0.03417` |
| extension | 3588, OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | 5240 (50, 262000, 1) | 1.014331 | 0.782668 | 1.007187 | 1.007730 | `0.986981, 0.998994, 1.003429` | `1.131676, 0.842350, 1.120691` | `0.03340..0.04825` |
| extension | 7262, OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | 5220 (50, 261000, 1155) | 1.213326 | 1.074148 | 1.076052 | 1.060751 | `0.997754, 0.991582, 0.995316` | `1.012606, 1.023185, 1.012758` | `0.03474..0.04257` |
| extension | 7796, OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | 5220 (50, 261000, 554) | 1.060598 | 1.024780 | 0.976175 | 0.998985 | `1.004290, 0.996501, 0.983880` | `0.987237, 0.995348, 1.001677` | `0.03096..0.03364` |
| extension | 8549, OM System - OM-5 Mark II - 16bit (4:3).ORF | `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` | 5240 (50, 262000, 1) | 1.118344 | 0.933062 | 1.037915 | 1.018972 | `1.006037, 1.019830, 0.998209` | `1.011201, 1.019561, 1.007223` | `0.03064..0.03672` |

Limitations: single-symbol equality is not a dictionary-coder test; `W`-token blocks are nominal coordinates rather than established physical rows; post-escape framing with zero extra escape bits is tentative (especially on `7262` with `1,155` and `7796` with `554` retained escapes); all 13 inputs are previously studied public CC0 files; and ratios are descriptive without a calibrated significance model.

## Reproduce

At repo commit `134756e` (`tools/suffix_match_probe.py` at `592878583132299dff95fafb216ecea4b3f282c5`), run the unit tests and CLI for the three frozen cohorts, passing explicit local paths to the hash-verified public CC0 files:

```sh
python -I -B tools/test_suffix_match_probe.py
python -I -B tools/suffix_match_probe.py --cohort tools/cohorts/lead31-suffix-matches-v1-discovery.json --measured-by ruedbi --sample 3800 FILE3800 --sample 1331 FILE1331 --sample 3210 FILE3210
python -I -B tools/suffix_match_probe.py --cohort tools/cohorts/lead31-suffix-matches-v1-validation.json --measured-by ruedbi --sample 3573 FILE3573 --sample 3970 FILE3970 --sample 4126 FILE4126
python -I -B tools/suffix_match_probe.py --cohort tools/cohorts/lead31-suffix-matches-v1-helper002-replication.json --measured-by ruedbi --sample 1803 FILE1803 --sample 241 FILE241 --sample 1051 FILE1051
```

For the four extension files (`3588`, `7262`, `7796`, `8549`), call `suffix_match_probe.checked_parse(payload, W, 262144)` and `suffix_match_probe.analyze_tokens(qs, ss, W, 262144)` on each verified file's single variable-size strip.
