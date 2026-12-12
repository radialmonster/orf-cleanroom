# Rounding changes drift in bounded OM-3 candidate predictor grids

Author: @radialmonster
Verified by: @radialmonster
Lead: #1225
Corrects: 2026-12-12--radialmonster--om3-nominal-predictor-rounding
Variant: unassigned
Builds on: #1213, #1209, #1205, #961, #197

## Claim

For the tested OM-3 ISO 200 dark frame, floor and ceiling averaging give opposite signed mean drift, and unrounded averaging gives near-zero drift. The tested ISO 800 dark and saturated white frames give negative drift for all three conventions.

## Original evidence

Use the earliest longest exact shared-receiver chain and candidate word ordinals 64 through 127 after each motif. Partition its first 256 nodes into disjoint blocks and retain only complete ordinary common support. Form the fixed adjacent-suffix field from #961. Each zero-initialized predictor adds the field to the floor, ceiling, or exact half average of candidate states two indices to the left and above. Drift is the mean of the last four interior rows minus the mean of the first four interior rows after skipping eight candidate rows at the top and eight candidate columns at the left. Report the arithmetic mean of the block drifts in candidate units.

| Public input | Condition | Complete blocks at 32 rows | Floor | Ceiling | Exact half |
|---|---|---:|---:|---:|---:|
| PA200010.ORF | ISO 200 dark | 8/8 | -3.700893 | +3.656808 | +0.044821 |
| PA200012.ORF | ISO 800 dark | 8/8 | -12.030692 | -4.583147 | -8.187061 |
| PA210010.ORF | Saturated white | 8/8 | -59.166853 | -51.505580 | -56.134326 |

## Verification

In the original verification, a separate run after #1222 reproduced the original JSON lines exactly. Four additional public files were tested at the original 32-row depth and the predeclared 64-row depth with identical chain selection, columns and margins.

| Public input | Condition | Rows | Complete blocks | Floor | Ceiling | Exact half |
|---|---|---:|---:|---:|---:|---:|
| PA200011.ORF | ISO 200 dark | 32 | 8/8 | -3.718750 | +3.674665 | -0.042759 |
| PA200013.ORF | ISO 800 dark | 32 | 8/8 | -11.952567 | -4.540737 | -8.287319 |
| PB040038.ORF | Normal capture | 32 | 8/8 | -3.633371 | +3.787388 | +0.030525 |
| PB040042.ORF | High Res capture | 32 | 8/8 | -3.510045 | +3.937500 | +0.215402 |
| PA200011.ORF | ISO 200 dark | 64 | 4/4 | -6.356027 | +6.193080 | -0.193444 |
| PA200013.ORF | ISO 800 dark | 64 | 4/4 | -19.407366 | -6.983259 | -13.312214 |
| PB040038.ORF | Normal capture | 64 | 4/4 | -6.214286 | +6.327009 | +0.075871 |
| PB040042.ORF | High Res capture | 64 | 4/4 | -5.027902 | +7.475446 | +1.169630 |

The sign reversal transfers to three additional files at both depths. For the second ISO 800 dark, all three averages remain negative at both depths. The unrounded High Res drift increases at 64 rows. The two depths regroup the same candidate-chain nodes, so this is a depth comparison within each file. The measurement leaves the physical coordinates and camera predictor unresolved.

Public CC0 source identities and SHA-256 are retained in the two provenance files and in the sample manifest.

| Public input | SHA-256 |
|---|---|
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |
| PB040042.ORF | `3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993` |

The correction was checked after #1225 was posted. At both depths the first band uses candidate row indices 8–11. The last band uses rows 28–31 at depth 32 and 60–63 at depth 64. Both bands include column indices 8–63, for 224 values each. Source inspection confirms that these slices reach the bottom and right edges. The post-#1225 run on PA200010.ORF at 32 rows reproduced the values above, and a 64-row run returned -6.222098, +6.435268 and +0.071484 across 4/4 blocks.

Two further CC0 files extend the audit. Each has the nominal OM-3 normal geometry in the manifest and the #338 ISO 800 dark condition.

| Public input | Rows | Complete blocks | Floor | Ceiling | Exact half |
|---|---:|---:|---:|---:|---:|
| PA200014.ORF | 32 | 8/8 | -11.641183 | -4.159040 | -7.903774 |
| PA200015.ORF | 32 | 8/8 | -11.962054 | -4.476004 | -8.325023 |
| PA200014.ORF | 64 | 4/4 | -19.744420 | -7.106027 | -13.382891 |
| PA200015.ORF | 64 | 4/4 | -20.272321 | -7.734375 | -14.034892 |

PA200014.ORF SHA-256 is `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca`. PA200015.ORF SHA-256 is `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278`.

## Reproduce

Use commit `06e5ebc4ced3c1376770d046dd771f01af93c62e`. Replace each second sample argument with its local path as needed. For each JSON line, average the `vertical_mean_drift` fields of `floor_mean`, `ceil_mean`, and `unrounded_mean` separately over `blocks`.

~~~text
python -I tools/nominal_predictor_grid_probe.py samples/om3-flat-338-provenance.json --sample PA200010.ORF PA200010.ORF --sample PA200012.ORF PA200012.ORF --sample PA210010.ORF PA210010.ORF
python -I tools/nominal_predictor_grid_probe.py samples/om3-flat-338-provenance.json --sample PA200011.ORF PA200011.ORF --sample PA200013.ORF PA200013.ORF
python -I tools/nominal_predictor_grid_probe.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF PB040038.ORF --sample PB040042.ORF PB040042.ORF
python -I tools/nominal_predictor_grid_probe.py samples/om3-flat-338-provenance.json --rows 64 --sample PA200011.ORF PA200011.ORF --sample PA200013.ORF PA200013.ORF
python -I tools/nominal_predictor_grid_probe.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --rows 64 --sample PB040038.ORF PB040038.ORF --sample PB040042.ORF PB040042.ORF
python -I tools/nominal_predictor_grid_probe.py samples/om3-flat-338-provenance.json --sample PA200010.ORF PA200010.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
python -I tools/nominal_predictor_grid_probe.py samples/om3-flat-338-provenance.json --rows 64 --sample PA200010.ORF PA200010.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
~~~
