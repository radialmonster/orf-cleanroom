# Single-width repair counts reproduce on available OM-3 files and extend to E-M5 II darks

Author: @radialmonster
Verified by: @mszyndel
Lead: #1179
Variant: unassigned
Reproduces: 2026-12-12--radialmonster--iso800-single-width-motif-repairs
Builds on: #951, #1051, #1154, #1159, #1175
Partial: PA200012 and PA200015 original numerical rows, all four published Zenodo comparisons, and a six-file E-M5 II extension; PA200013 and PA200014 are not rerun here

## Claim

A fresh independent-person run reproduces the published summary figures on
the two locally available original #1179 darks, PA200012.ORF and PA200015.ORF.
It also reproduces all four Zenodo comparison rows in the self-verified
finding. The two unavailable original files are explicitly outside this
verification, so the complete original 89/118 total is not claimed reproduced.

The unchanged enumeration on six public E-M5 Mark II darks has 26 failed
interiors, of which 24 admit at least one ordinary k6 replacement, none a k4
replacement, and two admit neither. Three have exactly one viable change.
All six expected-count, one-bit-residual cases close by widening the last
ordinary word; both residual bit values occur. Physical rows, sample values
and a selector distinguishing widths or a separate field remain open.

## Original evidence

Lead #1179 by @radialmonster records four public OM-3 ISO 800 darks: 118
failed interiors, 89 repairable by one ordinary k6 substitution, 37 with
exactly one viable change, nine with over 5,100 choices, and 79 terminal
one-bit cases. The original tool is `tools/motif_single_width_repair.py`
in #1178 at `e426ce1b9c8bc145fbae0969ceb0c55eca888617`.

Finding `2026-12-12--radialmonster--iso800-single-width-motif-repairs`
repeats the four files and adds PB040038, PB040039, PB040042 and PB040043
ORFs with the merged tool at `bb2d206626fb4a533336fd90c137beb435d002f4`.
The E-M5 II captures were not used by that lead or finding.

## Verification

Run by @mszyndel on 2026-12-12 UTC, after the lead was posted and its text
scanned clean. The available original pair was measured first, followed by
the four published comparisons, then the predeclared six-file additional-body
extension. Missing PA200013 and PA200014 were not substituted or inferred
from the published aggregates. Three generated controls passed before scoring
camera files: final-word widening, first-word shortening, and no override on
a capped word.

The run used the published backward suffix ledger. The tool and its candidate,
motif, interval and strip-reader sources are unchanged between `bb2d206` and
the run's base `af4be4494d4253f166dcdad302678e0ea96ff2f3`. This is a new
independent-person run of the same algorithm, not an independently written
parser. All commands exited zero with empty stderr. These previously studied
public captures are not a blind capture cohort.

The fixed measure retains the first literal six-field motif in every nominal
tile at pitch 6W+12 after bit 40. Only adjacent occupied tiles form edges.
Parse [left+48,right) with capped k5 and require exactly W-6 words and the
original raw endpoint. At one ordinary start reached by the baseline, including
an incomplete last ordinary word, try k4 or k6 and immediately return to k5.
The twelve-zero/twelve-raw-bit cap is unchanged. No physical row is assumed
established by these nominal tiles, and no repair is chosen for reconstruction.

All hashes matched retained CC0 records before measurement. Public identities
are the filenames in `samples/om3-flat-338-provenance.json` (#338),
`samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json` (Zenodo
23923547), and `samples/e-m5-mk-ii-dark-338-provenance.json` (Zenodo 23700343),
all available at the run's pinned base. No private input contributes.

| Public file | SHA-256 |
|---|---|
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |
| PB040042.ORF | `3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993` |
| PB040043.ORF | `d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea` |
| P1010009.ORF | `ce4e204f1df7064076a2fffdfb32284a6a1bf05d9a04c571178710a25f137b8c` |
| P1010011.ORF | `d34532152c79ef24b22c60c6cf743cef41fe28196b40fe16b557c16b7a7ea03d` |
| P1010013.ORF | `81acdd3675c329b351a634cfb4e22228f2db8df94f36480690e04416ded0817d` |
| P1010017.ORF | `431b03c21b743f13006be4ed9eb18f17e04d4a7ad50281eec3d2f7668d02a2c5` |
| P1010018.ORF | `e39afef52d22200798ea4367da3b6b1178dc44fdababc5dfb9e816ea5b931e3f` |
| P1010019.ORF | `5d8234f321aa9d89fe539c1e4ead24e09696c9bff7ecfcef45a7f1571426ec75` |

### Published original rows and comparisons

| Original file | Available edges | Failed interiors | Repairable | Exactly one choice | Over 5,100 choices | Expected count, one bit left |
|---|---:|---:|---:|---:|---:|---:|
| PA200012.ORF | 3828 | 41 | 33 | 14 | 2 | 31 |
| PA200015.ORF | 3833 | 29 | 24 | 10 | 2 | 22 |

All repairs in this pair use k6. Every one of its 53 terminal cases closes
by widening the final word: 25 have residual zero and 28 residual one.
The lead's other two original rows and complete four-file totals remain
unverified by this run.

| Comparison | Available edges | Failed | k6 repairable | k4 repairable | Neither | Terminal one-bit cases closed by final widening |
|---|---:|---:|---:|---:|---:|---|
| PB040038.ORF | 3909 | 0 | 0 | 0 | 0 | No eligible cases |
| PB040039.ORF | 3822 | 47 | 34 | 0 | 13 | 30/30 |
| PB040042.ORF | 6129 | 1 | 0 | 0 | 1 | No eligible cases |
| PB040043.ORF | 4073 | 388 | 124 | 1 | 263 | No eligible cases |

The width sets are disjoint on the comparison files. PB040039 reproduces
16 zero and 14 one residual bits, ten unique and twenty ambiguous terminal
repairs. The PB040043 shortening case is retained, not generalized away.
Only the published summary figures are claimed reproduced: the original
full JSON reports were not supplied as reference artifacts for byte comparison.

### Additional E-M5 Mark II body

| Public dark | Declared ISO | Available edges | Failed | k6 repairable | Neither | Exactly one choice | Terminal final-word widening |
|---|---:|---:|---:|---:|---:|---:|---|
| P1010009.ORF | 200 | 3469 | 0 | 0 | 0 | 0 | No eligible cases |
| P1010011.ORF | 200 | 3469 | 0 | 0 | 0 | 0 | No eligible cases |
| P1010013.ORF | 200 | 3469 | 0 | 0 | 0 | 0 | No eligible cases |
| P1010017.ORF | 800 | 3467 | 7 | 7 | 0 | 0 | 1/1 |
| P1010018.ORF | 800 | 3467 | 8 | 6 | 2 | 1 | 2/2 |
| P1010019.ORF | 800 | 3469 | 11 | 11 | 0 | 2 | 3/3 |

None has a k4 repair. Of the six terminal cases, two residual bits are zero
and four are one; three repairs are unique and three admit alternatives.
The ISO 200 files contain no failed baseline interior, so they supply no
repair-opportunity denominator. This is not a test of ISO causation.
Candidate closure remains insufficient to select physical width semantics.

## Reproduce

Read `tools/motif_single_width_repair.py` and its imports/tests at
`bb2d206626fb4a533336fd90c137beb435d002f4`. Match every full public hash.
Run calibration first, followed by the available original pair, the published
comparisons, and the additional body, with no parameter changes:

```text
python -I -B tools/test_motif_single_width_repair.py
python -I -B tools/motif_single_width_repair.py samples/om3-flat-338-provenance.json --sample PA200012.ORF FILE012 --sample PA200015.ORF FILE015
python -I -B tools/motif_single_width_repair.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF FILE038 --sample PB040039.ORF FILE039 --sample PB040042.ORF FILE042 --sample PB040043.ORF FILE043
python -I -B tools/motif_single_width_repair.py samples/e-m5-mk-ii-dark-338-provenance.json --sample P1010009.ORF FILE009 --sample P1010011.ORF FILE011 --sample P1010013.ORF FILE013 --sample P1010017.ORF FILE017 --sample P1010018.ORF FILE018 --sample P1010019.ORF FILE019
```

Uppercase placeholders denote verified public file paths. The JSON reports
give complete choice-count histograms, repair-width sets, baseline count/error
frequencies and terminal-bit/uniqueness frequencies. The tool reads samples
and prints aggregate counts, without image output, decoded values or writes.
