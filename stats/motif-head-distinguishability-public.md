# Motif-head distinguishability: public coverage replay

Measured by @mszyndel on 2026-12-21 UTC. Builds on #1297, #197, #1205 and
#1213. These are unverified research results, not a finding.

The synthetic model, graph classification and six-input design were frozen
at 57ea239 before inspecting these camera outcomes; see
stats/motif-head-distinguishability-synthetic.md. The camera reader was then
implemented and validated with four synthetic tests, including finite
unresolved cycles and cache reuse. It applies the identical grammar without a
continuation cutoff.

Every complete overlapping literal motif after the literal startup marker was
retained. No tile, stored-height, receiver-success, spatial or word-count
filter was used. The declared strip end is the only finite-input limit.
Each joint bit-state outcome is checked against an independent sorted merge
of whole-word boundaries. The two readers share the grammar and container
selection, so their agreement is a functional check, not independent evidence
that the camera uses the grammar.

| Public CC0 sample | All literal starts | Equal-count first common boundary | Unequal count | Finite unresolved | Longest continuation to common boundary (bits) |
|---|---:|---:|---:|---:|---:|
| PA200010.ORF | 6304 | 3910 | 2394 | 0 | 102 |
| PA200012.ORF | 6086 | 3871 | 2215 | 0 | 136 |
| PA210010.ORF | 7827 | 3910 | 3917 | 0 | 22 |
| PB040038.ORF | 6285 | 3910 | 2375 | 0 | 112 |
| PB040043.ORF | 7456 | 4293 | 3163 | 0 | 120 |
| PB040043.ORI | 1367 | 836 | 531 | 0 | 115 |

All 35,325 comparisons agree. There are 20,730 equal-count and
14,595 unequal-count cases, with zero finite unresolved cases. Every
observed unequal case has exactly one more ordinary word than literal fields/
words at the first common boundary. The longest observed continuation is 136
bits. These are descriptive figures for six previously studied captures.
They do not bound other inputs: the frozen synthetic model has both infinite
noncoalescing continuations and arbitrarily large eventual count differences.

After any common boundary, identical grammar implies identical future bit
boundary schedules. A nonzero ordinal difference remains nonzero. Thus equal
framing is broader than equal-ordinal rejoin, and downstream framing alone
cannot identify the literal head's semantic interpretation. The replay does
not measure receiver hits or select a physical sample mapping.

All inputs match retained public CC0 provenance. PA samples use
samples/om3-flat-338-provenance.json; PB samples use
samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json.

| Public sample | SHA-256 |
|---|---|
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA210010.ORF | d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |
| PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |

## Reproduce

Substitute verified local paths for each second filename. Commands read inputs
and print aggregates. Each comparison is checked internally with both readers.

~~~text
python -I -B tools/motif_head_classification_replay.py samples/om3-flat-338-provenance.json --sample PA200010.ORF PA200010.ORF --sample PA200012.ORF PA200012.ORF --sample PA210010.ORF PA210010.ORF
python -I -B tools/motif_head_classification_replay.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF PB040038.ORF --sample PB040043.ORF PB040043.ORF --sample PB040043.ORI PB040043.ORI
~~~

Read literal_starts, classes, count_differences and
maximum_bits_to_common_boundary. Their sums give the table and totals; the
full report also supplies the continuation-length histogram and head states.

## Next discriminating experiment

First independently establish a physical sample/restart boundary spanning a
literal head, rather than deriving it from the candidate parse. In unequal
cases, a known output count between those anchors can test the persistent
ordinal offset. In equal-count cases, downstream counts cannot distinguish
the heads: freeze a value/predictor initialization constrained before the head
and test pre-coalescence values or retained predictor state. Use registered,
reserved captures, and keep both interpretations if those independent
constraints do not distinguish them. This is a proposed physical experiment,
not evidence supplied by the current replay.

