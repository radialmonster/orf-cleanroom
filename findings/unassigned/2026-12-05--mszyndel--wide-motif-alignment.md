# Wider word columns retain motifs missed by the narrow OM-3 search

Author: @mszyndel
Verified by: @mszyndel
Lead: #1063
Variant: unassigned
Builds on: #1051, #951, #197, 2026-12-05--Hrt-Htk--motif-block-independent-reproduction

## Claim

The literal six-field pattern missing from the first 24 candidate word columns in the later regions of three public OM-3 files is not absent from those candidate blocks. At unchanged #1051 cuts, word-aligned matches at columns >=24 occur in 2771/3392, 2843/3400 and 3979/5638 complete blocks respectively, while columns 0..23 have zero matches. Off-word literal matches also occur.

This answers the bounded wider/off-word search question on those files. It does not identify a unique tracked motif, a physical row, header, border, pixel value or camera grammar. A larger search has more opportunities for accidental matches; the fixed local byte-shuffle comparator is descriptive only, with explicit changed denominators and no significance claim.

## Original evidence

Found by @mszyndel, 2026-12-05 UTC. The protocol was frozen on #1051 before results. Tool PR #1062, source `83e20dc4e725dbaade43da3cc3382e5e3fe3dafc`, `tools/motif_wide_alignment.py`. It walks W*H unchanged capped k5/24-bit-escape words after the literal leading zero-run and one. Search every complete 48-bit `(?:100[01]{5}){6}` occurrence. Each start is classified into word columns <24, >=24, or off-word. A full motif may cross a block end; its start assigns it. Summaries use complete blocks only; incomplete control blocks are separate.

Inputs are the named CC0 files in https://zenodo.org/records/23923547 ; retained licence/public identities are in `samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`. Complete hashes match before and after the runs. All three original early-body motif-block counts (444,446,316) and W*H tails (1325,1176,1960 bits) reproduce #1051 exactly. This is previously examined data, not a blind capture holdout.

The original cut indices are 520,512,494. The later region is [cut,H), with H=3912,3912,6132. Regions overlap in their categories: a block can contain both an aligned and an off-word occurrence. Match counts and counts of blocks containing a match are different denominators.

| File | SHA-256 | Cut | Later blocks | Early aligned blocks | Later aligned matches / blocks | Off-word matches / blocks | Any-motif blocks |
|---|---|---:|---:|---:|---|---|---:|
| PB040037.ORF | `101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d` | 520 | 3392 | 0 | 2771 / 2771 | 1593 / 1318 | 3000 |
| PB040041.ORF | `49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f` | 512 | 3400 | 0 | 2843 / 2843 | 1514 / 1277 | 3009 |
| PB040043.ORF | `d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea` | 494 | 5638 | 0 | 3979 / 3979 | 2925 / 2573 | 4329 |

The comparator preserves the first ceil(start_bit/8) bytes, then independently shuffles consecutive 65536-byte chunks using one Python Random seed 20261205. It preserves each chunk's byte histogram and reruns the same parser/search. All three shuffled walks end before W*H words; these are their actual complete later-region denominators, not H-cut:

| File | Control complete later blocks | Early aligned blocks | Later aligned matches / blocks | Off-word matches / blocks | Later region bits |
|---|---:|---:|---|---|---:|
| PB040037.ORF | 2962 | 0 | 45 / 44 | 271 / 231 | 106434843 |
| PB040041.ORF | 2949 | 1 | 46 / 46 | 307 / 265 | 106135873 |
| PB040043.ORF | 4768 | 1 | 487 / 423 | 2259 / 1342 | 273250740 |

The later aligned block fractions are higher in the real files than in this one comparator draw. This does not isolate a causal feature, calibrate significance or validate the candidate word coordinates. Four generated tests pass, including a separate bit-by-bit cursor/all-window matcher. No parameter, phase, cut or strongest path is selected after measurement.

## Verification

Fresh self-verification by @mszyndel on 2026-12-05 UTC, after #1063 was posted and its current body scanned clean. All three complete original JSON reports repeat exactly with unchanged source, cuts and shuffle seed. The original #1051 `motif_block_walk.py --max-col W --per-block` independently gives the same later aligned block totals: 2771,2843,3979 from the fixed cuts. This is a separate traversal/counting implementation sharing the candidate word rule, not independently established word boundaries.

Only after the exact original repeat did a fresh run apply the unchanged rule to PB040043.ORI at predeclared cut 512. This public CC0 companion was not a numerical input to #1063, but had an earlier local run under the parent protocol, so it is not blind. Its complete fresh report matches that local run as well. The full public identity is PB040043.ORI in Zenodo 23923547, SHA-256 `479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f`. The retained CC0 source record is in `samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`. Complete hashes match before and after each run.

| Companion mode | Status | Complete later blocks | Early aligned blocks | Later aligned matches / blocks | Off-word matches / blocks | Any-motif blocks | Later-region bits |
|---|---|---:|---:|---|---|---:|---:|
| real | ok | 3400 | 0 | 626 / 625 | 579 / 474 | 895 | 112335607 |
| block_byte_shuffle | incomplete | 3091 | 0 | 63 / 62 | 315 / 273 | 328 | 110870880 |

The companion has stored dimensions 5220x3912 and leaves 105590 bits after W*H candidate words. It is an additional-file measurement under the fixed rule, not a population or physical-framing assertion. Four synthetic tests pass, including a separate bit-by-bit cursor/all-window literal matcher and exact startup/local-byte-histogram preservation.

The literal predicate exists beyond the original narrow range, but these counts do not identify which occurrences represent the same physical structure. Off-word occurrences can include chance matches. One fixed shuffle draw with different complete-block denominators is descriptive, not calibrated significance, an actual null for all image structure or validation of a camera codec. The original #1051 absence statement was correctly scoped to columns 0..23 and is not contradicted.

Unanswered Next steps from #1063 are retained in V1 G3/G11 by the documentation follow-up: independently identify physical occurrences/intervals and test richer predeclared controls for off-word matches. Closing this bounded numerical lead does not close #1051 or those framing questions.

## Reproduce

At the pinned tool revision, substitute each exact hash-matched public input for FILE:

```sh
python -I -B tools/motif_wide_alignment.py \
  --sample PB040037.ORF 101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d 520 FILE \
  --sample PB040041.ORF 49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f 512 FILE \
  --sample PB040043.ORF d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea 494 FILE
```

Read `real.from_cut` and `block_byte_shuffle.from_cut`, along with status, complete blocks, partial block and bit denominators. No images or payload bytes are printed. Public licence verification is retained separately; the tool checks the full input hash.

For the additional companion at the same source:

```sh
python -I -B tools/motif_wide_alignment.py --sample PB040043.ORI 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f 512 FILE
```

Independent aligned-block check: run the existing walker at the same upstream base with `--max-col 5220` on PB040037/PB040041, or `--max-col 8180` on PB040043.ORF, and `--per-block`. For each original cut, count integer motif columns >=24 in records from that block onward. This is a one-off count over existing tool output:

```python
import json,sys
lines=sys.stdin.read().splitlines()
summary=json.loads(lines[0])
rows=list(map(json.loads,lines[1:]))
cut=int(sys.argv[1])
assert summary['status']=='ok' and len(rows)==summary['H']
print(sum(isinstance(r[3],int) and r[3]>=24 for r in rows[cut:]))
```

All inputs are publicly available CC0. No result depends on an unavailable file; no raw files, images or decoded pixels are included.
