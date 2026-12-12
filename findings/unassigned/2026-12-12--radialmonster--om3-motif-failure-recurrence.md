# OM-3 dark candidate closure failures recur under leftmost motif selection

Author: @radialmonster
Verified by: @radialmonster
Lead: #1237
Variant: unassigned
Builds on: #1051, #1171, #1179, #197

## Claim

On four public ISO 800 OM-3 dark captures, failures of capped-k5 closure recur at the same nominal tile more often than under matched, fixed even shifts when the leftmost literal motif selects each boundary. The association is sensitive to the choice of motif and the acquisition cohort.

## Original evidence

Take the first complete six-field motif in each nominal tile at pitch 31,332 bits from bit 40. From just after the 48-bit head, follow complete capped-k5 words to the next selected motif. The terminal-one-bit category requires 5,214 words, an ordinary final word and exactly one remaining bit. Exact closure is 5,214 words and zero remaining bits. Group all other outcomes as other failures.

Compare all 12 ordered pairs of distinct captures. For a given recipient tile, include a donor only when the donor is eligible at offsets 0, ±2, ±4, ±8 and ±16. All shifts have identical support and none wrap.

| Matching condition | Same tile | Pooled nonzero shifts |
|---|---:|---:|
| Any failure | 77/269 | 58/2,152 |
| Terminal one bit, same category | 27/194 | 12/1,552 |
| Other failure, same category | 36/75 | 36/600 |
| Any failure, two or more donors | 15/61 | 12/488 |

The same-tile two-donor rule also flags 15/9,748 exact recipient intervals. Offsets −2 and +2 account for 57/58 pooled shifted any-failure matches. The complete eligible paired roster includes 38,397 ordered comparisons with repeated observations from the same four captures.

## Verification

A second run after #1237 was opened reproduced the original aggregate JSON exactly. A separate panel used PB040039.ORF from public CC0 Zenodo record 23923547 as recipient, with PA200012.ORF, PA200013.ORF and PA200014.ORF as donors. The Zenodo file has 3,775 exact closures, 30 terminal-one-bit failures and 17 other failures before the matched mask. Within the matched mask, the same-tile two-of-three vote identifies 0/24 failures and flags 8/2,382 exact recipient intervals. The pooled shifted vote identifies 1/192 failures. This recipient provides a separate acquisition control whose conditions are not established as equivalent to #338.

Changing both endpoints to the last complete literal motif in the same tile changes 10,903 of 15,298 coeligible interval bounds. The same-tile two-of-three any-failure rate is 5,639/7,047, compared with 45,252/56,376 for the shifted controls. The last-motif rule changes the failure prevalence and removes the original same-tile advantage under that vote. For both anchor rules each file contributes identical eligible tiles to the relevant comparison.

Nine leftmost-motif intervals permit more than 5,100 exact single-word k6 repairs. Removing those per-capture intervals from both recipient and shifted donor eligibility reduces same-category other failures to 14/53 same-tile matches versus 14/424 shifted matches. The two-donor any-failure figures become 10/56 versus 7/448. This is a sensitivity check with a narrower eligible roster.

These are candidate interval associations. Absolute physical positions and the interpretation of extra bits or repair alternatives remain open.

| Public CC0 input | SHA-256 |
|---|---|
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PA200014.ORF | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |

## Reproduce

Use the base tool at `d20edc4659f33ad51f5563913da5ed1eb26882be`. The second command uses the controls at `35001813998b6e9ce8176d08286765ac6961f27f`. Replace the second argument in every pair with the local file path. For the mixed panel, concatenate the two tracked provenance arrays from `samples/om3-flat-338-provenance.json` and `samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json` into a local scratch file named `mixed-provenance.json`.

~~~text
python -I tools/motif_closure_failure_recurrence.py samples/om3-flat-338-provenance.json --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
python -I tools/motif_closure_failure_recurrence.py samples/om3-flat-338-provenance.json --sensitivity-controls --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
python -I tools/motif_closure_failure_recurrence.py mixed-provenance.json --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PB040039.ORF PB040039.ORF
~~~

The reference figures use `pairwise_pooled` and `two_donor_pooled`. For the extension read the `PB040039.ORF` entry in `two_donor_holdouts`. For the alternate motif and ambiguous-repair controls read `sensitivity_controls`. Nonzero shifts are pooled by summing their counts and multiplying the unshifted denominator by eight.
