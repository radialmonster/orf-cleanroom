# Local raw motif pitch explains some fixed-pitch rejects

Author: @radialmonster
Verified by: @radialmonster
Lead: #1150
Variant: unassigned
Builds on: #197, #1051, #1133, #1136, #1147

## Claim

On the two selected high-contrast Zenodo OM-3 ORFs, the local raw-bit pitch test in both traversal directions recovers 76 of 100 fixed-pitch tolerance rejects whose inferred advances are in 1–4. It keeps the original integer advances. It also rejects some previously accepted gaps, including enough to reduce accepted coverage on one file. The result does not furnish a complete partition, and the two raw.pixls.us ORI controls do not show the same coverage.

## Original evidence

Lead #1150 and [the merged measurement tool](https://github.com/radialmonster/orf-cleanroom/blob/b4d240d/tools/literal_motif_local_pitch.py) use all arbitrary-bit literal motif starts, collapsed by transitive 48-bit overlap. The fixed pitch is declared strip bits divided by stored height. The forward or reverse pitch estimate is the median of the preceding eight gaps in that traversal whose nearest fixed-pitch advance is one. It excludes the current gap. For each test the unchanged integer advance must be 1–4 and the error at most 256 bits per advance.

## Verification

After the lead was posted, a new eight-phase byte-mask literal scan and a separate bit-string capped k5 cursor reproduced the Zenodo table. The raw procedure does not consume candidate ordinal information. The subsequent comparison uses ordinals only where both starts coincide with candidate word boundaries. It extended the frozen procedure to CC0 PA200012.ORF and PA200013.ORF. A fresh merged-tool run reproduced both raw.pixls.us controls. Each actual SHA-256 matched the applicable pinned [Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/b4d240d/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json), [controlled flat provenance](https://github.com/radialmonster/orf-cleanroom/blob/b4d240d/samples/om3-flat-338-provenance.json) or [public manifest](https://github.com/radialmonster/orf-cleanroom/blob/b4d240d/samples/manifest.csv).

| File | Fixed passes | Fixed rejects | Recovered in both directions | All local passes | Jointly aligned advance agreement |
| --- | ---: | ---: | ---: | ---: | ---: |
| PB040037.ORF | 3,398 | 74 | 66 | 3,451 | 2,984/2,984 |
| PB040041.ORF | 3,443 | 31 | 10 | 3,427 | 3,116/3,116 |
| PB040043.ORF | 4,535 | 145 | 3 | 4,519 | 4,032/4,032 |
| PB040042.ORI | 3,314 | 24 | 16 | 3,315 | 2,943/2,943 |
| PB040043.ORI | 414 | 601 | 233 | 626 | 488/488 |
| PB040039.ORF | 3,866 | 0 | 0 | 3,848 | 3,793/3,793 |
| raw.pixls.us 7800 | 55 | 7,983 | 21 | 21 | 359/380 |
| raw.pixls.us 7804 | 54 | 8,134 | 17 | 19 | 340/368 |
| PA200012.ORF | 3,870 | 0 | 0 | 3,853 | 3,796/3,796 |
| PA200013.ORF | 3,865 | 0 | 0 | 3,849 | 3,821/3,821 |

The two primary ORFs have five more fixed rejects outside k=1–4, and each passes the original tolerance when advances up to eight are admitted. Neither adaptation changes a measured candidate value, and the count comparison concerns only integer advances on jointly aligned gaps.

In a separate exact-endpoint budget for the two primary ORFs, all 92 one-to-four-advance rejects with two exact candidate-word starts still exceed the fixed pitch tolerance when the word count is arithmetically replaced by kW. There are zero complete caps in those gaps. Only seven net extra complete words occur across the 92 gaps. In this candidate grammar, ordinary quotient lengths therefore suffice to retain the measured tolerance failures after word-count normalization.

## Reproduce

Use the tool at the pinned merge commit, with verified CC0 files.

```text
python -I -B tools/literal_motif_local_pitch.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json PB040037.ORF PB040041.ORF PB040043.ORF PB040042.ORI PB040043.ORI PB040039.ORF
python -I -B tools/literal_motif_local_pitch.py samples/om3-flat-338-provenance.json PA200012.ORF PA200013.ORF
```

For raw.pixls.us 7800 and 7804, use the same tool with a JSON provenance list containing the local basenames, pinned SHA-256 values and CC0 licence. Add the word-eligible and word-agree counts from fixed and rejected to obtain the entire jointly aligned comparison.

For the bit budget, restrict the fixed rejects to advances 1–4 and two exact word-start endpoints. In the same capped k5 walk, subtract cumulative ordinary quotient zeros and complete capped counts at the two endpoints. For n complete words, Q ordinary quotient zeros and C caps, the bit gap is 6n + Q + 18C. Replace n with kW only in the arithmetic to test whether the gap still exceeds the fixed pitch tolerance. This arithmetic does not alter the parser.
