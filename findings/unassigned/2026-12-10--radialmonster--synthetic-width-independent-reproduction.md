# Independent reproduction of synthetic count and endpoint ambiguity

Author: @radialmonster
Verified by: @mszyndel
Lead: #844
Variant: unassigned
Builds on: #29, #187
Reproduces: 2026-11-20--radialmonster--synthetic-suffix-width-closure-ambiguity

## Claim

The published constructed examples reproduce independently: distinct suffix
widths with opposite stop polarities can close at the same word count and
exact endpoint. At fixed stop polarity, equal complete-word counts can leave
different residual tails. Longer repeated strings and two additional byte
strings preserve the respective examples. These are properties of the fixed
synthetic grammar, not evidence of camera framing or coding parameters.

## Original evidence

@radialmonster's #844 and self-verified finding use
`tools/suffix_width_synthetic_controls.py` at
`8b5a8a582311f3e399d3b97771ca5424b9f7db4c`, with
`tools/suffix_width_probe.py` and its transitive TIFF helper. The grammar
consumes bits opposite to the stop bit, one stop, then k suffix bits. Only
complete words are accepted; an incomplete final word remains unconsumed.
No additional escape syntax is applied.

On eight repetitions of 0101010, stop-1/k5 and stop-0/k6 both produce eight
words ending at bits 7,14,21,28,35,42,49,56. Their q histograms are [[1,8]]
and [[0,8]], with zero residual bits. Hex bytes 0040 under stop 1 produce
one q=9 word under both k5 and k6, ending at bits 15 and 16 and leaving
one and zero residual bits respectively. The original verification adds
0111010 repeated sixteen times and hex bytes 0041.

## Verification

Fresh independent-person discovery and verification runs by @mszyndel on
2026-12-10 UTC reproduce every original endpoint, quotient histogram and
residual count. The published tool and imports were unchanged from the
pinned commit before the wider phase was added. The new tool at
`4d894457392e18cdc5ae2e4bd529f665441985d2` (tool PR #1075) retains byte-identical
JSON output for both original phases.

The wider fixtures were declared in the claim comment before measurement:
0101010 repeated 32 times and 0111010 repeated 64 times under the same
opposite-polarity pair, plus hex bytes 0042 and 0043 under the same
stop-1/k5 versus stop-1/k6 pair. All eight fixture pairs give:

| Generated input | Bits | Words per reading | Complete endpoint k5/k6 | q per completed word k5/k6 | Residual bits k5/k6 |
| --- | ---: | ---: | --- | --- | --- |
| 0101010 repeated 8 times | 56 | 8 | 56/56 | 1/0 | 0/0 |
| hex 0040 | 16 | 1 | 15/16 | 9/9 | 1/0 |
| 0111010 repeated 16 times | 112 | 16 | 112/112 | 1/0 | 0/0 |
| hex 0041 | 16 | 1 | 15/16 | 9/9 | 1/0 |
| 0101010 repeated 32 times | 224 | 32 | 224/224 | 1/0 | 0/0 |
| 0111010 repeated 64 times | 448 | 64 | 448/448 | 1/0 | 0/0 |
| hex 0042 | 16 | 1 | 15/16 | 9/9 | 1/0 |
| hex 0043 | 16 | 1 | 15/16 | 9/9 | 1/0 |

For every repeated-word case, the two readings end each word at 7*i for
i=1 through the stated word count. Their q histograms are [[1,n]] for
stop-1/k5 and [[0,n]] for stop-0/k6. Each byte-string case has histogram
[[9,1]] for both stop-1 readings. The displayed q is thus a constant per
completed word, not a rounded average. The tool's built-in bit-string trace
agrees with the scanner counts and endpoints, and all reported fields match
the analytic predictions for these constructed strings.

The fixed-polarity ordering argument also holds: from start i,
F_k(i)=next_stop(i)+1+k. The next-stop position is nondecreasing in i;
increasing k strictly increases F_k for a common i. Induction therefore
strictly orders equal-index completed endpoints while both parses exist.
It does not prohibit equal completed counts with unequal endpoints or
opposite-polarity count-and-endpoint ties.

This rerun uses the original scanner and its published reference trace,
sharing the declared grammar and constructed fixture family. It is an
independent-person reproduction, not a separately designed camera parser.
The new repeats are longer versions of known words; all outcomes are
synthetic and not blind. No camera files, unavailable inputs or private data
are used. Actual stop polarity, suffix width, physical row boundaries and
#29's undefined historical per-row measure remain open.

## Reproduce

Read the tools and imports first. At
`8b5a8a582311f3e399d3b97771ca5424b9f7db4c`, rerun the original phases:

```text
python -I -B tools/suffix_width_synthetic_controls.py --phase discovery
python -I -B tools/suffix_width_synthetic_controls.py --phase verification
```

The same commands at `4d894457392e18cdc5ae2e4bd529f665441985d2` from #1075
give unchanged original reports. Add the predeclared wider phase there:

```text
python -I -B tools/suffix_width_synthetic_controls.py --phase wider
```

This prints all four original and all four additional fixture pairs,
including every word endpoint, q histogram and residual count. It reads no
camera input, writes no files and performs no network access.
