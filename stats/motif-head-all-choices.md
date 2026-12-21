# Exact count reachability across all local motif-head choices

Research by @mszyndel, 2026-12-21 UTC. Builds on #197, #1297,
#1369, #1370, #1372 and #1373. Unverified research, not a finding.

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
