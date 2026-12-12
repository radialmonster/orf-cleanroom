# A single wider ordinary word repairs many failed OM-3 dark candidate intervals

Author: @radialmonster
Verified by: @radialmonster
Lead: #1179
Variant: unassigned
Builds on: #951, #1051, #1154, #1159, #1175

## Claim

On four public ISO 800 OM-3 darks, 89 of 118 failed fixed-k5 motif interiors admit an exact endpoint and W−6 count after widening one ordinary word to k6. Thirty-seven of the 118 have one viable position. Nine intervals have over 5,100 viable positions. The 79 failures that already have the expected count and exactly one residual bit all close when the final ordinary word is widened. The physical role of that bit remains open.

## Original evidence

The [test from #1178](https://github.com/radialmonster/orf-cleanroom/blob/bb2d206/tools/motif_single_width_repair.py) retains the first literal motif in each nominal tile and uses the same adjacent pairs and k5 interior as #1175. At one ordinary start reached by the baseline, it tries k4 or k6 and returns to k5. Capped words keep the same fixed branch. The state after a trial is accepted only if the suffix from its changed endpoint closes at the original raw destination with the required number of remaining words.

| Public CC0 dark | Failed leftmost interiors | Any single-word repair | Exactly one viable change | More than 5,100 viable changes | Expected count and one bit left |
| --- | ---: | ---: | ---: | ---: | ---: |
| PA200012.ORF | 41 | 33 | 14 | 2 | 31 |
| PA200013.ORF | 26 | 19 | 7 | 3 | 15 |
| PA200014.ORF | 22 | 13 | 6 | 2 | 11 |
| PA200015.ORF | 29 | 24 | 10 | 2 | 22 |

The remaining bit in those 79 cases is zero in 35 and one in 44. The four complete hashes and CC0 identities matched [the retained #338 provenance](https://github.com/radialmonster/orf-cleanroom/blob/bb2d206/samples/om3-flat-338-provenance.json).

## Verification

A fresh forward-based implementation after the lead opened used the literal prefix-free alternatives and memoized exact suffixes only from visited trial positions. It reproduced every original report byte for byte, including the full choice-count histograms and the no-repair cases. All 89 original repairs are width increases. A separate run checked four additional files against their complete SHA-256 values in the [public CC0 Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/bb2d206/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json).

| Public CC0 file | Failed k5 interiors | Repairable with k6 | Repairable with k4 | No single repair | Final ordinary word closes expected-count one-bit cases |
| --- | ---: | ---: | ---: | ---: | ---: |
| PB040038.ORF | 0 | 0 | 0 | 0 | No eligible cases |
| PB040039.ORF | 47 | 34 | 0 | 13 | 30/30 |
| PB040042.ORF | 1 | 0 | 0 | 1 | No eligible cases |
| PB040043.ORF | 388 | 124 | 1 | 263 | No eligible cases |

The widths are disjoint in the extension. On PB040039, ten of the 30 terminal cases have a unique repair and twenty also permit other positions. Its remaining bit is zero in 16 and one in 14 cases. These checks classify exact candidate repairs rather than physical sample values.

## Reproduce

At `bb2d206626fb4a533336fd90c137beb435d002f4`, pass each checked public name and file against the correct provenance.

```text
python -I -B tools/motif_single_width_repair.py samples/om3-flat-338-provenance.json --sample NAME FILE
python -I -B tools/motif_single_width_repair.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample NAME FILE
```

Read `leftmost_failures`, `repair_choice_count_frequency`, `repair_widths_frequency`, and `expected_count_and_one_residual_bit`.
