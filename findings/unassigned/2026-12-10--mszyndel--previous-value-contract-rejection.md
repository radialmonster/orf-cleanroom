# A fixed previous-coded-value adaptive k contract stops before N

Author: @mszyndel
Verified by: @mszyndel
Lead: #1079
Variant: unassigned
Builds on: #197, #951, #1051

## Claim

The frozen previous-coded-value adaptive-k whole-strip contract in #1079
stops at an incomplete suffix before declared N=W*H words on all three
discovery and all three predeclared additional public OM-3 files. A fresh
post-lead run reproduces every discovery aggregate field exactly.

This rejects only that entire explicit contract on the named inputs, not
adaptive Rice coding or the underspecified method reported on #951. No
physical row origin, local delimiter, value map or codec is established.

## Original evidence

The prospective protocol is [#197 comment 7600633194](https://github.com/radialmonster/orf-cleanroom/issues/197#issuecomment-7600633194).
Tool `tools/previous_value_contract.py` at
`83ae51fd204e9942c76d91b82a07a35b17940e8b` is in separate tool PR #1078.
It uses the existing independent TIFF strip reader. The unique IFD with
largest total declared strip byte count supplies the full strip sequence
and W/H; all six measured files are single-strip 5220x3912, N=20,420,640.
Container extent and dimensions are independent of candidate parsing, while
one word per declared site is an explicit hypothesis.

Require exactly 39 startup zeros and one at payload bit zero, then start
at bit 40, MSB first, with k=5. For q<12 zeros followed by a stop, consume
q zeros, one and k suffix bits; unsigned M=(q shifted left k)+suffix.
At twelve zeros consume those twelve plus twelve arbitrary raw bits as M,
with no stop. After each complete word set next k=max(5,bit_length(M)-1).
Ordinary M is not clipped. There are no side bits, row resets, extra
controls, shifted starts or terminal fill. Exactly N complete words must
end at the declared payload end.

The permissive raw branch accepts every value but separately counts values
below 12*(2**k). It is the #951 candidate branch, not the validity-constrained
patent escape. The coded-M feedback and constant lower bound are likewise
explicit hypotheses rather than a full transcription of the corrected-error
and flatness state in US7715639B2 Formula 16; see PATENTS.md.

The interpretation was motivated by [@AQUINTERO446's report](https://github.com/radialmonster/orf-cleanroom/issues/951#issuecomment-7299361441),
whose original credit is retained. The report does not supply the exact
public file list, startup, raw escape serialization and endpoint convention
needed to reproduce its claimed figures. Its reported OM-1 cohort and
private dark ladder are not tested here. This finding records the newly
specified OM-3 interpretation, not a reconstruction of that missing method.

Discovery on PA200010, PA210010 and PB040041 completed at 21:19:20 UTC on
2026-12-10, before lead #1079 was posted at 21:21:26 UTC. Its three adaptive
completed counts were 20,401,841, 16,501,171 and 20,101,230, ending at bits
122570967, 122570965 and 124591493 respectively. All stopped before N with
an incomplete suffix. The fixed-k5 comparator reached N with tails
25 bits/13 ones, 45/12 and 1176/578, reproducing the #1051 observations.

Before camera scoring, four generated streams totaling 4,228 words matched
every boundary/value of generator truth and a separate per-bit reader.
They cover all 4,096 D12 values, capped words, rising/falling state,
unclipped ordinary values and last-word truncation. The wrong fixed-k reader
fails generator truth on the alternating-small/large fixture; the equivalent
small-value control admits both readings. Four focused tests also check
hand-derived transitions, permissive escapes and tail/ones accounting.

## Verification

The issue text was checked unchanged against the clean-scanned published
protocol. A fresh run started 2026-12-10 at 21:22:20 UTC, after the lead was
posted and scanned, and completed after 231.95 seconds. It exited zero,
with empty stderr and no timeout under the fixed 600-second phase limit.
The original discovery run took 113.08 seconds with the same successful
execution status. All six full hashes match retained public CC0 provenance
before and after measurement; no private input contributes to any number.

All three original aggregate JSON reports match field for field, including
every k/q histogram, endpoint, ordinary/capped count, tail/ones count,
below-threshold escape diagnostic and truncation record. The original three
are repeated before opening the predeclared additional PA200011, PB040038
and PB040039 measurements. Every additional adaptive reading also stops
before N at an incomplete suffix.

Public identities are retained in `samples/om3-flat-338-provenance.json`
and `samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`:

| File | SHA-256 | Role |
| --- | --- | --- |
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` | discovery dark |
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` | discovery clipped white |
| PB040041.ORF | `49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f` | discovery busy |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` | predeclared additional |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` | predeclared additional |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` | predeclared additional |

| Adaptive file | Payload bits | Complete words | Complete endpoint | Unread bits/ones | Capped words/below threshold | Maximum completed-word k |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| PA200010.ORF | 122570968 | 20401841 | 122570967 | 1/1 | 3/3 | 17 |
| PA210010.ORF | 122570968 | 16501171 | 122570965 | 3/2 | 4/3 | 29 |
| PB040041.ORF | 124591496 | 20101230 | 124591493 | 3/2 | 1/1 | 22 |
| PA200011.ORF | 122570960 | 20401809 | 122570956 | 4/4 | 3/3 | 17 |
| PB040038.ORF | 122570920 | 20402579 | 122570915 | 5/4 | 1/1 | 18 |
| PB040039.ORF | 122620304 | 20400249 | 122620303 | 1/1 | 5/5 | 20 |

For every adaptive reading the first incomplete word starts at the listed
complete endpoint and has index equal to the completed count, counted from
zero. Examined position is the payload end. No incomplete word is counted.
The exact completed-endpoint invariant is 40 + ordinary_words +
ordinary_q_sum + ordinary_suffix_bits + 24*capped_words.

The comparator keeps the identical tokenizer, anchors and target count,
changing only the next-k rule to constant five:

| Fixed-k5 file | Complete words | Unread bits | Unread ones |
| --- | ---: | ---: | ---: |
| PA200010.ORF | 20420640 | 25 | 13 |
| PA210010.ORF | 20420640 | 45 | 12 |
| PB040041.ORF | 20420640 | 1176 | 578 |
| PA200011.ORF | 20420640 | 22 | 13 |
| PB040038.ORF | 20420640 | 11 | 5 |
| PB040039.ORF | 20420640 | 67 | 35 |

Those six tails match the #1051 whole-count records. Neither reading passes
strict closure on any input. A bounded parser's small final remainder is
not evidence of framing.

This is a self-verification using the same implementation after publication,
with the declared extra-file extension. Inputs had prior project exposure;
the method/file split is prospective, not a blind capture cohort. Shared
locator, startup, count, serialization and state assumptions mean a failure
does not identify which clause is wrong. No replacement parameters or offsets
were searched after outcomes. The full method/input definition from the
source report and independent local boundary/state evidence remain open
under #197/#951.

## Reproduce

Read `tools/previous_value_contract.py` and its imports at
`83ae51fd204e9942c76d91b82a07a35b17940e8b` from #1078. Match every full
public CC0 input hash. Run generated calibration first:

```text
python -I -B tools/previous_value_contract.py --phase synthetic
python -I -B tools/test_previous_value_contract.py
```

Original discovery and post-lead verification commands:

```text
python -I -B tools/previous_value_contract.py --phase discovery --sample PA200010.ORF DARK --sample PA210010.ORF WHITE --sample PB040041.ORF BUSY
python -I -B tools/previous_value_contract.py --phase verification --sample PA200010.ORF DARK --sample PA210010.ORF WHITE --sample PB040041.ORF BUSY --sample PA200011.ORF EXTRA011 --sample PB040038.ORF EXTRA038 --sample PB040039.ORF EXTRA039
```

Uppercase path arguments denote the matching public files. Output is
aggregate JSON, including complete k/q histograms and first truncations;
no values or pixels are printed. The tool reads samples and writes no files.
Preserve exit/stderr/timeout metadata separately: an unknown input/container
or timeout does not verify a grammar contradiction.
