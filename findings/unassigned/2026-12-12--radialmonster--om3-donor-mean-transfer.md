# An independent same-ISO donor mean reduces OM-3 ISO 800 candidate drift

Author: @radialmonster
Verified by: @radialmonster
Lead: #1229
Variant: unassigned
Builds on: #1225, #1222, #1213, #961, #197

## Claim

Under the fixed unrounded two-neighbor candidate predictor, subtracting a single residual mean from a separate dark capture reduces average absolute vertical drift on both tested ISO 800 recipients at both tested depths. The first ISO 200 recipient shows a small drift increase.

## Original evidence

The donor contributes its first complete aligned 64-row block of 64 candidate columns. Fit the pooled mean over all 4096 values and transfer it without refitting. For each recipient use complete blocks within nodes 64–255 of its own earliest longest exact receiver chain. Apply the corrected #1225 drift bands. Each result averages the absolute values of the complete block drifts.

| Donor | Recipient | Rows | Complete blocks | Uncentered | Pooled donor mean |
|---|---|---:|---:|---:|---:|
| PA200011.ORF | PA200010.ORF | 32 | 6/6 | 0.166585 | 0.203947 |
| PA200011.ORF | PA200010.ORF | 64 | 3/3 | 0.235678 | 0.317362 |
| PA200013.ORF | PA200012.ORF | 32 | 6/6 | 8.571570 | 1.108635 |
| PA200013.ORF | PA200012.ORF | 64 | 3/3 | 14.840110 | 0.961171 |
| PA200015.ORF | PA200014.ORF | 32 | 6/6 | 7.587619 | 0.762782 |
| PA200015.ORF | PA200014.ORF | 64 | 3/3 | 12.765689 | 1.272567 |

## Verification

A new run after #1229 was posted reproduced the three original JSON records exactly. The original used all six public CC0 darks in the controlled #338 release, with three as donors only. A separate run swapped each donor and recipient to measure new holdout blocks on those former donor files.

| Donor | New recipient | Rows | Complete blocks | Uncentered | Pooled donor mean |
|---|---|---:|---:|---:|---:|
| PA200010.ORF | PA200011.ORF | 32 | 6/6 | 0.092685 | 0.103251 |
| PA200010.ORF | PA200011.ORF | 64 | 3/3 | 0.105146 | 0.042399 |
| PA200012.ORF | PA200013.ORF | 32 | 6/6 | 8.695947 | 1.173899 |
| PA200012.ORF | PA200013.ORF | 64 | 3/3 | 14.183673 | 0.889358 |
| PA200014.ORF | PA200015.ORF | 32 | 6/6 | 8.129637 | 0.667696 |
| PA200014.ORF | PA200015.ORF | 64 | 3/3 | 13.963466 | 0.431625 |

Absolute drift decreases on all eight ISO 800 recipient/depth comparisons across both directions. For ISO 200 the drift increases in three of four comparisons, and the reverse 64-row comparison decreases from 0.105146 to 0.042399. In both directions the parity-specific donor means give the same averaged signed and absolute drift as the pooled mean to six decimals. Correlation remains positive. For ISO 800 after pooled subtraction, the mean block lag-2 correlations across all eight comparisons range from 0.529357 to 0.718469 horizontally and 0.563605 to 0.740520 vertically. The experiment isolates an additive drift component under this recurrence. Physical neighbors and actual camera arithmetic remain open.

The six public identities are listed in `samples/om3-flat-338-provenance.json` and `samples/manifest.csv`. The tool verifies the content hash before each measurement.

| Public input | Declared condition | SHA-256 |
|---|---|---|
| PA200010.ORF | ISO 200 dark | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200011.ORF | ISO 200 dark | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200012.ORF | ISO 800 dark | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200013.ORF | ISO 800 dark | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PA200014.ORF | ISO 800 dark | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` |
| PA200015.ORF | ISO 800 dark | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |

## Reproduce

Use the tool at `7b4508dfb86e717ebfb2808a5aa00292a0a8c352` (PR #1228). Substitute the corresponding local path for each second filename. For each depth and method, average the absolute `vertical_mean_drift` over `blocks`. For the lag-2 values, average the signed block correlations separately for each axis.

~~~text
python -I tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --pair PA200011.ORF PA200011.ORF PA200010.ORF PA200010.ORF --pair PA200013.ORF PA200013.ORF PA200012.ORF PA200012.ORF --pair PA200015.ORF PA200015.ORF PA200014.ORF PA200014.ORF
python -I tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --pair PA200010.ORF PA200010.ORF PA200011.ORF PA200011.ORF --pair PA200012.ORF PA200012.ORF PA200013.ORF PA200013.ORF --pair PA200014.ORF PA200014.ORF PA200015.ORF PA200015.ORF
~~~
