# Large-sensor bodies: k=5 parse near Bernoulli null (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #86
Variant: unassigned
Reproduces: 2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null
Builds on: #11, #37, 2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null

## Claim

Independent reproduction of `2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null` (lead #86) by a different contributor (`@ruedbi`) reproduces every reported tokens-per-pixel real and Bernoulli-null estimate, lag-1 and lag-2 `min(q,8)` correlation, and `q >= 17` escape count across all four lead CC0 files (7267, 7269, 7801, 7803 at `--max-tokens 1000000` and `1500000`) and all six wider OM-1 Mark II and OM-3 CC0 files from the original verification (7262, 7263, 7265, 7796, 7797, 7799 at `--max-tokens 1500000`). Extending the same measurement to three additional OM-1 CC0 files not used in lead #86 (5283, 5284, 5285 across `5220x3912`, `8180x6132`, and `10400x7792`) confirms the same bpp-dependent pattern: higher-bpp `5283` (`7.836` bpp) sits `+1.6%` above the Bernoulli null with small lag correlations (`+0.0481 / +0.0335`), while lower-bpp `5284` (`6.947` bpp) and `5285` (`6.283` bpp) sit `+6.9%` and `+10.4%` above null with lag correlations around `+0.13` to `+0.15`, and escapes (`0.0085%` to `0.1230%`) stay well above the Bernoulli null in every file.

## Original evidence

See `2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null` (lead #86, opened and self-verified by `@radialmonster` on 2026-10-20 using `tools/orf_tokens.py`). At `--max-tokens 1000000`, the four high-bpp files (7267, 7269, 7801, 7803) gave tokens per pixel real/null `1.2194/1.1939`, `1.2454/1.2345`, `1.1680/1.1626`, `1.1833/1.1870`, lag-1 `+0.0860`, `+0.0763`, `+0.0275`, `+0.0353`, and lag-2 `+0.1157`, `+0.1465`, `+0.0156`, `+0.0270`; at `--max-tokens 1500000`, escape counts (`q >= 17`) were `3701`, `6968`, `860`, `2832`, while lower-bpp OM-1 Mark II and OM-3 files sat up to `+11.8%` above null.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` using `python -I -B tools/orf_tokens.py` (`2744ab63601d66855452858eb64d642fdb5db66d`, repo `c5af28c`) under Python 3.8.10. All 13 local CC0 files were verified by SHA-256 against `samples/manifest.csv`:

- 7267 `OM System - OM-1 Mark II - 16bit (4:3).orf` `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` (`10386x7792`, `8.450` bpp)
- 7269 `OM System - OM-1 Mark II - 16bit (4:3).orf` `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec` (`8172x6132`, `8.794` bpp)
- 7801 `OM System - OM-3 - 16bit (4:3).ORF` `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` (`10386x7792`, `8.208` bpp)
- 7803 `OM System - OM-3 - 16bit (4:3).ORF` `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0` (`8172x6132`, `8.446` bpp)
- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` (`5220x3912`, `8.078` bpp)
- 7263 `OM System - OM-1 Mark II - 16bit (4:3).orf` `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba` (`8180x6132`, `7.191` bpp)
- 7265 `OM System - OM-1 Mark II - 16bit (4:3).orf` `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3` (`10400x7792`, `6.980` bpp)
- 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` (`5220x3912`, `7.764` bpp)
- 7797 `OM System - OM-3 - 16bit (4:3).ORF` `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f` (`8180x6132`, `6.993` bpp)
- 7799 `OM System - OM-3 - 16bit (4:3).ORF` `9da7407d27007320c5bcf4e4d0b8c5c7bb533669cf4fabdf4e6a4b567cf318cc` (`10400x7792`, `6.760` bpp)
- 5283 `OM System - OM-1 - 16bit (4:3).ORF` `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` (`5220x3912`, `7.836` bpp)
- 5284 `OM System - OM-1 - 16bit (4:3).ORF` `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf` (`8180x6132`, `6.947` bpp)
- 5285 `OM System - OM-1 - 16bit (4:3).ORF` `862dda54644400335633578ea3a37912fbe56429f755499fdbcab9e993543874` (`10400x7792`, `6.283` bpp)

### Exact reproduction of lead four files (`--max-tokens 1000000` and `1500000`)

| ID | Limit | Ones density | Real tok/px | Null tok/px | Delta vs null | Lag 1 | Lag 2 | Escapes (q>=17) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 7267 | 1,000,000 | 0.4814 | 1.2194 | 1.1939 | +2.1% | +0.0860 | +0.1157 | 2480 (0.24800%) |
| 7269 | 1,000,000 | 0.4710 | 1.2454 | 1.2345 | +0.9% | +0.0763 | +0.1465 | 4679 (0.46790%) |
| 7801 | 1,000,000 | 0.4855 | 1.1680 | 1.1626 | +0.5% | +0.0275 | +0.0156 | 548 (0.05480%) |
| 7803 | 1,000,000 | 0.4727 | 1.1833 | 1.1870 | -0.3% | +0.0353 | +0.0270 | 1792 (0.17920%) |
| 7267 | 1,500,000 | 0.4820 | 1.2213 | 1.1944 | +2.3% | +0.0874 | +0.1188 | 3701 (0.24673%) |
| 7269 | 1,500,000 | 0.4713 | 1.2472 | 1.2347 | +1.0% | +0.0787 | +0.1499 | 6968 (0.46453%) |
| 7801 | 1,500,000 | 0.4857 | 1.1682 | 1.1627 | +0.5% | +0.0275 | +0.0159 | 860 (0.05733%) |
| 7803 | 1,500,000 | 0.4718 | 1.1824 | 1.1863 | -0.3% | +0.0346 | +0.0284 | 2832 (0.18880%) |

All 1,000,000-token rates and lag correlations and all 1,500,000-token escape counts match `2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null` identically.

### Exact reproduction of original wider six files + extension to three OM-1 files (`--max-tokens 1500000`)

| ID | Model / geometry | bpp | Real tok/px | Null tok/px | Delta vs null | Lag 1 | Lag 2 | Escapes (q>=17) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 7262 | OM-1MarkII 5220x3912 | 8.078 | 1.1987 | 1.1317 | +5.9% | +0.1883 | +0.1894 | 5694 (0.37960%) |
| 7263 | OM-1MarkII 8180x6132 | 7.191 | 1.1214 | 1.0051 | +11.6% | +0.2576 | +0.2182 | 610 (0.04067%) |
| 7265 | OM-1MarkII 10400x7792 | 6.980 | 1.0939 | 0.9785 | +11.8% | +0.2518 | +0.2197 | 235 (0.01567%) |
| 7796 | OM-3 5220x3912 | 7.764 | 1.1014 | 1.0961 | +0.5% | +0.0374 | +0.0067 | 3150 (0.21000%) |
| 7797 | OM-3 8180x6132 | 6.993 | 1.0361 | 0.9947 | +4.2% | +0.0879 | +0.0687 | 269 (0.01793%) |
| 7799 | OM-3 10400x7792 | 6.760 | 1.0161 | 0.9661 | +5.2% | +0.0641 | +0.0600 | 89 (0.00593%) |
| 5283 | OM-1 5220x3912 | 7.836 | 1.1261 | 1.1084 | +1.6% | +0.0481 | +0.0335 | 1845 (0.12300%) |
| 5284 | OM-1 8180x6132 | 6.947 | 1.0537 | 0.9856 | +6.9% | +0.1524 | +0.1295 | 535 (0.03567%) |
| 5285 | OM-1 10400x7792 | 6.283 | 0.9845 | 0.8918 | +10.4% | +0.1506 | +0.1543 | 127 (0.00847%) |

All six original wider files (7262, 7263, 7265, 7796, 7797, 7799) match `2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null` identically, and the three new OM-1 files (5283, 5284, 5285) extend the same bpp-dependent contrast to a third OM System body.

Limits: as in the original finding, these are prefix-based candidate `k=5` parses and do not establish a codec or explain the cause of the lag-2 correlation peak.

## Reproduce

At `c5af28c` (`tools/orf_tokens.py` at `2744ab63601d66855452858eb64d642fdb5db66d`), run on each verified CC0 file (matched by SHA-256 above):

    python -I -B tools/orf_tokens.py "<FILE>" --max-tokens 1000000
    python -I -B tools/orf_tokens.py "<FILE>" --max-tokens 1500000

Use `--max-tokens 1000000` and `1500000` on 7267, 7269, 7801, 7803, and `--max-tokens 1500000` on 7262, 7263, 7265, 7796, 7797, 7799, 5283, 5284, 5285.
