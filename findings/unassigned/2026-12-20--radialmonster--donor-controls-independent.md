# Independent reproduction of donor ISO and row-order controls

Author: @radialmonster
Verified by: @mszyndel
Lead: #1232
Variant: unassigned
Builds on: #1229, #1225, #197
Reproduces: 2026-12-12--radialmonster--om3-mismatched-iso-donor

## Claim

An independent-person replay reproduces the two mismatched-donor panels and the fixed row-order control. Same-ISO subtraction gives lower mean absolute candidate drift than either tested wrong-ISO mean on all twelve matched recipient/depth comparisons. Its ISO 800 drift reduction survives row rotation, which leaves the signed response to constant mean subtraction unchanged.

## Original evidence

The original finding uses the frozen #1229 donor fits, recipient chain nodes 64–255 and corrected #1225 bands. Two mismatched donors per recipient are compared on identical support. The row control rotates each recipient block by half its depth, preserving row parity and the fitted donor mean. This measures a linear candidate recurrence, not a sensor order or a causal ISO effect.

## Verification

Run by @mszyndel on 2026-12-20 UTC with unchanged tools/nominal_grid_bias_transfer.py at 9bdbbe2 after reviewing the source and imports. All 36 displayed same/original-mismatch/alternate-mismatch drift values reproduce to six decimals. Recipient chain-node lists agree across each comparison, with six complete blocks at depth 32 and three at depth 64. The corresponding zero-subtraction baselines reproduce in the independent #1229 replay. Existing donor/grid synthetic controls pass (six tests).

| Recipient | Rows | Same-ISO mean | Original wrong-ISO mean | Alternate wrong-ISO mean |
|---|---:|---:|---:|---:|
| PA200012.ORF | 32 | 1.108635 | 8.495028 | 8.524187 |
| PA200012.ORF | 64 | 0.961171 | 14.711431 | 14.760452 |
| PA200013.ORF | 32 | 1.173899 | 8.648563 | 8.619404 |
| PA200013.ORF | 64 | 0.889358 | 14.104014 | 14.054994 |
| PA200014.ORF | 32 | 0.762782 | 7.511077 | 7.540236 |
| PA200014.ORF | 64 | 1.272567 | 12.637010 | 12.686030 |
| PA200015.ORF | 32 | 0.667696 | 8.082254 | 8.053095 |
| PA200015.ORF | 64 | 0.431625 | 13.883808 | 13.834787 |
| PA200010.ORF | 32 | 0.203947 | 8.369371 | 8.606288 |
| PA200010.ORF | 64 | 0.317362 | 14.067622 | 14.465914 |
| PA200011.ORF | 32 | 0.103251 | 8.460387 | 8.336461 |
| PA200011.ORF | 64 | 0.042399 | 14.141447 | 13.933110 |

The rotated ISO 800 comparison also reproduces: all eight recipient/depth combinations improve, with rotated uncentered mean absolute drift ranging 8.569594–15.848705 and pooled drift 0.516630–1.602112. The maximum absolute difference between native and rotated signed pooled-minus-uncentered drift is 5.329070518200751e-15, within the original 5.4e-15 bound.

All six controlled public darks from #338 already appear in the source cohort. This fresh independent run covers the expanded alternate-donor panel and larger row-order comparison as well as the original lead panel; no additional controlled acquisition is claimed. The unchanged order response is consistent with the linear zero-boundary recurrence: the response to subtracting a constant field does not depend on the residual order. It supplies no discrimination of those two candidate row orders. Physical positions and settings confounded with ISO remain open.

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

Use the unchanged tool at 9bdbbe2. Substitute verified local paths for each second filename. Run the same-ISO, original-mismatch and alternate-mismatch panels in that order:

~~~text
python -I -B tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --rotate-row-order --pair PA200011.ORF PA200011.ORF PA200010.ORF PA200010.ORF --pair PA200013.ORF PA200013.ORF PA200012.ORF PA200012.ORF --pair PA200015.ORF PA200015.ORF PA200014.ORF PA200014.ORF --pair PA200010.ORF PA200010.ORF PA200011.ORF PA200011.ORF --pair PA200012.ORF PA200012.ORF PA200013.ORF PA200013.ORF --pair PA200014.ORF PA200014.ORF PA200015.ORF PA200015.ORF
python -I -B tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --pair PA200011.ORF PA200011.ORF PA200012.ORF PA200012.ORF --pair PA200010.ORF PA200010.ORF PA200013.ORF PA200013.ORF --pair PA200011.ORF PA200011.ORF PA200014.ORF PA200014.ORF --pair PA200010.ORF PA200010.ORF PA200015.ORF PA200015.ORF --pair PA200013.ORF PA200013.ORF PA200010.ORF PA200010.ORF --pair PA200012.ORF PA200012.ORF PA200011.ORF PA200011.ORF
python -I -B tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --pair PA200010.ORF PA200010.ORF PA200012.ORF PA200012.ORF --pair PA200011.ORF PA200011.ORF PA200013.ORF PA200013.ORF --pair PA200010.ORF PA200010.ORF PA200014.ORF PA200014.ORF --pair PA200011.ORF PA200011.ORF PA200015.ORF PA200015.ORF --pair PA200014.ORF PA200014.ORF PA200010.ORF PA200010.ORF --pair PA200015.ORF PA200015.ORF PA200011.ORF PA200011.ORF
~~~

Match recipient, depth and the complete blocks' chain_node lists before comparing donors. Average absolute pooled.vertical_mean_drift separately on each panel. For the order control, apply the same averaging to row_rotated. On each same-ISO block compare pooled minus uncentered signed drift between native and rotated order, then take the maximum absolute difference over ISO 800 recipients. A one-off count over a saved same-ISO aggregate report is:

~~~python
import json
errors = []
for line in open("same-iso-results.jsonl", encoding="utf-8"):
    r = json.loads(line)
    if r["recipient"] in ("PA200010.ORF", "PA200011.ORF"):
        continue
    for report in r["depths"].values():
        for b in report["blocks"]:
            native = b["pooled"]["vertical_mean_drift"] - b["uncentered"]["vertical_mean_drift"]
            rot = b["row_rotated"]
            shifted = rot["pooled"]["vertical_mean_drift"] - rot["uncentered"]["vertical_mean_drift"]
            errors.append(abs(native - shifted))
print(max(errors))
~~~

