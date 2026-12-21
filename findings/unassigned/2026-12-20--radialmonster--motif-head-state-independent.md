# Independent reproduction of motif-head candidate predictor states

Author: @radialmonster
Verified by: @mszyndel
Lead: #1213
Variant: unassigned
Builds on: #1205, #1209, #197
Reproduces: 2026-12-12--radialmonster--literal-head-candidate-state-persistence

## Claim

A fresh independent-person run reproduces the published additive-parity state persistence and fixed-reference predictor comparisons. Three additional public captures retain the additive differences after equal-ordinal rejoin. These are candidate-model arithmetic results; physical sample coordinates, reference placement and camera predictor state remain unresolved.

## Original evidence

The reproduced finding uses six forced eight-bit motif fields versus six ordinary capped-k5 words, a shared exact next-tile receiver and an equal-ordinal rejoin within 32 following words. It applies the adjacent-suffix diagnostic of #961 and compares parity states at outputs 40 and 80. The reference comparison uses the earliest longest shared chain and an ordinary left-accumulated reference two chain edges earlier.

Source: tools/motif_head_predictor_probe.py, last changed in 0cfa24c491c6acfe3c0c7d7ba35a14cbb9a68e2b. This run uses unchanged source at repository commit 9bdbbe2. The original finding has nine base rows and nine reference rows. PB040043.ORI supplies only one reference-supported window.

## Verification

Run by @mszyndel on 2026-12-20 UTC, after the lead and finding. All 81 displayed count cells match the original nine-file tables exactly: five base counts and four reference counts per file. Existing synthetic controls pass (three tests). This reproduction shares the published measurement implementation, container reader and candidate assumptions.

PA200014.ORF, PA200015.ORF and PB040043.ORF were predeclared extensions absent from the reproduced finding. They are previously studied public captures, not untouched acquisitions. No cutoffs, model, reference selection or support rule was fitted to these results.

Base columns: N = complete paired windows; E40/E80 = both parity states equal at the indicated cutoff; D = paired difference unchanged; V = candidate values identical after output 40. Reference columns: R = complete supported windows; L/F/M = both parity states equal at output 80 under left/floor-mean/median-gradient prediction.

| Public CC0 sample | N | E40 | E80 | D | V | R | L | F | M |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PA200010.ORF | 3906 | 11 | 11 | 3906 | 3906 | 3306 | 9 | 3306 | 1854 |
| PA200011.ORF | 3905 | 13 | 13 | 3905 | 3905 | 3304 | 10 | 3304 | 1866 |
| PA200012.ORF | 3791 | 1 | 1 | 3791 | 3791 | 324 | 0 | 324 | 282 |
| PA200013.ORF | 3794 | 6 | 6 | 3794 | 3794 | 277 | 1 | 277 | 245 |
| PA200014.ORF | 3800 | 2 | 2 | 3800 | 3800 | 350 | 0 | 350 | 321 |
| PA200015.ORF | 3808 | 0 | 0 | 3808 | 3808 | 293 | 0 | 293 | 261 |
| PA210010.ORF | 3909 | 3803 | 3803 | 3909 | 3909 | 3907 | 3801 | 3850 | 3801 |
| PB040038.ORF | 3909 | 7 | 7 | 3909 | 3909 | 3907 | 7 | 3907 | 2347 |
| PB040042.ORF | 6129 | 4 | 4 | 6129 | 6129 | 6127 | 4 | 6127 | 3656 |
| PB040042.ORI | 2577 | 1 | 1 | 2577 | 2577 | 31 | 0 | 31 | 29 |
| PB040043.ORF | 3697 | 0 | 0 | 3697 | 3697 | 75 | 0 | 75 | 49 |
| PB040043.ORI | 64 | 0 | 0 | 64 | 64 | 1 | 0 | 1 | 1 |

The additive differences persist on every complete new window. Floor mean erases the differences at output 80 on all new reference-supported windows; median-gradient retains differences on some. This supports the stated arithmetic comparison, not a physical decoder or a camera-state identification. All inputs are public CC0, hash matched to the retained provenance; no unavailable inputs were used.

The PA samples are identified in samples/om3-flat-338-provenance.json; the PB samples are in samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json.

| Public sample | SHA-256 |
|---|---|
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200011.ORF | a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA200013.ORF | b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946 |
| PA200014.ORF | 49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca |
| PA200015.ORF | 84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278 |
| PA210010.ORF | d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040042.ORF | 3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993 |
| PB040042.ORI | 739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a |
| PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |
| PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |

## Reproduce

Use the unchanged tool at 9bdbbe2. Substitute verified local paths for each second filename. Each tool command checks the retained CC0 identity and complete file hash before measurement and prints aggregates only.

~~~text
python -I -B tools/motif_head_predictor_probe.py samples/om3-flat-338-provenance.json --reference-predictors --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF --sample PA210010.ORF PA210010.ORF
python -I -B tools/motif_head_predictor_probe.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --reference-predictors --sample PB040038.ORF PB040038.ORF --sample PB040042.ORI PB040042.ORI --sample PB040042.ORF PB040042.ORF --sample PB040043.ORI PB040043.ORI --sample PB040043.ORF PB040043.ORF
~~~

Read complete_paired_windows, cutoffs.40.both_parities_equal, cutoffs.80.both_parities_equal, paired_delta_unchanged and candidate_values_equal_after_40. In reference_predictors read complete_paired_windows and each predictor's 80.both_parities_equal. The first five fields form the base table; the final four form the reference table. No fitted or additional measurement is needed for this count-table comparison.

