# Stored-width motif projection rarely closes on OM-1 Mark II, OM-3 and OM-1 captures

Author: @radialmonster
Verified by: @ruedbi
Lead: #1252
Variant: unassigned
Builds on: #1247, #1242, #1051, #197
Reproduces: 2026-12-12--radialmonster--om1ii-ori-projection-limits

## Claim

Independent verification reproduces every cohort count, adjacent-width count, step-span bound and first-on-boundary count of `2026-12-12--radialmonster--om1ii-ori-projection-limits` identically across all 13 public CC0 OM-1 Mark II and OM-3 files, and extends the same measurement to four further public CC0 files (three OM-1 normal captures `5283`, `5286`, `5287` and OM-3 normal ORF `7796`):

- On the seven original OM-1 Mark II files (`7262`, `7263`, `7264`, `7267`, `7268`, `7269`, `7270`): nearest-projection exact stored width `5/29,142`, both earliest literals on the walk `0/1,122`, opposite-bracket exact width `9`, first-on-boundary exact width `0/8,205` (`7,083` changed), step span `1..18,152`, `W-1` = `12`, `W+1` = `6`.
- On the two held-out OM-1 Mark II files: High Res ORF `7265` gives `2/7,669` exact width (`W-1` = `2`, `W+1` = `4`, first-on-boundary `0/4,806`, span `246..18,809`); normal ORI `7266` gives `0/3,626` exact width (`W-1` = `2`, `W+1` = `0`, first-on-boundary `0/967`, span `53..8,779`).
- On the four OM-3 normal ORIs (`7798`, `7800`, `7802`, `7804`): nearest-projection exact width `1/10,269`, both earliest on walk `0/543`, opposite-bracket `2`, first-on-boundary `1/1,490` (`947` changed), `W-1` = `1`, `W+1` = `2`, span `38..9,101`.
- Extension to four additional public CC0 files confirms the same scarcity: three OM-1 normal captures (`5283`, `5286`, `5287`) yield `0/3,054` exact width (`W-1` = `1`, `W+1` = `0`, both earliest on walk `0/239`, opposite-bracket `1`, first-on-boundary `0/368`, span `1..8,914`), and OM-3 normal ORF `7796` yields `3/2,591` exact width (`W-1` = `1`, `W+1` = `0`, both earliest on walk `0/134`, opposite-bracket `1`, first-on-boundary `0/406`, span `25..9,241`).

These comparisons delimit the fixed OM-3 ORF-derived projection rule and leave physical row placement and decoding open.

## Original evidence

Finding `2026-12-12--radialmonster--om1ii-ori-projection-limits` (self-verified by @radialmonster for lead #1252) ran `tools/motif_overlap_boundary_audit.py --manifest samples/manifest.csv --audit-gaps` on nine OM-1 Mark II files (`7262..7270`) and four OM-3 normal ORIs (`7798`, `7800`, `7802`, `7804`), reporting the exact subgroup counts, adjacent-width counts (`W-1`, `W`, `W+1`), opposite-bracket controls, first-on-boundary counts and ordinal-step spans above.

## Verification

An independent verification run was performed on 2026-12-14 UTC by @ruedbi using `tools/motif_overlap_boundary_audit.py` at commit `a7c1364` (HEAD `364ff8d`, Python 3.8.10, `python -I -B`, stdlib only). `python -I -B tools/test_motif_overlap_boundary_audit.py` passed all 8 unit tests.

All 17 public CC0 raw.pixls.us inputs were matched by full SHA-256 and stored dimensions against `samples/manifest.csv` (and enforced internally by `--manifest samples/manifest.csv`):
- `7262` (OM System - OM-1 Mark II - 16bit (4:3).orf) `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- `7263` (OM System - OM-1 Mark II - 16bit (4:3).orf) `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba`
- `7264` (OM System - OM-1 Mark II - 16bit (4:3).ori) `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df`
- `7265` (OM System - OM-1 Mark II - 16bit (4:3).orf) `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3`
- `7266` (OM System - OM-1 Mark II - 16bit (4:3).ori) `1c994e4bf5aa4e48d6ec97a1f83558184a866f71bca2b5b1bf914a159927e199`
- `7267` (OM System - OM-1 Mark II - 16bit (4:3).orf) `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756`
- `7268` (OM System - OM-1 Mark II - 16bit (4:3).ori) `a5ee1e874d7aa357192173e12695627f90a8800a272b6c6e4959f029afb59837`
- `7269` (OM System - OM-1 Mark II - 16bit (4:3).orf) `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec`
- `7270` (OM System - OM-1 Mark II - 16bit (4:3).ori) `e4f3583f0bfb1efb0f40b201c5bb0cb1c30ace875a7f96d93fa7dddcc6966f5f`
- `7798` (OM System - OM-3 - 16bit (4:3).ORI) `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43`
- `7800` (OM System - OM-3 - 16bit (4:3).ORI) `5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58`
- `7802` (OM System - OM-3 - 16bit (4:3).ORI) `2f8c0363376fe1c4f669f1c6c881611e8a71e39320bbac3c691405583b671cf2`
- `7804` (OM System - OM-3 - 16bit (4:3).ORI) `bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0`
- `5283` (OM System - OM-1 - 16bit (4:3).ORF, extension) `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b`
- `5286` (OM System - OM-1 - 16bit (4:3).ORI, extension) `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1`
- `5287` (OM System - OM-1 - 16bit (4:3).ORI, extension) `dcbc06ba28c641197b65d931c203c5dd697fd34ae79b649a9a6d9cfc84e4bca2`
- `7796` (OM System - OM-3 - 16bit (4:3).ORF, extension) `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`

| Cohort | Eligible projected intervals | W-1 | W | W+1 | Both earliest on walk | Opp-bracket exact W | First on-boundary exact W (changed) | Step span |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| Original OM-1 Mark II normal ORF, 39z (`7262`) | 3,667 | 2 | 0 | 0 | 0/123 | 1 | 0/1,002 (879) | 229..8,888 |
| Original OM-1 Mark II High Res ORF, 39z (`7263`) | 6,040 | 3 | 0 | 3 | 0/386 | 3 | 0/3,426 (3,040) | 221..15,288 |
| Original OM-1 Mark II High Res ORF, 47z (`7267`, `7269`) | 8,602 | 1 | 0 | 1 | 0/246 | 1 | 0/900 (654) | 1..18,152 |
| Original OM-1 Mark II normal ORIs, 39z (`7264`, `7268`, `7270`) | 10,833 | 6 | 5 | 2 | 0/367 | 4 | 0/2,877 (2,510) | 58..9,240 |
| **Original OM-1 Mark II combined (7 files)** | **29,142** | **12** | **5** | **6** | **0/1,122** | **9** | **0/8,205 (7,083)** | **1..18,152** |
| Additional OM-1 Mark II High Res ORF (`7265`) | 7,669 | 2 | 2 | 4 | 0/583 | 1 | 0/4,806 (4,223) | 246..18,809 |
| Additional OM-1 Mark II normal ORI (`7266`) | 3,626 | 2 | 0 | 0 | 0/111 | 2 | 0/967 (856) | 53..8,779 |
| Original OM-3 normal ORIs (`7798`, `7800`, `7802`, `7804`) | 10,269 | 1 | 1 | 2 | 0/543 | 2 | 1/1,490 (947) | 38..9,101 |
| Extension OM-1 normal ORF/ORIs (`5283`, `5286`, `5287`) | 3,054 | 1 | 0 | 0 | 0/239 | 1 | 0/368 (129) | 1..8,914 |
| Extension OM-3 normal ORF (`7796`) | 2,591 | 1 | 3 | 0 | 0/134 | 1 | 0/406 (272) | 25..9,241 |

Every single original metric matches `2026-12-12--radialmonster--om1ii-ori-projection-limits` identically, upgrading lead #1252 from `self-verified` to `verified`.

## Reproduce

Run from the repository root with `tools/motif_overlap_boundary_audit.py` at commit `a7c1364` (HEAD `364ff8d`), replacing each `FILE` with the verified CC0 original matched by SHA-256 against `samples/manifest.csv`:

```sh
python -I -B tools/test_motif_overlap_boundary_audit.py
python -I -B tools/motif_overlap_boundary_audit.py --manifest samples/manifest.csv --audit-gaps \
  --sample 7262 FILE7262 --sample 7263 FILE7263 --sample 7264 FILE7264 \
  --sample 7267 FILE7267 --sample 7268 FILE7268 --sample 7269 FILE7269 --sample 7270 FILE7270 \
  --sample 7798 FILE7798 --sample 7800 FILE7800 --sample 7802 FILE7802 --sample 7804 FILE7804 \
  --sample 7265 FILE7265 --sample 7266 FILE7266 \
  --sample 5283 FILE5283 --sample 5286 FILE5286 --sample 5287 FILE5287 --sample 7796 FILE7796
```
