# Complete b2 zero-run geometric-TV distributions across fifteen public CC0 files (thirty windows)

Author: @radialmonster
Verified by: @ruedbi
Lead: #30
Variant: unassigned
Partial: complete positive b2 zero-run distributions and exact rational total variation against mean-fitted positive geometric laws across fifteen public CC0 files at token starts 0 and 1,048,576 (262,144 tokens per window, zero extra escape bits, split at q at least 17); not #30's private 1.99/4.2/5.9 estimator, run-copy semantics or other #30 negatives
Builds on: #11, #170, #175, #184

## Claim

Using unchanged `tools/token_zero_runs_probe.py` (windows of `262,144` complete candidate tokens at absolute starts `0` and `1,048,576`, zero extra escape bits, split at and omitting `q >= 17`, comparing maximal interior positive-length `b2` zero runs against a mean-fitted positive geometric distribution by exact rational total variation `TV <= 1/20`):

1. All twelve windows of `stats/lead30-zero-runs-public-cohort.json` (`241`, `1079`, `1051`, `4126`, `4132`, `6946`) reproduce identically across every run histogram, escape omission count, and integer moment (`9/12` meet `TV <= 1/20`; `4126` start `0` exceeds at `0.053195660`, and `4132` exceeds in both windows at `0.054914891` and `0.140152761`, with `4132` start `1,048,576` showing max run `1,875` and variance ratio `199.4756`).
2. All ten windows of `stats/lead30-zero-runs-om1-cohort.json` (`5283`, `5284`, `5285`, `5286`, `5287`) reproduce identically across every run histogram, escape count, and moment (`7/10` meet `TV <= 1/20`: `6/6` normal 5220x3912 windows vs `1/4` High Res windows, with `5285` exceeding in both at `0.104837249` and `0.115003924`).
3. Extending the identical two-window protocol to four additional public CC0 bodies (`3588` E-M5 Mark III, `3800` E-M1 Mark III, `7262` OM-1 Mark II, `7796` OM-3; eight windows) gives `5/8` meeting `TV <= 1/20` (`21/30` combined):
   - Calm E-M5 Mark III `3588` shows the largest geometric-TV departure in the entire 15-file cohort (`0.207345353` at start `0` and `0.200984046` at start `1,048,576`, over 4x the `0.05` tolerance), driven by strong under-dispersion (variance ratio `0.5567` and `0.5678`, means `3.0630` and `2.9503`, max run `22`) rather than long-tail outliers like `4132`.
   - `3800` exceeds at start `0` (`0.055375485`) and meets at start `1,048,576` (`0.048842002`); busier 5220-wide `7262` (`0.009495773` / `0.014783496`) and `7796` (`0.002808985` / `0.003081163`) meet the tolerance in both windows with variance ratios near `1.0`.

This verifies that empirical `b2` zero-run PMFs span both strongly under-dispersed (`3588`, variance ratio `0.56`, `TV > 0.20`) and heavily over-dispersed (`4132`, variance ratio `199.5`, `TV = 0.14`) departures from a geometric distribution alongside near-geometric busy streams (`6946`, `5283/5286/5287`, `7262`, `7796`). No run-copy semantics, goodness-of-fit law, physical row framing, or decoding rule follows.

## Original evidence

Lead `#30` (by `@radialmonster`, 2026-10-19) noted that `b2` zero-run lengths were close to geometric (mean `1.99`, variance `4.2` vs `5.9`) on its private tests. Subsequent unverified public reports under `#30` ran `tools/token_zero_runs_probe.py` at starts `0` and `1,048,576` on six multi-body files (`stats/lead30-zero-runs-public-cohort.md` / `.json`, `9/12` within `TV <= 1/20`) and five OM-1 files (`stats/lead30-zero-runs-om1-cohort.md` / `.json`, `7/10` within `TV <= 1/20`).

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `44003aa`, `tools/token_zero_runs_probe.py` at `a35dd44759f30a4db5457ae1114fd75be401b85b`). All fifteen public CC0 files matched their `samples/manifest.csv` SHA-256 digests before running. `python -I -B tools/test_token_zero_runs_probe.py` passed (`rc = 0`). All 30 windows returned `262,144` complete tokens with `0` start/token shortfall and `0` failures.

Exact comparison against `stats/lead30-zero-runs-public-cohort.json` and `stats/lead30-zero-runs-om1-cohort.json`: `22/22` windows matched identically in complete run histogram, omitted escape count, complete run count, sum of run lengths, and sum of squared run lengths, and all exact rational `TV` values and `TV <= 1/20` decisions matched.

### Complete fifteen-file, thirty-window summary (`start 0` | `start 1,048,576`)

| Public ID and name | SHA-256 | Start `0`: TV (`<=1/20`), esc, mean, var ratio, max | Start `1,048,576`: TV (`<=1/20`), esc, mean, var ratio, max |
| --- | --- | --- | --- |
| 241, Olympus - E-P3 - 16bit (4:3).ORF | `540edabdd9d4e6ef8602f56443730cc3133d714dc4d3d2c607e2f0aa6be5cbcd` | `0.045680143` (ok), 3, 2.1743, 0.8764, 18 | `0.036051953` (ok), 0, 2.1323, 0.9022, 17 |
| 1079, Olympus - E-PM1 - 16bit (4:3).ORF | `db8a564def35efaadf72cf74de92fa3959b2ab44bee4e0ec7876305830c59765` | `0.020383151` (ok), 55, 2.2118, 0.9720, 19 | `0.036038986` (ok), 46, 2.3067, 0.9248, 20 |
| 1051, Olympus - E-M1 - 16bit (4:3).orf | `19ba17e778ae802d4039f0e88bb1cd68825780788b8058c479067e32b9a63eda` | `0.017452139` (ok), 3, 2.0406, 0.9544, 15 | `0.019335327` (ok), 0, 2.0833, 0.9365, 15 |
| 4126, Olympus - E-M10 Mark IV - 16bit (4:3).ORF | `ce03e936cb2e8131343e7045a3249f78477bd2ae944e121ace72058b89fef509` | `0.053195660` (EX), 1, 2.2147, 0.8529, 18 | `0.034289947` (ok), 0, 2.1411, 0.9029, 17 |
| 4132, Olympus - E-M10 Mark IV - 16bit (4:3).ORF | `77b67d898f85d3d738cb16daf9740c0fcf078ce9662c381994604ac540ce36b4` | `0.054914891` (EX), 3, 2.3010, 0.8447, 16 | `0.140152761` (EX), 0, 3.1628, 199.4756, 1875 |
| 6946, OM System - TG-7 - 16bit (4:3).ORF | `4f7344c67bfcfcfec45f754195ba612fc2ad6312f5fab87812bf04b9e9e7d46a` | `0.008537936` (ok), 2235, 2.1171, 1.0813, 45 | `0.002121231` (ok), 1195, 2.0826, 1.0127, 24 |
| 5283, OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | `0.006827083` (ok), 313, 2.2129, 1.0330, 25 | `0.005499544` (ok), 318, 2.2122, 1.0159, 17 |
| 5284, OM System - OM-1 - 16bit (4:3).ORF | `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf` | `0.051544960` (EX), 83, 2.7968, 1.5231, 50 | `0.045225466` (ok), 94, 2.7503, 1.3902, 42 |
| 5285, OM System - OM-1 - 16bit (4:3).ORF | `862dda54644400335633578ea3a37912fbe56429f755499fdbcab9e993543874` | `0.104837249` (EX), 24, 3.2091, 2.3546, 102 | `0.115003924` (EX), 21, 3.3437, 2.4826, 119 |
| 5286, OM System - OM-1 - 16bit (4:3).ORI | `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1` | `0.005831285` (ok), 312, 2.2082, 1.0052, 24 | `0.004397771` (ok), 292, 2.2166, 1.0273, 26 |
| 5287, OM System - OM-1 - 16bit (4:3).ORI | `dcbc06ba28c641197b65d931c203c5dd697fd34ae79b649a9a6d9cfc84e4bca2` | `0.006412236` (ok), 293, 2.2341, 0.9949, 20 | `0.005997866` (ok), 263, 2.2376, 1.0016, 22 |
| 3588, OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | `0.207345353` (EX), 1, 3.0630, 0.5567, 22 | `0.200984046` (EX), 0, 2.9503, 0.5678, 22 |
| 3800, Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | `0.055375485` (EX), 2, 2.2215, 0.8527, 19 | `0.048842002` (ok), 0, 2.2008, 0.8627, 17 |
| 7262, OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | `0.009495773` (ok), 1156, 2.7946, 1.0376, 29 | `0.014783496` (ok), 873, 3.0104, 0.9939, 28 |
| 7796, OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | `0.002808985` (ok), 557, 2.1517, 1.0031, 19 | `0.003081163` (ok), 538, 2.1337, 1.0193, 21 |

Limitations: `TV <= 1/20` is an arbitrary predeclared descriptive tolerance rather than a statistical goodness-of-fit test; boundary censoring and escape-splitting affect run counts on high-escape payloads (`6946`, `7262`, `7796`) without repairing post-escape framing; all fifteen inputs are previously studied public CC0 files; and neither meeting nor exceeding `1/20` settles run-copy semantics, physical rows, or decoding.

## Reproduce

At repo commit `44003aa` (`tools/token_zero_runs_probe.py` at `a35dd44759f30a4db5457ae1114fd75be401b85b`), run the unit tests and invoke the tool twice (`--start-token 0` and `--start-token 1048576`, `--tokens 262144`) on the fifteen hash-verified public CC0 files above, then compute exact rational `TV` from each sample's `statistics.histogram` using `fractions.Fraction`:

```sh
python -I -B tools/test_token_zero_runs_probe.py
python -I -B tools/token_zero_runs_probe.py --start-token 0 --tokens 262144 --sample ID PUBLIC_NAME FILE [...]
python -I -B tools/token_zero_runs_probe.py --start-token 1048576 --tokens 262144 --sample ID PUBLIC_NAME FILE [...]
```
