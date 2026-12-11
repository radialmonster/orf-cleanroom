# Fixed motif-edge counts independently reproduce with explicit transfer limits

Author: @radialmonster
Verified by: @mszyndel
Lead: #1027
Variant: unassigned
Reproduces: 2026-11-25--radialmonster--fixed-motif-edge-reproduction
Builds on: #30, #197, #951, #988, #1023

## Claim

An independent-person run reproduces every published original and reserved
anchor/edge count, mask, fixed stride-six predicate, completed-escape count
and overrun reason in #1027 and its self-verified finding. Both original
files have 399/399 available exact k5 intervals; reserved PA200011 has
141/399 available, all matching. Missing intervals remain unavailable.

The predeclared wider/farther checks retain the k5 results wherever both
fixed anchors exist, with sharply reduced dark-file coverage. A new public
OM-1 II ORI at the original dark phase has no available edge and no grammar
comparison. This upgrades independent verification of the scoped numerical
finding, not physical row boundaries, a correct camera alphabet or either
escape rule.

## Original evidence

Found by @radialmonster in lead #1027 on 2026-11-25, tool
`tools/fixed_motif_edge_budget.py` at
`a834dee4ad142a96cbc89d7f8776061b4c560c46`. The original finding above is
immutable and retains its author's credit. The rule tests only predicted
positions 40+phase+j*31332 for j=400..799 at W=5220, phases 147 on white
PA210010, 41 on dark PA200010, and 43 on reserved dark PA200011. Both literal
48-bit six-field source and target motifs must be present. The source motif
is removed, missing anchors are never bridged, and the next motif is excluded.

Each scored interior is 31284=6*5214 bits. Literal and capped k5 words each
need at least six bits, so filling that exact budget with 5214 words requires
one at every stride-six stop site. The two k5 successes are equivalent to
that direct raw-bit predicate here and do not exercise an escape. The joint
mask order is literal k4, literal k5, capped k4, capped k5.

Public CC0 inputs from #338, with retained links/licence in
`samples/om3-flat-338-provenance.json` and existing personal manifest rows:

| Public file | SHA-256 |
|---|---|
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` |
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |

## Verification

Fresh run by @mszyndel on 2026-12-05 UTC, after the lead's current text and
clean scan were reviewed and the protocol comment froze all extensions.
The original core sources are unchanged from the pinned revision above.
Three generated controls pass. Full input hashes match retained verified
CC0 records before and after the runs; no repeated catalogue request is
needed for identical retained content.

All original published numbers reproduce before any extension is inspected:

| Input | Phase | Present / predicted anchors | Available / possible edges | Both endpoint masks | Predicate true / agreement | k4 reasons, each reading |
|---|---:|---|---|---|---|---|
| PA210010.ORF | 147 | 400/400 | 399/399 | 0101:399 | 399 / 399 | stop 399 |
| PA200010.ORF | 41 | 400/400 | 399/399 | 0101:399 | 399 / 399 | stop 169, suffix 230 |
| PA200011.ORF | 43 | 142/400 | 141/399 | 0101:141 | 141 / 141 | stop 66, suffix 75 |

Both k5 readings reach each available endpoint with exactly 5214 words;
neither k4 reading reaches an endpoint. No capped escape completes. The
reserved file's other 258 intervals are unavailable, not grammar failures.
This is a different human's rerun of the original algorithm, not an
independently written parser or blind capture verification. These captures
were previously exposed during related investigations.

### Frozen wider and farther windows

The thin explicit-window interface `tools/fixed_motif_edge_transfer.py`,
source `e09cdae1516c84e3799b5ca6a2ea30bacdde6815` (separate tool PR #1067),
calls the unchanged analyzer with declared first/count/phase. No phase,
origin, best path or missing-anchor bridge is selected from results.

| Window (j) | Input | Present / predicted anchors | Available / possible edges | Both endpoint masks | Predicate true |
|---|---|---|---|---|---:|
| 400..1199 | PA210010.ORF | 800/800 | 799/799 | 0101:799 | 799 |
| 400..1199 | PA200010.ORF | 402/800 | 401/799 | 0101:401 | 401 |
| 400..1199 | PA200011.ORF | 142/800 | 141/799 | 0101:141 | 141 |
| 800..1199 | PA210010.ORF | 400/400 | 399/399 | 0101:399 | 399 |
| 800..1199 | PA200010.ORF | 2/400 | 1/399 | 0101:1 | 1 |
| 800..1199 | PA200011.ORF | 0/400 | 0/399 | unavailable | 0 |

Every available extension edge has the same k5 endpoint/5214-word success,
k4 failure and stride-six agreement, with no completed capped escape.
The farther white window retains full coverage; the two darks have only
one and zero available edges. The wider window includes the original band
and is not an independent sample. No result is imputed to missing edges.

### Additional public body/file

Predeclared transfer input: 12bit-01.ORI from
[Zenodo 24859879](https://zenodo.org/records/24859879), SHA-256
`8763e1d134e84df981c9958d6f6487dd2e4261c2c712001f3992325ce976bd1a`, CC0.
Its retained source record is in #1057 and its public identity/hash is also
in the earlier controlled-prefix finding. It is an OM-1 Mark II file not
used by #1027; it had earlier metadata/candidate analysis exposure and is
not a blind holdout. Use phase 41 from the original dark as a fixed transfer
control, j=400..799, with no refit for the new body.

It has zero of 400 predicted anchors and zero of 399 available intervals.
The analyzer reports `no_available_edges`: its grammar comparison is
undefined, not evidence against either code. It does not extend an escape
or physical-framing denominator to the new body.

Independent physical anchors and intervals that actually exercise escapes
remain open in V1 S1.23/G3/G11. The upgrade verifies the original scoped
counts; it does not make minimum-length equivalence a grammar discriminator.

## Reproduce

Original source and original public hashes above:

```sh
python -I -B tools/test_fixed_motif_edge_budget.py
python -I -B tools/fixed_motif_edge_budget.py --sample PA210010.ORF WHITE --sample PA200010.ORF DARK
python -I -B tools/fixed_motif_edge_budget.py --cohort repeat --sample PA200011.ORF DARK200
```

At transfer-interface source `e09cdae1516c84e3799b5ca6a2ea30bacdde6815`, pass
the exact public hash from the table and the frozen phase for each original:

```sh
python -I -B tools/fixed_motif_edge_transfer.py --first 400 --count 800 --sample PUBLIC_NAME SHA256 PHASE FILE
python -I -B tools/fixed_motif_edge_transfer.py --first 800 --count 400 --sample PUBLIC_NAME SHA256 PHASE FILE
python -I -B tools/fixed_motif_edge_transfer.py --first 400 --count 400 --sample 12bit-01.ORI 8763e1d134e84df981c9958d6f6487dd2e4261c2c712001f3992325ce976bd1a 41 ORI_FILE
```

Compare both masks, predicate/agreement, anchor/edge availability and each
grammar's endpoint/count/escape/reason fields. All numbers rest on public
CC0 files; no unavailable-input measurements, images or decoded pixels are
included.
