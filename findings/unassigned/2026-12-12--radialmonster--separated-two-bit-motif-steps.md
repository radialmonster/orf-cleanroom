# Exact k5 +2-bit motif gaps contain two separated seven-bit words

Author: @radialmonster
Verified by: @radialmonster
Lead: #1167
Variant: unassigned
Builds on: #951, #1027, #1031, #1051, #1163

## Claim

On the seven OM-3 #338 controls, 55 of 490 mutually unique 31,334-bit literal motif gaps close at exactly 5,214 capped-k5 interior words. Each exact pair has two separated seven-bit words. None of the 490 gaps permits removing two consecutive bits at any location to restore an exact six-bit literal one lattice. These are properties of the candidate grammar and the motif selection rule.

## Original evidence

The tool in [#1166](https://github.com/radialmonster/orf-cleanroom/blob/beac38c/tools/motif_two_bit_steps.py) finds every complete overlapping six-field motif from bit 40. It retains only pairs that are mutually unique within the 31,332 ± 4-bit windows. The +2-bit comparison starts immediately after the 48 source-motif bits and stops immediately before the destination motif. The read-only run checked all seven complete SHA-256 values and the public CC0 record in [the #338 provenance](https://github.com/radialmonster/orf-cleanroom/blob/beac38c/samples/om3-flat-338-provenance.json).

| Public CC0 file | +2 gaps | Exact at W−6 with two seven-bit words | Endpoint or count miss |
| --- | ---: | ---: | ---: |
| PA200010.ORF | 20 | 14 | 6 |
| PA200011.ORF | 8 | 7 | 1 |
| PA200012.ORF | 122 | 8 | 114 |
| PA200013.ORF | 115 | 6 | 109 |
| PA200014.ORF | 120 | 13 | 107 |
| PA200015.ORF | 105 | 7 | 98 |
| PA210010.ORF | 0 | 0 | 0 |

## Verification

After the lead opened, an independent direct bit-string scan found the same overlapping anchors and applied reciprocal pitch bounds separately. It tested for zero-quotient runs and either two separated quotient-one words or a single quotient-two word with whole-interior literal expressions. The +2-bit length and the 5,214-word count allow only these two patterns under the tested grammar. It reproduced every field in the original report, including the distances between the longer words. No single cut restored the literal lattice. The placement test uses the first zero on the old grid and last zero on the +2 grid, with no restriction on deletion phase.

The unchanged comparison used three additional public OM-3 files whose full digests matched the [Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/beac38c/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json). Both implementations agreed on all results.

| Public CC0 file | SHA-256 | +2 gaps | Exact with two seven-bit words | Word-ordinal distances in exact pairs |
| --- | --- | ---: | ---: | --- |
| PB040037.ORF | `101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d` | 0 | 0 | No eligible edges |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` | 15 | 10 | 3–7 |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` | 263 | 83 | 3–8 |

None of the 278 additional +2 gaps admits a single cut. PB040039 has one separation of eight ordinals, beyond the original 3–7 range. No test assigns physical row identity or explains the origin of the extra bits.

## Reproduce

At `beac38c6441fa1d4cec69a1e9e8f38f2f5f4f22a`, rerun with each exact public name and its local file, using the appropriate CC0 provenance. The tool checks the SHA-256 before measuring.

```text
python -I -B tools/motif_two_bit_steps.py samples/om3-flat-338-provenance.json --sample NAME FILE
python -I -B tools/motif_two_bit_steps.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample NAME FILE
```

Read `gap_deltas`, `plus_two_single_cut_possible`, `plus_two_candidate_outcomes` and `two_seven_word_ordinal_distances`.
