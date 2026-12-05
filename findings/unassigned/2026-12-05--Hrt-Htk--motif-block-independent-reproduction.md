# Candidate W-word motif blocks: independent numerical reproduction

Author: @Hrt-Htk
Verified by: @mszyndel
Lead: #1051
Variant: unassigned
Builds on: #951, #1031, #1035, #1023, #949
Partial: the 22-file numerical table, fixed-phase counts, selected column runs and band-length observations; excludes the general same-column phase identity, physical interpretation and unresolved Next steps

## Claim

A new independent-person run reproduces all 22 published file-table rows of #1051, all 35 displayed fixed-phase window cells, their five first/last pairs, the eight selected column-run lists and the sixteen tabulated band-length excesses. The three PA200010 +2-bit phase steps at blocks 801, 845 and 1389 also reproduce.

The predeclared extension uses all six public E-M5 Mark II darks and OM-5 raw.pixls.us 6343, with unchanged parameters. It is an additional-file test of the method, not a second-person reproduction of previously published results on those seven files. The E-M5 II darks leave 12..67 bits after W*H candidate words; 6343 leaves 6180504 bits and has only eight motif-bearing body blocks. These observations establish no physical rows, pixel values, tail semantics or variant assignment.

The lead's general same-column phase identity is excluded: three PA200010 edges contradict that wording. The measured exception details are reported below so the matching tables cannot be read as verification of that broader claim.

## Original evidence

Lead #1051 by @Hrt-Htk, posted 2026-11-28. Original tool PR #1050, commit `8f6d726545b7ea7d463a11fe7d4202ad1d8ea454`: `tools/motif_block_walk.py` and its candidate-word/container imports. The lead used 22 OM-3 files: seven from #338, six from Zenodo 23923547 and nine from raw.pixls.us 7796..7804. It did not use the seven extension files below.

All inputs are public CC0. The seven PA files have public identities and download links in `samples/om3-flat-338-provenance.json` (#338). The six PB files are the named files in [Zenodo 23923547](https://zenodo.org/records/23923547), recorded in `samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`. The six P101 files are the named files in [Zenodo 23700343](https://zenodo.org/records/23700343), recorded in `samples/e-m5-mk-ii-dark-338-provenance.json`. The pixls IDs and full public names are given below; each catalogue licence was checked as CC0 on download, including duplicate-hash entries. Full SHA-256 values were checked before and after each measurement. Existing @mszyndel manifest rows cover all 29 hashes and are preserved.

## Verification

Run by @mszyndel on 2026-12-05 UTC, after the lead was posted. The claim comment on #1051 declared the complete original-file rerun first, then all six E-M5 II darks and OM-5 6343 without tuning. The original 22-file comparison completed before the extension was inspected. The tool and imported measurement sources are byte-identical between the original revision above and the run's upstream base `369c645`. All 22 synthetic tests pass. Each file has one declared strip, status `ok`, and H complete W-word blocks.

This is independent-person reproduction using the same algorithm, not an independently written parser or a blind test: the public captures and earlier analyses were already exposed. The extension adds two bodies the lead did not measure; it does not constitute seven new captures made for this run.

### Unchanged measure

Start immediately after the first one bit in the declared strip. Parse candidate words using capped k=5 with a 24-bit escape and twelve-bit prefix search. Group consecutive words into H blocks of W words. Inspect only word-start columns 0..23 for the first 48-bit `(?:100[01]{5}){6}` motif. Use reference length R=6W+12, minimum column-run length 50. Body summaries cover blocks 2..H-1. The first two blocks are separate in the tool output. A block is a word count, not a physical row; no decoding or search over alternative parameters is performed.

### Original 22-file table reproduced

Every dimension, tail bit/one count, reference-length count, first off-reference block, motif denominator and published top-column count matches. Top columns below use descending count then ascending numeric column to break ties; this only changes display order within ties.

| File | SHA-256 | W x H | Tail bits (ones) | Body blocks at R | First off R | Motif blocks / body blocks | Top columns: counts |
|---|---|---|---:|---:|---:|---|---|
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` | 5220x3912 | 25 (13) | 3888 | 801 | 3908 / 3910 | 2: 3606, 4: 301, 3: 1 |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` | 5220x3912 | 22 (13) | 3894 | 157 | 3906 / 3910 | 1: 3605, 3: 300, 2: 1 |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` | 5220x3912 | 63 (28) | 4 | 2 | 3834 / 3910 | 2: 1320, 6: 1256, 4: 394 |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` | 5220x3912 | 104 (53) | 1 | 2 | 3844 / 3910 | 4: 1325, 8: 1275, 7: 316 |
| PA200014.ORF | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` | 5220x3912 | 116 (55) | 2 | 2 | 3850 / 3910 | 9: 746, 8: 507, 4: 389 |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` | 5220x3912 | 97 (49) | 1 | 2 | 3849 / 3910 | 3: 808, 10: 662, 9: 402 |
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` | 5220x3912 | 45 (12) | 3910 | None | 3910 / 3910 | 8: 3910 |
| PB040037.ORF | `101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d` | 5220x3912 | 1325 (634) | 0 | 2 | 444 / 3910 | 23: 69, 21: 48, 12: 47 |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` | 5220x3912 | 11 (5) | 3895 | 646 | 3910 / 3910 | 2: 3910 |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` | 5220x3912 | 67 (35) | 9 | 2 | 3830 / 3910 | 3: 1050, 7: 861, 10: 584 |
| PB040041.ORF | `49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f` | 5220x3912 | 1176 (578) | 0 | 2 | 446 / 3910 | 12: 87, 20: 78, 22: 40 |
| PB040042.ORF | `3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993` | 8180x6132 | 51 (18) | 6128 | 2 | 6129 / 6130 | 9: 6129 |
| PB040043.ORF | `d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea` | 8180x6132 | 1960 (847) | 77 | 2 | 316 / 6130 | 20: 128, 16: 51, 14: 37 |
| raw.pixls.us 7796 — OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | 5220x3912 | 17593004 (8657765) | 0 | 2 | 5 / 3910 | 11: 2, 9: 1, 19: 1 |
| raw.pixls.us 7797 — OM System - OM-3 - 16bit (4:3).ORF | `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f` | 8180x6132 | 18389407 (8995449) | 0 | 2 | 9 / 6130 | 9: 2, 10: 2, 0: 1 |
| raw.pixls.us 7798 — OM System - OM-3 - 16bit (4:3).ORI | `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43` | 5220x3912 | 20253764 (9936288) | 0 | 2 | 5 / 3910 | 10: 2, 8: 1, 9: 1 |
| raw.pixls.us 7799 — OM System - OM-3 - 16bit (4:3).ORF | `9da7407d27007320c5bcf4e4d0b8c5c7bb533669cf4fabdf4e6a4b567cf318cc` | 10400x7792 | 18139026 (8935711) | 0 | 2 | 4 / 7790 | 11: 1, 16: 1, 19: 1 |
| raw.pixls.us 7800 — OM System - OM-3 - 16bit (4:3).ORI | `5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58` | 5220x3912 | 18847311 (9260234) | 0 | 2 | 6 / 3910 | 0: 2, 1: 1, 12: 1 |
| raw.pixls.us 7801 — OM System - OM-3 - 16bit (4:3).ORF | `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` | 10386x7792 | 100598799 (49430171) | 0 | 2 | 2 / 7790 | 4: 1, 10: 1 |
| raw.pixls.us 7802 — OM System - OM-3 - 16bit (4:3).ORI | `2f8c0363376fe1c4f669f1c6c881611e8a71e39320bbac3c691405583b671cf2` | 5220x3912 | 18859920 (9271569) | 0 | 2 | 14 / 3910 | 12: 2, 22: 2, 1: 1 |
| raw.pixls.us 7803 — OM System - OM-3 - 16bit (4:3).ORF | `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0` | 8172x6132 | 70677745 (34172715) | 0 | 2 | 3 / 6130 | 3: 1, 9: 1, 18: 1 |
| raw.pixls.us 7804 — OM System - OM-3 - 16bit (4:3).ORI | `bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0` | 5220x3912 | 19843215 (9735145) | 0 | 2 | 3 / 3910 | 12: 1, 14: 1, 23: 1 |

The selected runs (inclusive block endpoints) match: PA200010 `[2,3310,2]`, `[3312,3608,2]`, `[3611,3911,4]`; PA200011 `[2,3308,1]`, `[3312,3608,1]`, `[3612,3911,3]`; PA210010 `[2,3911,8]`; PB040038 `[2,3911,2]`; PB040042 `[3,6131,9]`; PB040037 `[520,3911,none]`; PB040041 `[512,3911,none]`; PB040043 `[494,6131,none]`.

The excess-length pairs (PA200010 / PA200011, bits above R) reproduce at block 3308: 5/5; 3309, 3310 and 3311: 2/2 each; 3608: 18/23; 3609: 10/5; 3610: 19/19; 3611: 4/4. These are descriptive band coincidences, not an explanation for the longer words or motif-column changes.

### Fixed-phase table reproduced

Phase is motif_bit - start_bit - R*b. Both darks and the white have start_bit=40 and R=31332. All 35 displayed cells match, encompassing the 27 earlier cited counts of #1031/#1035. Windows overlap and are not independent replications.

| File | Phase | [0,400) | [400,800) | [800,1200) | [1200,3912) | First / last | [800,1000) | [1000,1200) | [1200,1600) |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| PA200010 | 41 | 398 | 400 | 2 | 0 | 2 / 801 | 2 | 0 | 0 |
| PA200010 | 45 | 0 | 0 | 354 | 190 | 846 / 1389 | 154 | 200 | 190 |
| PA200011 | 43 | 242 | 142 | 0 | 0 | 158 / 541 | 0 | 0 | 0 |
| PA200011 | 47 | 0 | 0 | 373 | 5 | 827 / 1204 | 173 | 200 | 5 |
| PA210010 | 147 | 398 | 400 | 400 | 2712 | 2 / 3911 | 200 | 200 | 400 |

White phase 155 gives zero in all seven windows under this first-match-per-block rule. This does not contradict #1035's all-literal-occurrence counts, which use a different denominator and retain additional matches. All-starts, occupied-tile and tie counts, beyond-nominal starts and strip-end values of those earlier leads are outside this verification.

### General phase identity not verified

Let L_b be block length, m_b its motif bit offset and d_b=m_b-block_start_b its within-block bit offset. The exact bookkeeping equation is phase_(b+1)-phase_b = L_b-R + d_(b+1)-d_b. Equal word columns alone do not ensure equal bit offsets when word lengths vary.

On PA200010, 3904 adjacent body-block edges have the same integer motif column; 3901 meet the simpler identity in #1051 and these three do not:

| Edge b to b+1 | Common column | L_b-R | Observed phase change | d_b to d_(b+1) |
|---|---:|---:|---:|---|
| 3308 to 3309 | 2 | 5 | 7 | 12 to 14 |
| 3309 to 3310 | 2 | 2 | 0 | 14 to 12 |
| 3611 to 3612 | 4 | 4 | 0 | 28 to 24 |

All 3901 eligible PA200011 edges meet that simpler identity. The specific +2-bit PA200010 examples at 801, 845 and 1389 remain correct: phase 41 to 43, 43 to 45 and 45 to 47 respectively. General causal or universal fixed-column wording is not verified by this finding. The exception numbers are also reported on the lead for its author to correct the body.

### Predeclared additional-file measurements

| File | SHA-256 | W x H | Tail bits (ones) | Body blocks at R | First off R | Motif blocks / body blocks | Top columns: counts |
|---|---|---|---:|---:|---:|---|---|
| P1010009.ORF | `ce4e204f1df7064076a2fffdfb32284a6a1bf05d9a04c571178710a25f137b8c` | 4640x3472 | 22 (14) | 3447 | 77 | 3470 / 3470 | 3: 3470 |
| P1010011.ORF | `d34532152c79ef24b22c60c6cf743cef41fe28196b40fe16b557c16b7a7ea03d` | 4640x3472 | 19 (10) | 3445 | 77 | 3470 / 3470 | 3: 3470 |
| P1010013.ORF | `81acdd3675c329b351a634cfb4e22228f2db8df94f36480690e04416ded0817d` | 4640x3472 | 12 (8) | 3445 | 77 | 3470 / 3470 | 2: 3470 |
| P1010017.ORF | `431b03c21b743f13006be4ed9eb18f17e04d4a7ad50281eec3d2f7668d02a2c5` | 4640x3472 | 59 (28) | 2844 | 15 | 3468 / 3470 | 3: 2170, 10: 823, 5: 257 |
| P1010018.ORF | `e39afef52d22200798ea4367da3b6b1178dc44fdababc5dfb9e816ea5b931e3f` | 4640x3472 | 64 (33) | 2882 | 6 | 3467 / 3470 | 2: 2169, 10: 822, 5: 290 |
| P1010019.ORF | `5d8234f321aa9d89fe539c1e4ead24e09696c9bff7ecfcef45a7f1571426ec75` | 4640x3472 | 67 (31) | 2869 | 2 | 3467 / 3470 | 3: 1138, 5: 1030, 11: 823 |
| raw.pixls.us 6343 — OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | 5240x3912 | 6180504 (3103848) | 0 | 2 | 8 / 3910 | 7: 2, 8: 1, 11: 1 |

All three recorded ISO 200 E-M5 II darks (P1010009/11/13) have a motif in every body block, with one column throughout `[2,3471]`: 3, 3 and 2 respectively. The three recorded ISO 800 darks (P1010017/18/19) have changing columns and 2/3/3 motif-missing blocks. Full runs of at least 50 blocks, including the 6343 missing-motif runs, are:

- P1010009.ORF: `[[2,3471,3]]`.
- P1010011.ORF: `[[2,3471,3]]`.
- P1010013.ORF: `[[2,3471,2]]`.
- P1010017.ORF: `[[2,1878,3],[1880,2172,3],[2175,2431,5],[2467,2646,8],[2649,3471,10]]`.
- P1010018.ORF: `[[2,1878,2],[1882,2172,2],[2175,2464,5],[2467,2646,7],[2649,2926,10],[2928,3471,10]]`.
- P1010019.ORF: `[[2,1139,3],[1142,1878,5],[1880,2172,5],[2175,2369,7],[2373,2464,7],[2467,2646,9],[2649,3471,11]]`.
- 6343: `[[2,319,"none"],[321,950,"none"],[952,1320,"none"],[1334,1533,"none"],[1535,1590,"none"],[1592,2203,"none"],[2227,3911,"none"]]`.

OM-5 6343 has R=31452, no body blocks of that length, only eight motif-bearing body blocks, and 6180504 residual bits (3103848 ones). W*H candidate-word completion does not cover its payload or establish its grammar. Likewise the original nine raw.pixls.us OM-3 files retain the large tails in the reproduced table. Short tails on the controlled OM-3/E-M5 II files have not been identified as padding or decoded values.

The remaining #1051 questions stay on that lead: same-body ISO 200 band recurrence on other captures, ISO 800 column determinants, motifs beyond column 23 or away from word starts, and tail/alternative-grammar interpretation. No claim is made about these from this fixed-window run.

## Reproduce

Use `tools/motif_block_walk.py` at `8f6d726545b7ea7d463a11fe7d4202ad1d8ea454` (unchanged at the upstream base above). Acquire the named CC0 inputs from the provenance records or with `tools/pixls_samples.py`, and match full hashes above rather than relying on filenames. For every table row, substitute the matching local file as FILE:

```sh
python -I -B tools/motif_block_walk.py --per-block FILE
```

The summary contains dimensions, tail counts, reference-length counts, first off-reference block, the entire column histogram and all column runs. Per-block records are `[b, start_bit, length_bits, motif_column, motif_bit]`. The following one-off count reads only that existing tool output and prints phase-window counts, band excesses and same-column exception aggregates. For PA200010 pass `41 45`, for PA200011 `43 47`, and for PA210010 `147 155`; omit phase arguments for other files.

```sh
python -I -B tools/motif_block_walk.py --per-block FILE | python -I -c '
import json,sys
lines=sys.stdin.read().splitlines()
s=json.loads(lines[0]); rows=list(map(json.loads,lines[1:]))
R=s["reference_bits"]
P={r[0]:r[4]-s["start_bit"]-R*r[0] for r in rows if r[4] is not None}
windows=((0,400),(400,800),(800,1200),(1200,3912),(800,1000),(1000,1200),(1200,1600))
for phase in map(int,sys.argv[1:]):
    found=[b for b in P if P[b]==phase]
    print("phase",phase,[sum(P.get(b)==phase for b in range(*w)) for w in windows],min(found,default=None),max(found,default=None))
print("band",[(r[0],r[2]-R) for r in rows if r[0] in (801,845,1389,3308,3309,3310,3311,3608,3609,3610,3611)])
eligible=[(a,b) for a,b in zip(rows[2:],rows[3:]) if isinstance(a[3],int) and a[3]==b[3]]
print("same-column edges",len(eligible))
print("exceptions",[(a[0],a[3],a[2]-R,b[4]-a[4]-R,a[4]-a[1],b[4]-b[1]) for a,b in eligible if b[4]-a[4]!=a[2]])
' 41 45
```

All reported numbers rest on the public CC0 files above; no unavailable input, image output or other decoder was used.
