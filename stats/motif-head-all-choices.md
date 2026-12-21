# Exact count reachability across all local motif-head choices

Research by @mszyndel, 2026-12-21 UTC. Builds on #197, #1297,
#1369, #1370, #1372 and #1373. Unverified research, not a finding.
Published as measured leads #1375 (six-output head choices) and #1376
(minimum-body bound over all head choices); tool PR #1374.

## Frozen decision before camera replay

The plan was posted on #197 before camera measurements. Use the same ten
previously exposed public inputs as #1372: PA200010/PA200012/PA210010.ORF,
PB040038.ORF, PB040043.ORF/ORI, 12bit-01.ORF/ORI and 14bit-02.ORF/ORI.
First run PA200010 as a resource pilot; attempt all ten sequentially with
2,000,000 processed graph nodes and a count-set span of at most 200,000.
A resource-limited search is inconclusive, never a rejection. Bodies and modes
remain separate; this is not blind validation or a shared-codec claim.

Start immediately after the literal 39/47-zero marker, MSB first, within the
declared strip sequence in TIFF table order. An ordinary word is q<12 zeros,
one and five suffix bits, or twelve zeros followed by twelve arbitrary raw
bits. At every reached cursor beginning six complete 100xxxxx octets, either
read an ordinary word or consume six literal eight-bit fields. Each ordinary
word emits one candidate unit; each literal head emits six. This includes
choices exposed by earlier choices and consumes overlaps within a selected
head. No additional headers, resets, adaptive widths, side fields or offsets
are fitted. Target N is stored width times height, allowing 0–7 arbitrary
terminal fill bits. These count semantics are assumptions, not physical facts.

**Decision:** absence of an exact-N path rejects every selector within this
family. A surviving path is only an existential candidate: it needs a justified
selector and independent physical/value/state constraints. A parallel minimum
ordinary-body count above N rejects every nonnegative head-output multiplicity
under all these cursor choices. If neither condition decides, stop this branch
without treating a surviving reparse as a codec.

## Exact graph and diagnostic controls

Each graph node is a reachable bit cursor. Edges consume one ordinary word
(cost one) or an eligible complete literal head (cost six). Positions strictly
increase, so processing cursors in order is a complete dynamic program.
At a merged cursor, all future edges are identical under this stateless grammar.
The set of reachable output counts is retained exactly as a normalized integer
bitset, including holes. Minimum/maximum alone are never used as membership.
The ordinary-body lower bound is a separate min-cost recurrence with cost one
for an ordinary word and zero for a literal head; it need not come from the
same path as any particular total count.

Deterministic stretches stop at a reached motif, pending cursor or terminal
fill region. Batches cannot cross those bounds; a single ordinary word may
cross an unreachable motif or another path's cursor. All boundaries within
seven bits of EOF are tested, including ones preceding another complete short
word. A recovered exact-N path is traced through predecessor count membership
and replayed as a single deterministic parse. Only its aggregate count, fill,
number of literal choices and selection-list digest are printed.

Before camera replay, nine synthetic tests compare the graph with independent
per-bit, separate-history brute-force enumeration. They cover all eight-bit
tails after one head, 120 seeded random heads/tails, truncation, overlapping
motifs, batching and resource exhaustion. A planted two-block wire has 32
ordinary-only outputs, 26 literal-priority outputs and a valid mixed 29-output
route. A long-final-word control retains count-set holes despite byte-fill
allowance. Equivalent controls remain ambiguous. The algorithm and these
controls are frozen in a commit before measuring public camera outcomes.

## Reproduce

Read `tools/motif_head_choice_contract.py` and its imports first. Substitute
verified local paths for each second filename. Commands read inputs and print
aggregates only.

~~~text
python -I -B tools/test_motif_head_choice_contract.py
python -I -B tools/motif_head_choice_contract.py samples/om3-flat-338-provenance.json --sample PA200010.ORF PA200010.ORF --sample PA200012.ORF PA200012.ORF --sample PA210010.ORF PA210010.ORF
python -I -B tools/motif_head_choice_contract.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF PB040038.ORF --sample PB040043.ORF PB040043.ORF --sample PB040043.ORI PB040043.ORI
python -I -B tools/motif_head_choice_contract.py samples/om1ii-high-res-bit-depth-24859879-provenance.json --sample 12bit-01.ORF 12bit-01.ORF --sample 12bit-01.ORI 12bit-01.ORI --sample 14bit-02.ORF 14bit-02.ORF --sample 14bit-02.ORI 14bit-02.ORI
~~~

Retain every result including incomplete searches. A positive compatibility
flag means exact count-set membership at a permitted fill endpoint, not merely
lying between the minimum and maximum. `minimum_body_words_at_byte_fill_endpoint`
is minimized over all permitted endpoints and paths, with fill already excluded.
If no such endpoint is reachable, no head-output assignment repairs syntax.

## Public result

Code and synthetic controls were frozen at b1b4586 before camera replay.
All ten searches completed within the registered limits. None has an exact-N
route at any endpoint permitting 0–7 arbitrary fill bits. The range columns
below summarize the exact count sets over all such endpoints; membership was
tested on the sets themselves. A range is not an interval assumption.

| Public sample | N | Smallest count minus N | Largest count minus N | Minimum body words minus N | Reachable motif forks | Widest count-set span | Processed graph nodes |
|---|---:|---:|---:|---:|---:|---:|---:|
| PA200010.ORF | 20420640 | 3 | 4 | -23445 | 3908 | 1 | 28483 |
| PA200012.ORF | 20420640 | 10 | 10 | -22994 | 3834 | 1 | 34906 |
| PA210010.ORF | 20420640 | 7 | 7 | -23453 | 3910 | 1 | 15708 |
| PB040038.ORF | 20420640 | 1 | 1 | -23459 | 3910 | 1 | 28548 |
| PB040043.ORF | 50159760 | 324 | 326 | -25446 | 4295 | 3 | 38896 |
| PB040043.ORI | 20420640 | 16906 | 16958 | 12700 | 701 | 52 | 7764 |
| 12bit-01.ORF | 81036800 | 13341 | 13347 | -32721 | 7677 | 6 | 72858 |
| 12bit-01.ORI | 20420640 | 29427 | 29509 | 17397 | 2005 | 83 | 21158 |
| 14bit-02.ORF | 80927712 | 2766249 | 2766510 | 2763309 | 490 | 262 | 4835 |
| 14bit-02.ORI | 20420640 | 29549 | 29638 | 17225 | 2054 | 90 | 21815 |

On the four positive-body-bound inputs, even assigning zero outputs to every
selected head cannot repair the family. The minimum-body objective is minimized
over every reachable head choice, not just #1373's literal-priority path. Fill
is already excluded by considering every permitted stopping boundary, so no
extra subtraction for a possible padding word is needed. This bound does not
rule out the other six files under arbitrary head-output assignments.

A complete unbatched PA200010 rerun reproduces every deterministic output field,
including count-set digests, graph sizes and body minima. All nine synthetic
tests pass. No successful public witness exists under the frozen rules. A
synthetic mixed-choice witness replays to the planted 29-unit count, showing
that the diagnostic can accept a mixture missed by both fixed policies.

This rejects the entire specified family, not a local head interpretation in
isolation. It shares the previous parser and marker-origin assumptions, and
supplies no independent physical coordinate, predictor or value mapping.
Allowing selectors fitted to the entire file was deliberately more generous
than a deployable decoder; even that freedom does not suffice on these inputs.
The next candidate must change another named clause, rather than only choose
between these head readings. A different head syntax/extent remains outside
this result.

All input hashes matched retained CC0 provenance. PA identities use
`samples/om3-flat-338-provenance.json`, PB identities use
`samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`, and the
controlled OM-1 Mark II identities use
`samples/om1ii-high-res-bit-depth-24859879-provenance.json`.
All inputs are publicly available; none is private or unshared.

| Public sample | SHA-256 |
|---|---|
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA210010.ORF | d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |
| PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |
| 12bit-01.ORF | 7f4bc59cf7fccb6f501dea3602cbf1704be49354cc8531aa875cdcecb3931682 |
| 12bit-01.ORI | 8763e1d134e84df981c9958d6f6487dd2e4261c2c712001f3992325ce976bd1a |
| 14bit-02.ORF | a61cf3974abd57bff6db0b7053d4cb67aa333cec45ad97e808b6a9985eb6db95 |
| 14bit-02.ORI | a570b303ce4274f3cd8e9ad00de23e61fee36ea684c99ccc72790a8e2f27f86c |
