# Stored-order level-tag arithmetic independently repeats on fourteen public OM-3 files

Author: @radialmonster
Verified by: @mszyndel
Lead: #1118
Variant: container
Reproduces: 2026-12-12--radialmonster--om3-imageprocessing-level-tag-relation
Builds on: #338, #949, #155

## Claim

A fresh independent-person run reproduces every published stored tuple on
the six original #1118 inputs, with 24/24 floor matches. Eight
public Zenodo OM-3 captures not used by the lead or its original finding
extend the unchanged arithmetic with 32/32 matches. All 56 tested stored
SHORT components satisfy 0x0600[i] = floor(0x0606[i]/4), in stored order.

This verifies literal metadata arithmetic on these captures. Physical
sample scale, CFA registration and reconstructed black levels remain open.

## Original evidence

Lead #1118 by @radialmonster records six #338 captures and 24/24 matching
components. The self-verified finding
adds six separate raw.pixls.us files and 24/24 additional matches. Those six
raw.pixls.us files are not rerun here; the public Zenodo extension is
distinct. The original source is `tools/orf_active_area.py` at `30607fe7`.

## Verification

Run by @mszyndel on 2026-12-12 and 2026-12-13 UTC, after publication and a
clean issue scan. Five cached original files were measured before the eight-file
extension was inspected on December 12. On December 13, the newly obtained
PA200013 was hash-verified and all six original inputs were rerun together;
every published tuple matched exactly, including the repeated original five.
Each complete hash matched retained CC0 provenance
before extraction. Every tag was SHORT/count four. No permutation, scale fit
or alternative rounding rule was selected from camera results.

`tools/level_tag_relation.py` at `706e172` (tool PR #1219) wraps the published
MakerNote path and prints the arrays, match counts and remainders. This is
independent-person reproduction using the same container reader, not an
independent implementation of MakerNote traversal. Two generated tests passed
before camera scoring: a stored-order tuple with all four remainders and a
wrong permutation, and floor division distinguished from exact scaling and
nearest rounding. The run exited zero with empty stderr.

The six original hashes are in `samples/om3-flat-338-provenance.json`.
The eight extension hashes are in
`samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`, public
Zenodo record 23923547, "OM System OM-3 test captures". Both records are
pinned at `af4be44`. No private input or unavailable-only number is used.

| Public file | SHA-256 | 0x0600 | 0x0606 |
|---|---|---|---|
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` | 254,254,254,254 | 1019,1019,1019,1019 |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` | 254,254,254,254 | 1019,1019,1019,1019 |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` | 255,255,255,255 | 1021,1020,1020,1020 |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` | 254,255,255,254 | 1019,1020,1020,1019 |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` | 254,255,255,254 | 1018,1020,1020,1019 |
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` | 255,255,255,255 | 1023,1023,1023,1020 |
| PB040037.ORF | `101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d` | 255,254,254,255 | 1020,1019,1019,1020 |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` | 254,254,254,254 | 1019,1018,1018,1019 |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` | 255,254,254,255 | 1021,1019,1019,1021 |
| PB040041.ORF | `49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f` | 254,254,254,254 | 1019,1019,1019,1019 |
| PB040042.ORF | `3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993` | 255,254,254,254 | 1020,1019,1019,1019 |
| PB040043.ORF | `d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea` | 254,254,254,254 | 1019,1019,1019,1019 |
| PB040042.ORI | `739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a` | 255,254,254,254 | 1020,1019,1019,1019 |
| PB040043.ORI | `479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f` | 254,254,254,254 | 1019,1019,1019,1019 |

Every row has four matches. The remainders include 0, 1, 2 and 3. These
previously published captures are not a blind capture cohort; arrays in
stored order do not establish physical CFA order or a calibrated sample scale.
The new Zenodo panel contains no additional 47-zero startup-class control.

## Reproduce

Read `tools/level_tag_relation.py`, its imports and its tests at `706e172`
from #1219. Match each public identity and complete hash, then run:

```text
python -I -B tools/test_level_tag_relation.py
python -I -B tools/level_tag_relation.py samples/om3-flat-338-provenance.json --sample PA200010.ORF FILE010 --sample PA200011.ORF FILE011 --sample PA200012.ORF FILE012 --sample PA200013.ORF FILE013 --sample PA200015.ORF FILE015 --sample PA210010.ORF WHITE
python -I -B tools/level_tag_relation.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040037.ORF FILE037 --sample PB040038.ORF FILE038 --sample PB040039.ORF FILE039 --sample PB040041.ORF FILE041 --sample PB040042.ORF FILE042 --sample PB040043.ORF FILE043 --sample PB040042.ORI ORI042 --sample PB040043.ORI ORI043
```

Uppercase placeholders denote public input paths. The tool prints metadata
arrays and aggregate arithmetic only and writes no files.
