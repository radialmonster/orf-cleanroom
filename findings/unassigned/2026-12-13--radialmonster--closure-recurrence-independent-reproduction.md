# Independent replay reproduces closure recurrence and its anchor sensitivity

Author: @radialmonster
Verified by: @mszyndel
Lead: #1237
Variant: unassigned
Reproduces: 2026-12-12--radialmonster--om3-motif-failure-recurrence
Builds on: #1051, #1171, #1179, #197

## Claim

A fresh independent-person replay reproduces all published numerical figures
of #1237 and its self-verified finding: the four-file recurrence, matched
shift denominators, last-motif and ambiguous-repair controls, and the separate
PB040039 recipient. The original advantage is conditional on the leftmost
motif selection and acquisition panel. It is not physical-row or repair
selection evidence.

## Original evidence

Lead #1237 by @radialmonster measures four public #338 ISO 800 OM-3 darks
with `tools/motif_closure_failure_recurrence.py` from #1236. The original
finding adds last-motif selection, omission of highly ambiguous repairs,
and PB040039 as recipient with PA200012/13/14 as donors. The merged base
and sensitivity tools are `d20edc4` and `83463aa` respectively.

## Verification

Run by @mszyndel on 2026-12-13 UTC, after publication and a clean scan of
the unchanged issue text. Two generated tests passed before camera scoring:
closure/category distinctions and an explicit matched donor mask with a
missing-offset control. The original base command was run first, then the
sensitivity command, then the published mixed panel. Removing only the
`sensitivity_controls` key from the second report exactly reproduces the
first report, field for field. The original saved JSON artifacts were not
provided, so comparison with the published evidence is of numerical figures,
not a claim to have reproduced an unavailable reference checksum.

The run used the existing tool at `f1de1d761f78d5c34613c78980406777b19cf511`,
including the sensitivity implementation from `83463aa`. This is a new
independent-person run of the same algorithm and clean-room strip reader,
not a separately implemented parser or blind capture cohort.

The fixed rule retains the first complete literal six-field motif in a
6W+12-bit tile from bit 40, then tests [left+48,right) on adjacent occupied
tiles. Capped k5 closure requires W-6 words and zero remainder. The terminal
category requires W-6 words, an ordinary last word and one remaining bit.
All other failures are kept separate. Donors must be eligible at every offset
0, +/-2, +/-4, +/-8 and +/-16 on the same roster, without wrapping. The
three-donor test needs two votes. No geometry, offsets or thresholds are fitted.

All complete hashes matched retained public CC0 provenance. PA identities
come from `samples/om3-flat-338-provenance.json` (#338); PB identities from
Zenodo 23923547 in
`samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`, both at the
run's pinned base. No private input or unavailable-only number contributes.

| Public input | SHA-256 |
|---|---|
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PA200014.ORF | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |

### Published original and sensitivity figures reproduced

| Comparison | Same tile | Pooled eight nonzero shifts |
|---|---|---|
| Any failure, one donor | 77/269 | 58/2152 |
| Terminal one bit, same category | 27/194 | 12/1552 |
| Other failure, same category | 36/75 | 36/600 |
| Any failure, two donors | 15/61 | 12/488 |
| Last-motif rule, two donors | 5639/7047 | 45252/56376 |
| Exclude highly ambiguous repairs: other, one donor | 14/53 | 14/424 |
| Exclude highly ambiguous repairs: any, two donors | 10/56 | 7/448 |

The original same-tile two-donor rule flags 15/9748 exact recipients. The
paired roster contains 38397 ordered comparisons; shifts -2 and +2 account
for 57 of the 58 shifted any-failure matches. Last-motif selection changes
10903 of 15298 coeligible interval bounds. The ambiguity control removes
nine per-capture intervals (2,3,2,2 in original file order). These are repeated
and correlated observations from four captures, not independent samples.

For PB040039, the full classification is 3775 exact, 30 terminal and 17 other
failures. The matched three-donor roster retains 2382 exact and 24 failures
(16 terminal, eight other). Same-tile voting detects 0/24 failures and flags
8/2382 exact intervals; shifted voting detects 1/192 failures. Conditions of
this acquisition are not established as equivalent to #338.

### Additional recipient not used by the lead or finding

After reproducing the published mixed panel, the predeclared additional run
replaced only its recipient with PB040038.ORF. PA200012/13/14 remained the
three donors and all geometry, offsets, classifications and masks were fixed.
PB040038 has 3909 exact intervals and no failed interval. Its matched roster
contains 2463 exact intervals, of which eight are flagged at the same tile;
the eight shifts flag 73/19704. There is no eligible failure denominator,
so this is an exact-recipient flag control, not a failure-detection estimate
or evidence against recurrence. These public captures had prior project
exposure and are not a blind acquisition cohort. All four commands exited
zero with empty stderr. Physical interval coordinates and repair selection
remain open under V1 G11.

## Reproduce

Read `tools/motif_closure_failure_recurrence.py`, its imports and tests at
`f1de1d761f78d5c34613c78980406777b19cf511`. Match every full public hash.
For mixed panels, use a scratch JSON array containing the two tracked public
provenance arrays concatenated, as in the original finding. This changes no
record or licence. Substitute verified paths for uppercase placeholders:

```text
python -I -B tools/test_motif_closure_failure_recurrence.py
python -I -B tools/motif_closure_failure_recurrence.py samples/om3-flat-338-provenance.json --sample PA200012.ORF FILE012 --sample PA200013.ORF FILE013 --sample PA200014.ORF FILE014 --sample PA200015.ORF FILE015
python -I -B tools/motif_closure_failure_recurrence.py samples/om3-flat-338-provenance.json --sensitivity-controls --sample PA200012.ORF FILE012 --sample PA200013.ORF FILE013 --sample PA200014.ORF FILE014 --sample PA200015.ORF FILE015
python -I -B tools/motif_closure_failure_recurrence.py MIXED_PROVENANCE --sample PA200012.ORF FILE012 --sample PA200013.ORF FILE013 --sample PA200014.ORF FILE014 --sample PB040039.ORF FILE039
python -I -B tools/motif_closure_failure_recurrence.py MIXED_PROVENANCE --sample PA200012.ORF FILE012 --sample PA200013.ORF FILE013 --sample PA200014.ORF FILE014 --sample PB040038.ORF FILE038
```

Read `pairwise_pooled`, `two_donor_pooled`, recipient-specific
`two_donor_holdouts`, and `sensitivity_controls`. Sum the eight nonzero
`agreements` cells for pooled shifted numerators; their denominator is eight
times the unchanged recipient-category count. The tool reads samples and
prints aggregate JSON without writes or image output.
