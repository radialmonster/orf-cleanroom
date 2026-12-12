# Fixed motif landmark width switches miss declared OM-3 word totals

Author: @radialmonster
Verified by: @radialmonster
Lead: #1154
Variant: unassigned
Builds on: #197, #951, #1127, #1130, #1147, #1150

## Claim

Three fixed one-word k6 switches at literal motif landmarks preserve nominated bit endpoints but miss the declared count on the four original OM-3 captures and one additional ORF. Widening after the motif can remove a candidate word from an interval that already has exactly W words and can leave an original W+1 interval unchanged. Endpoint agreement alone leaves the width decision ambiguous.

## Original evidence

Lead #1154 used [the measurement tool from #1155](https://github.com/radialmonster/orf-cleanroom/blob/0442603/tools/motif_width_switch.py). The baseline is capped k5 from bit 40 with a 24-bit capped branch. Eligible adjacent intervals follow transitive overlap collapse and require raw pitch error at most 256 bits for one inferred advance, two exact candidate-word starts, and W or W+1 baseline words. Each policy widens one ordinary word at a fixed landmark. The three policies are motif start, first candidate start at or after the 48-bit motif end, and that same post-motif site gated on a nonzero quotient.

## Verification

A new traversal after the lead was posted recorded all candidate switch positions from the frozen baseline. It then parsed the complete strip once per policy with the switch applied at those absolute positions. This directly measured the terminal word count in place of adding per-interval changes. Every nominated anchor remained at a complete candidate start. All planned switches were executed as ordinary words. The results reproduced all original counts and extended the comparison to CC0 PB040039.ORF. Each actual input digest matched the [pinned Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/0442603/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json).

All five files declare 20,420,640 sites.

| CC0 file | Baseline W / W+1 intervals | Baseline excess | Motif-start excess | Post-motif excess | Gated post-motif excess | Terminal bits left under all rules |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PB040037.ORF | 2,537 / 52 | +218 | +218 | −524 | −213 | 3 |
| PB040041.ORF | 2,699 / 48 | +194 | +194 | −641 | −279 | 3 |
| PB040042.ORI | 2,462 / 48 | +222 | +222 | −528 | −232 | 1 |
| PB040043.ORI | 19 / 16 | +16,958 | +16,958 | +16,951 | +16,952 | 0 |
| PB040039.ORF | 3,747 / 4 | +11 | +11 | −1,353 | −779 | 1 |

Across the four original files, the ungated post-motif rule repairs 77/164 baseline W+1 intervals but changes 2,257/7,717 exact W intervals to W−1. The gated rule repairs 29/164 and damages 1,335/7,717. On PB040039.ORF the ungated and gated rules each repair two of four W+1 intervals, while reducing 1,362 and 788 exact W intervals, respectively. The fixed motif-start switch changes none of the tested interval counts. None of the policies supplies a physical rule for choosing where a width change belongs.

## Reproduce

At the pinned #1155 merge, verify the named public CC0 samples against their retained provenance.

```text
python -I -B tools/motif_width_switch.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json PB040037.ORF PB040041.ORF PB040042.ORI PB040043.ORI PB040039.ORF
```

Read the per-policy word count and compare it to declared_words. To reproduce the independent traversal rather than the interval sum, mark each eligible absolute switch position using the k5 baseline, start a new walk at bit 40, and consume six suffix bits only at the marked starts. Consume five at all other ordinary starts and keep capped words at 24 bits. Record the candidate ordinal at every eligible motif endpoint and the final complete cut.
