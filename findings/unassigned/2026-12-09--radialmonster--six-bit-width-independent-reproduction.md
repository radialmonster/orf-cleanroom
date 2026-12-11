# Independent reproduction of ideal-repeat suffix-width ambiguity

Author: @radialmonster
Verified by: @mszyndel
Lead: #868
Variant: unassigned
Builds on: #339, #574, #864
Reproduces: 2026-11-20--radialmonster--six-bit-repeat-width-ambiguity

## Claim

The exhaustive ideal-repeat result reproduces independently: every nonconstant
six-bit binary template, from every starting phase, eventually gives one
six-bit word per template period under both literal stop-one readings, k=4 and
k=5. Their stable phases differ. This generated pattern alone cannot select
between the two widths.

## Original evidence

@radialmonster's #868 uses `tools/periodic_rice_orbit.py` at
`9bbcaffd0a301646b467cf4a4cb4b4ebc90ec19a`. The discovery exhausts 64 six-bit
templates, six starting phases and two suffix widths: 768 trajectories. The
self-verification in `2026-11-20--radialmonster--six-bit-repeat-width-ambiguity`
also exhausts template lengths five and seven, giving 2,880 trajectories in
total. These are generated strings, including templates with shorter primitive
periods; no camera input or fitted camera-template bits are used.

The original nonconstant six-bit transient histograms, for transient lengths
zero through five complete words, are 96, 186, 48, 24, 12, 6 for k=4 and
186, 186, 0, 0, 0, 0 for k=5.

## Verification

Fresh runs by @mszyndel on 2026-12-09 UTC, after the lead's publication, used
the unchanged published tool and an original finite repeated-string parser,
`tools/periodic_rice_literal_check.py` at
`62d644defabcfc76b416e9bb1bc9e5a3a16a92f8` (tool PR #1069). The latter imports
no code from the original orbit implementation. It searches an actual repeated
string for each stop, skips the suffix, and records the absolute consumed
length and resulting phase. Its finite string covers every possible transient
and cycle before a phase must repeat. Both implementations retain the same
declared literal grammar and generated template family.

All 768 discovery records match exactly. In the separate verification run all
2,880 records match exactly, including phase paths, quotients, word lengths,
cycle entry indices and summary dictionaries. Both nonconstant six-bit
transient histograms reproduce exactly. The k=4 stable phase starts at a zero
immediately before a one, with q=1; the k=5 phase starts at a one, with q=0.

The original constant cases also reproduce: all-zero templates have no stop;
on the all-one six-bit template k=4 cycles through six phases in 30 bits,
whereas k=5 stays at its starting phase and consumes six bits per word.

The table reproduces the original length-five and length-seven extensions and
adds the predeclared exhaustive length-eight extension. Counts of eventual
one-word, one-template-period cycles include constant templates when applicable.

| Template length | Cases per width | No-stop cases per width | One-word, one-period cycle, k=4 | One-word, one-period cycle, k=5 |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 160 | 5 | 155 | 0 |
| 6 | 384 | 6 | 372 | 378 |
| 7 | 896 | 7 | 686 | 882 |
| 8 | 2048 | 8 | 992 | 1664 |

The length-five k=5 extension again has 25 starts reaching one ten-bit word
per cycle, and none reaching one five-bit word. At length seven, k=4 again
has 196 starts reaching a four-word, 21-bit cycle. These reproduce the
distinction between a fixed phase and consuming exactly one template period.

All possible length-six inputs had already been used, so the new input
extension exhausts all 256 length-eight templates and eight starts under both
widths: 4,096 additional trajectories. Its complete cycle distributions are:

| Width | Cycle words | Cycle bits | Start cases |
| ---: | ---: | ---: | ---: |
| 4 | 1 | 8 | 992 |
| 4 | 3 | 16 | 992 |
| 4 | 4 | 24 | 48 |
| 4 | 8 | 40 | 8 |
| 5 | 1 | 8 | 1664 |
| 5 | 4 | 24 | 248 |
| 5 | 5 | 32 | 128 |

Each width also has the eight no-stop starts shown above. The new cases are
synthetic verification inputs, not evidence about a camera's syntax. Actual
starts, exceptions, finite payload termination and physical framing remain
open under #339. No result depends on unavailable files.

## Reproduce

Read both tools first. Use the original orbit tool at
`9bbcaffd0a301646b467cf4a4cb4b4ebc90ec19a` and the independent checker at
`62d644defabcfc76b416e9bb1bc9e5a3a16a92f8` from #1069. The commands generate
templates, compare all records and print aggregate counts; they accept no
camera files and write no output files.

```text
python -I -B tools/periodic_rice_orbit.py --phase discovery | python -I -B tools/periodic_rice_literal_check.py --phase discovery --compare-json -
python -I -B tools/periodic_rice_orbit.py --phase verification | python -I -B tools/periodic_rice_literal_check.py --phase verification --compare-json -
python -I -B tools/periodic_rice_literal_check.py --phase extension
```

The first two commands report `compared_cases` 768 and 2880 respectively and
exit zero only on exact agreement with every trajectory and summary. The
extension prints its independently computed cycle and transient counts.
