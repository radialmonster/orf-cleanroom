# Same-ISO donor means outperform mismatched donors on bounded OM-3 dark grids

Author: @radialmonster
Verified by: @radialmonster
Lead: #1232
Variant: unassigned
Builds on: #1229, #1225, #197

## Claim

A same-ISO pooled residual mean gives lower absolute vertical drift than either tested mismatched-ISO mean in every bounded OM-3 dark recipient/depth comparison. The improvement on ISO 800 recipients survives a fixed rotation of the candidate row order. This comparison does not identify physical sensor order or establish ISO as the cause of the measured cohort difference.

## Original evidence

Fit a pooled mean to the donor's first complete aligned 64-by-64 candidate block. Use the unrounded left-and-upper-neighbor recurrence at both depths on identical complete recipient support from chain nodes 64–255. The physical coordinates are unassigned. Average the absolute value of the signed vertical drift in the #1225 bands separately for each depth. The six input identities and hashes are in the #1229 finding and in `samples/om3-flat-338-provenance.json`. All bytes were hash-verified for each run.

The original mismatch used PA200011 as donor for PA200012 and PA200014, PA200010 for PA200013 and PA200015, PA200013 for PA200010, and PA200012 for PA200011. The original drift figures appear in the original wrong-ISO column below.

## Verification

After #1232 was posted, a fresh run reproduced all six original mismatched JSON records byte for byte. The cohort already contains all six public controlled darks from #338. An expanded run moved each recipient to a different mismatched donor, retaining all 6 complete blocks at 32 rows and all 3 at 64 rows for every comparison.

| Recipient | Alternate wrong-ISO donor | Rows | Same-ISO donor | Original wrong-ISO donor | Alternate wrong-ISO donor mean |
|---|---|---:|---:|---:|---:|
| PA200012.ORF | PA200010.ORF | 32 | 1.108635 | 8.495028 | 8.524187 |
| PA200012.ORF | PA200010.ORF | 64 | 0.961171 | 14.711431 | 14.760452 |
| PA200013.ORF | PA200011.ORF | 32 | 1.173899 | 8.648563 | 8.619404 |
| PA200013.ORF | PA200011.ORF | 64 | 0.889358 | 14.104014 | 14.054994 |
| PA200014.ORF | PA200010.ORF | 32 | 0.762782 | 7.511077 | 7.540236 |
| PA200014.ORF | PA200010.ORF | 64 | 1.272567 | 12.637010 | 12.686030 |
| PA200015.ORF | PA200011.ORF | 32 | 0.667696 | 8.082254 | 8.053095 |
| PA200015.ORF | PA200011.ORF | 64 | 0.431625 | 13.883808 | 13.834787 |
| PA200010.ORF | PA200014.ORF | 32 | 0.203947 | 8.369371 | 8.606288 |
| PA200010.ORF | PA200014.ORF | 64 | 0.317362 | 14.067622 | 14.465914 |
| PA200011.ORF | PA200015.ORF | 32 | 0.103251 | 8.460387 | 8.336461 |
| PA200011.ORF | PA200015.ORF | 64 | 0.042399 | 14.141447 | 13.933110 |

The three drift columns are mean absolute drift in candidate units. On the ISO 200 recipients, the zero-subtraction baseline ranges from 0.092685 to 0.235678.

The row-order control rotates each recipient block by 16 rows at depth 32 and by 32 rows at depth 64. This keeps the complete matched support, row parity, each row's residual values and the donor fit. All eight ISO 800 recipient/depth comparisons still improve. Across those eight rotated comparisons, the uncentered mean absolute drifts span 8.569594–15.848705, and the pooled-subtracted values span 0.516630–1.602112. The change in signed drift from pooled subtraction agrees between the native and rotated blocks to within 5.4 × 10⁻¹⁵ candidate units.

The unrounded zero-boundary recurrence is linear. Subtracting a constant mean changes each reconstruction by the response of the recurrence to that constant field, regardless of the order of the original residuals. The signed drift difference is therefore the same under rotation, even when mean absolute drift changes. This reduction alone supplies no discrimination between those two row orders.

## Reproduce

Use `tools/nominal_grid_bias_transfer.py` at `96358b387fdd1525cee500287c063899a106eacd` for the lead replay and alternate-mismatch run. Use commit `28327ff1f7523e4a4e88869991f77b398fc298be` for the order control. Run the two commands in the #1229 finding for the same-ISO assignments. Repeat both with `--rotate-row-order` at the latter commit. In the JSON, match `recipient`, depth and `chain_node`. Average the absolute `pooled.vertical_mean_drift` for each candidate order, reading `row_rotated` for the rotation. To check the signed shift, compare pooled minus uncentered drift on each order separately.

The original and alternate mismatches can be run with the two commands below. Substitute local paths for each second filename.

~~~text
python -I tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --pair PA200011.ORF PA200011.ORF PA200012.ORF PA200012.ORF --pair PA200010.ORF PA200010.ORF PA200013.ORF PA200013.ORF --pair PA200011.ORF PA200011.ORF PA200014.ORF PA200014.ORF --pair PA200010.ORF PA200010.ORF PA200015.ORF PA200015.ORF --pair PA200013.ORF PA200013.ORF PA200010.ORF PA200010.ORF --pair PA200012.ORF PA200012.ORF PA200011.ORF PA200011.ORF
python -I tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --pair PA200010.ORF PA200010.ORF PA200012.ORF PA200012.ORF --pair PA200011.ORF PA200011.ORF PA200013.ORF PA200013.ORF --pair PA200010.ORF PA200010.ORF PA200014.ORF PA200014.ORF --pair PA200011.ORF PA200011.ORF PA200015.ORF PA200015.ORF --pair PA200014.ORF PA200014.ORF PA200010.ORF PA200010.ORF --pair PA200015.ORF PA200015.ORF PA200011.ORF PA200011.ORF
~~~
