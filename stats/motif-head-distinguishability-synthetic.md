# Motif-head distinguishability: frozen synthetic model

Research by @mszyndel, 2026-12-21 UTC. Builds on #1297, #197, #1124,
#1205 and #1213. These are unverified research results, not a finding.

## Model and exact classification

Both candidates start at the first bit of six complete `100xxxxx` octets.
The ordinary candidate reads capped-k5 words throughout. The literal candidate
counts six eight-bit fields, then reads that same grammar. An ordinary word is
q<12 zeros, one and five arbitrary suffix bits; otherwise it is twelve zeros
followed by twelve arbitrary raw bits. Counts are candidate units, not samples.

At a completed word the parser state is unary count zero. Other states are
unary counts 1–11, suffix bits remaining 1–5, and raw bits remaining 1–12.
The joint graph reads one shared bit at a time; each edge is weighted by
ordinary completions minus literal completions. A first simultaneous completed
boundary is absorbing. Its accumulated weight classifies equal-count or
unequal-count coalescence. The two paths then have identical future boundary
schedules, and that count difference stays constant under the frozen grammar.
Neither conclusion supplies field values or camera predictor states.

If the finite supplied bits end before a common boundary, the outcome is
unresolved on that finite input. It is not proof of infinite disagreement.
An infinite path avoiding the absorbing boundary stays unsynchronized. In this
finite graph, such a path eventually stays in a cyclic strongly connected
component. Conversely, a reachable closed walk outside the absorbing boundary
can be repeated indefinitely. A nonzero-weight closed walk gives unbounded
count difference; no arbitrary continuation cutoff resolves this case.

## Enumerated results and proof certificates

`tools/motif_head_automaton.py --analyze` symbolically counts all 1,073,741,824
heads (2^30 free assignments). Dynamic programming merges only identical
parser states, completion counts and sixth-word endpoints, preserving the
number of assignments and one concrete witness per group. Every head has six
ordinary completions at bit 48. The possible ordinary states there are unary
counts 2–7 and suffix bits remaining 1–5: eleven initial states, with zero
initial count difference.

The first-common-boundary graph has 458 reachable states and 914 labelled
edges, including the absorbing state with no outgoing edges. There are 18
strong components, two cyclic components, and one component with nonzero
closed-walk weight. Its canonical graph hash is
`2b6840a32c57ff17548c1e8f1c20cfc12dc42d6be4cba0a299f3e630016bb887`.

For a component, assign each node the weight of a fixed root-to-node path.
If every internal edge preserves those potentials, all closed walks have zero
weight. A discrepant edge produces two root-closed walks of unequal weight
by appending the same return path; at least one is nonzero. The tool emits a
concrete reachable witness, not merely the discrepancy count.

The nonzero certificate uses head octets
`10000000 10000000 10000000 10000001 10000100 10010000`, then prelude `0`.
It reaches state (ordinary boundary, literal unary count 1). The 39-bit cycle
`000000000001000000000101000100001100000` returns to that state without any
common boundary and adds one to the count difference. Repeating it n times
and appending `100000` reaches the first common boundary with count
difference n+1. Thus even eventual coalescence admits unbounded count offsets.
The first common boundary is 7+39n bits after the head. The literal cycle
bits and graph were frozen at 57ea239; a prose length label in that note was
corrected from 37 to 39 without changing the model, certificate or replay rule.

A separate zero-weight certificate reaches (ordinary boundary, literal raw
bits remaining 7). Repeating 24 zeros preserves that offset indefinitely.
The full heads, preludes, exits and finite equal/unequal witnesses are printed
by the tool. A 16-bit bounded search finds finite witnesses only; absence from
that search is never used to prove an outcome impossible.

## Independent checks

Seven tests compare bit transitions with a separate whole-word reader on all
binary strings of lengths 0–16; compare symbolic head counting with explicit
enumeration for one, two and three octets; compare both finite classifiers on
all continuations of lengths 0–12 for each reachable initial state; check
hand-derived closure/truncation and arbitrary escape raw bits; test weighted
cycle detection; and replay the certificates with the whole-word reader at
0, 1, 2, 7 and 32 cycle repetitions. The tests pass. They share the stated
grammar, not an external decoder or camera oracle.

## Camera replay fixed before inspecting results

Use the unchanged classification on public CC0 PA200010.ORF (dark ISO 200),
PA200012.ORF (dark ISO 800), PA210010.ORF (saturated white), PB040038.ORF
(normal), PB040043.ORF (High Res) and PB040043.ORI (companion). Exact public
identities and hashes are retained in samples/om3-flat-338-provenance.json and
samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json.

Enumerate every complete overlapping literal motif after the literal startup
marker in the declared strip. Do not select by nominal tiles, receivers,
successful framing, height or scene statistics. Continue until the first
common completed boundary or the actual strip end, with no word-count cutoff.
Report equal/unequal counts and finite unresolved inputs separately, including
count differences and continuation lengths. Independently compare bit-state
classification with a merged walk of whole-word boundaries.

These are previously studied captures and are not blind validation. The
replay measures coverage of the synthetic classification, not a camera codec.
If equal-count coalescence dominates, downstream receiver agreement cannot
choose a head interpretation there. Unequal cases retain ordinal ambiguity
after framing coalesces. A discriminating physical experiment must constrain
sample counts, values or predictor/reset state before coalescence; otherwise
the two heads remain compatible with the same downstream framing. Report
unsupported tails honestly before requesting new captures or fitting rules.
