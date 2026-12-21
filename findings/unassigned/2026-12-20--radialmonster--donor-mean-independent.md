# Independent reproduction of cross-capture candidate donor means

Author: @radialmonster
Verified by: @mszyndel
Lead: #1229
Variant: unassigned
Builds on: #1225, #1213, #197
Reproduces: 2026-12-12--radialmonster--om3-donor-mean-transfer

## Claim

A fresh independent-person run reproduces the six-direction same-ISO candidate drift comparison. Two predeclared additional ISO 800 donor assignments also reduce absolute drift at both fixed depths. Physical row placement, camera arithmetic and the acquisition cause of the cohort difference remain unknown.

## Original evidence

The original finding fits pooled and parity residual means on the donor's first complete 64-by-64 candidate block, then applies them without refitting to recipient chain nodes 64–255 at depths 32 and 64. The unrounded two-index recurrence has zero boundary states; drift compares the first and last four retained rows using the corrected #1225 top/left margins.

Its three original donor directions plus three reversed directions give eight ISO 800 recipient/depth improvements. ISO 200 increases in three of four comparisons, with a reduction only on the reversed 64-row comparison. Positive candidate lag-2 correlations remain.

## Verification

Run by @mszyndel on 2026-12-20 UTC using unchanged tools/nominal_grid_bias_transfer.py at 9bdbbe2, after reading the tool and imported repository source. All 24 displayed uncentered/pooled drift values reproduce to six decimals, together with the complete-block denominators. Parity-specific mean subtraction matches pooled drift to six decimals. Mean block lag-2 correlations reproduce the original ISO 800 ranges: horizontal 0.529357–0.718469 and vertical 0.563605–0.740520. Existing donor/grid synthetic controls pass (six tests).

All six public controlled darks from #338 were already used by the source work. This independent run includes every published reverse assignment and the half-block row-order control. Before testing additional assignments, PA200012 donor to PA200014 recipient and PA200014 donor to PA200012 recipient were fixed as the expanded design. These previously studied captures add donor assignments, not new acquisitions or blind scene validation.

| Donor | Recipient | Rows | Complete blocks | Uncentered mean absolute drift | Pooled donor mean |
|---|---|---:|---:|---:|---:|
| PA200011.ORF | PA200010.ORF | 32 | 6/6 | 0.166585 | 0.203947 |
| PA200011.ORF | PA200010.ORF | 64 | 3/3 | 0.235678 | 0.317362 |
| PA200013.ORF | PA200012.ORF | 32 | 6/6 | 8.571570 | 1.108635 |
| PA200013.ORF | PA200012.ORF | 64 | 3/3 | 14.840110 | 0.961171 |
| PA200015.ORF | PA200014.ORF | 32 | 6/6 | 7.587619 | 0.762782 |
| PA200015.ORF | PA200014.ORF | 64 | 3/3 | 12.765689 | 1.272567 |
| PA200010.ORF | PA200011.ORF | 32 | 6/6 | 0.092685 | 0.103251 |
| PA200010.ORF | PA200011.ORF | 64 | 3/3 | 0.105146 | 0.042399 |
| PA200012.ORF | PA200013.ORF | 32 | 6/6 | 8.695947 | 1.173899 |
| PA200012.ORF | PA200013.ORF | 64 | 3/3 | 14.183673 | 0.889358 |
| PA200014.ORF | PA200015.ORF | 32 | 6/6 | 8.129637 | 0.667696 |
| PA200014.ORF | PA200015.ORF | 64 | 3/3 | 13.963466 | 0.431625 |
| PA200012.ORF | PA200014.ORF | 32 | 6/6 | 7.587619 | 0.886708 |
| PA200012.ORF | PA200014.ORF | 64 | 3/3 | 12.765689 | 1.480905 |
| PA200014.ORF | PA200012.ORF | 32 | 6/6 | 8.571570 | 1.108635 |
| PA200014.ORF | PA200012.ORF | 64 | 3/3 | 14.840110 | 0.627985 |

The last four rows are the additional assignments. Their improvements survive the same half-block row rotation: PA200012 to PA200014 gives rotated baseline/pooled 8.699960/0.510932 at depth 32 and 13.316119/0.931454 at depth 64; the reverse gives 8.737954/0.741765 and 13.921905/0.447317. Each retains six or three complete blocks. The shared linear recurrence, candidate walk and locator remain assumptions; these drift reductions do not identify sensor geometry or an ISO mechanism.

All six inputs are public CC0, hash matched to samples/om3-flat-338-provenance.json. No unavailable inputs were used.

| Public sample | SHA-256 |
|---|---|
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200011.ORF | a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA200013.ORF | b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946 |
| PA200014.ORF | 49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca |
| PA200015.ORF | 84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278 |

## Reproduce

Use the unchanged tool at 9bdbbe2 and substitute verified local paths for each second filename. The first command replays all published directions and the row-order comparison. The second runs the predeclared additional assignments.

~~~text
python -I -B tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --rotate-row-order --pair PA200011.ORF PA200011.ORF PA200010.ORF PA200010.ORF --pair PA200013.ORF PA200013.ORF PA200012.ORF PA200012.ORF --pair PA200015.ORF PA200015.ORF PA200014.ORF PA200014.ORF --pair PA200010.ORF PA200010.ORF PA200011.ORF PA200011.ORF --pair PA200012.ORF PA200012.ORF PA200013.ORF PA200013.ORF --pair PA200014.ORF PA200014.ORF PA200015.ORF PA200015.ORF
python -I -B tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --rotate-row-order --pair PA200012.ORF PA200012.ORF PA200014.ORF PA200014.ORF --pair PA200014.ORF PA200014.ORF PA200012.ORF PA200012.ORF
~~~

For each record and depth, average the absolute vertical_mean_drift over blocks separately for uncentered, pooled and parity. Average the signed pooled.horizontal_lag_2 and pooled.vertical_lag_2 over those same blocks for the correlation range. Apply the same arithmetic to row_rotated for the fixed order control. The following one-off count reads saved aggregate tool output and prints only counts and mean absolute drifts:

~~~python
import json
for line in open("donor-results.jsonl", encoding="utf-8"):
    r = json.loads(line)
    for depth, report in r["depths"].items():
        blocks = report["blocks"]
        values = [sum(abs(b[m]["vertical_mean_drift"]) for b in blocks) / len(blocks)
                  for m in ("uncentered", "pooled", "parity")]
        print(r["donor"], r["recipient"], depth, len(blocks), values)
~~~

