# Necessary whole-file count check for motif-head interpretations

Research by @mszyndel, 2026-12-21 UTC. Builds on #197, #1297, #1369,
#1370, #951 and #1130. Measured leads: #1372 (whole-contract checks) and
#1373 (head-output-independent body bound). Unverified research, not a finding.

## Frozen contracts and decision

The contracts and ten-input panel were registered on #197 and frozen at
d984e67 before measuring these outcomes. Later code adds an unbatched reader
check and a reporting flag, without changing either contract.

Both start just after the literal 39/47-zero marker and use capped k5 words:
q<12 zeros, one and five suffix bits, or twelve zeros followed by twelve
arbitrary raw bits. There are no other headers, side fields or resets. The
ordinary contract reads only these words. Literal-priority instead consumes
six eight-bit fields whenever six complete 100xxxxx octets begin at its
current cursor; advancing 48 bits consumes overlaps. It does not choose rows,
phases, particular files or only successful receivers.

The independent container reader supplies N=stored width times stored height.
**One candidate unit per stored site is an explicit contract assumption, not
an established physical interpretation of the coding.** At the Nth unit,
allow 0–7 remaining bits of arbitrary fill, a deliberately generous necessary
condition. Record exact end/all-ones fill separately. A short count or a longer
tail rejects that complete contract. If both pass, retain both; if both fail,
select neither. No startup offset or parameter is fitted after the result.

The diagnostic first distinguishes two planted generators of the same wire
bytes: sixteen ordinary words versus six literal fields plus seven words.
Known counts 16 and 13 select the respective generators. An equal-count
control remains ambiguous. Synthetic tests also compare batching to separate
word-by-word and slow bit-level readers, preserve overlapping-head policy and
handle N inside a literal group and incomplete escapes.

## Public result

Both contracts fail the necessary count/fill condition on every predeclared
input: zero passes in twenty file/contract checks. All reach N too early,
leaving more than seven bits. The two bodies and High Res/ORI modes remain
separate. These are previously studied files, not blind scene validation.

| Public CC0 sample | Declared sites | Ordinary excess complete units | Ordinary bits after N | Literal-priority excess | Literal-priority bits after N | Literal heads selected |
|---|---:|---:|---:|---:|---:|---:|
| PA200010.ORF | 20420640 | 4 | 25 | 4 | 25 | 3908 |
| PA200012.ORF | 20420640 | 10 | 63 | 10 | 63 | 3834 |
| PA210010.ORF | 20420640 | 7 | 45 | 7 | 45 | 3910 |
| PB040038.ORF | 20420640 | 1 | 11 | 1 | 11 | 3910 |
| PB040043.ORF | 50159760 | 326 | 1960 | 324 | 1948 | 4295 |
| PB040043.ORI | 20420640 | 16958 | 105590 | 16907 | 105270 | 701 |
| 12bit-01.ORF | 81036800 | 13347 | 80579 | 13342 | 80549 | 7677 |
| 12bit-01.ORI | 20420640 | 29509 | 184272 | 29427 | 183728 | 2005 |
| 14bit-02.ORF | 80927712 | 2766510 | 18278015 | 2766249 | 18276264 | 490 |
| 14bit-02.ORI | 20420640 | 29638 | 185342 | 29549 | 184761 | 2054 |

A complete unbatched walk of PA200010 reproduces every original result field
exactly. All six synthetic tests pass. No camera rendering or external decoder
output is used. Known ordinary-only counts are controls; the literal-priority
policy and its explicit whole-contract rejection are the additional test.

## Generous bound after discarding every head's output

As an exploratory arithmetic follow-up to the frozen measurement, allow any
nonnegative number of output units per selected literal head, including zero,
while retaining its 48-bit extent, the frozen cursor policy and one output
per ordinary body word. The number of non-head body words is
complete_units minus six times literal_heads_selected. Because an ordinary
word is at least six bits, at most one complete body word can be arbitrary
0–7-bit terminal fill. Thus body_words minus N minus one is a generous lower
bound on unexplained body outputs, independent of all head-output counts.

| Public sample | Non-head ordinary body words | Excess beyond N after allowing one padding word |
|---|---:|---:|
| PB040043.ORI | 20433341 | 12700 |
| 12bit-01.ORI | 20438037 | 17396 |
| 14bit-02.ORF | 83691021 | 2763308 |
| 14bit-02.ORI | 20437865 | 17224 |

Only these four files have a strictly positive bound. The other six are not
ruled out by this weaker bound; that is not a pass of a complete contract.
On these four, changing only how many outputs the selected literal heads emit
cannot reconcile N. At least one other clause, such as body framing, body
output meaning, startup or termination, must change. This does not exclude
different head-selection/cursor policies or establish which change the camera
uses. It makes the missing prerequisite more specific than a choice of head
output semantics.

The bound is a one-off count over existing aggregate reports:

~~~python
import json
for line in open("contract-results.jsonl", encoding="utf-8"):
    r = json.loads(line)
    v = r["literal_priority"]
    body = v["complete_units"] - 6 * v["literal_heads_selected"]
    excess = body - r["declared_sites"] - 1
    print(r["sample"], body, excess, excess > 0)
~~~

The result does not establish that the camera uses neither local head
interpretation. It rejects each stated combination of start, grammar, global
head-selection policy, one-unit count, omitted side information and fill.
Changing one clause is a new, separately justified contract, not a reason to
choose a convenient offset on each file. Local equal-boundary evidence from
#1370 cannot supply the missing whole-file interpretation.

All exact hashes match retained public CC0 provenance. PA files use
samples/om3-flat-338-provenance.json, PB files use
samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json, and the controlled
12bit/14bit files use samples/om1ii-high-res-bit-depth-24859879-provenance.json.
No unavailable inputs were used.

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

## Reproduce

Use tools/motif_head_file_contract.py and substitute verified local paths for
each second filename. Counts are read from the declared strips; commands print
aggregates only.

~~~text
python -I -B tools/motif_head_file_contract.py samples/om3-flat-338-provenance.json --sample PA200010.ORF PA200010.ORF --sample PA200012.ORF PA200012.ORF --sample PA210010.ORF PA210010.ORF
python -I -B tools/motif_head_file_contract.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF PB040038.ORF --sample PB040043.ORF PB040043.ORF --sample PB040043.ORI PB040043.ORI
python -I -B tools/motif_head_file_contract.py samples/om1ii-high-res-bit-depth-24859879-provenance.json --sample 12bit-01.ORF 12bit-01.ORF --sample 12bit-01.ORI 12bit-01.ORI --sample 14bit-02.ORF 14bit-02.ORF --sample 14bit-02.ORI 14bit-02.ORI
python -I -B tools/motif_head_file_contract.py samples/om3-flat-338-provenance.json --no-batch --sample PA200010.ORF PA200010.ORF
python -I -B tools/test_motif_head_file_contract.py
~~~

For each mode read units_minus_declared_sites, bits_after_N,
count_and_byte_fill_compatible and literal_heads_selected. The compatibility
criterion is evaluated at N, not merely by parsing to EOF: up to seven fill
bits could themselves look like another six-/seven-bit word.

## What would establish a camera interpretation

A surviving hypothesis must first account coherently for startup,
initialization/control material, adaptive code lengths and termination on a
reserved corpus. It then needs independently registered sample boundaries or
pre-head value/predictor constraints that discriminate the head readings.
The present two contracts cannot be used as if that prerequisite had passed.

An OM-1 Mark II is available for a future controlled campaign. That does not
make its grammar the OM-3 grammar. Before requesting more ordinary dark/flat
shots, freeze a body-specific complete candidate and a measurable outcome
whose alternatives actually differ; test that diagnostic with known synthetic
truth. A moved physical landmark with fixed camera/settings and separate
repeats can test registration, following CAPTURE_PROTOCOL.md, but coarse
rendered-preview alignment alone does not establish exact raw sample counts.
No new capture or hardware action has been performed or is requested by this
count check.

