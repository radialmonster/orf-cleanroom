# Stored-width motif projection rarely closes on OM-1 Mark II and OM-3 ORI captures

Author: @radialmonster
Verified by: @radialmonster
Lead: #1252
Variant: unassigned
Builds on: #1247, #1242, #1051, #197

## Claim

The fixed OM-3 ORF projection rule yields few stored-width intervals on the tested raw.pixls.us OM-1 Mark II ORF/ORI and OM-3 ORI captures. Selecting the first literal already on the continuous candidate walk also yields few exact-width intervals on these cohorts.

## Original evidence

Start the fixed capped-k5 walk after each file's measured literal marker. Enumerate complete six-field motifs at every bit alignment and group them by nominal pitch `6W+12` relative to the marker end. For consecutive occupied tiles either project the earliest literal to the nearest candidate boundary, with earlier ties, or use the first literal already on the continuous walk. The target is exactly the file's stored width in candidate ordinals. The 24-bit cap convention and pitch are fixed across files.

| Public cohort | Nearest-projection exact width | Both earliest literals already on the walk | First on-boundary literal exact width |
|---|---:|---:|---:|
| Seven OM-1 Mark II ORF/ORI captures | 5/29,142 | 0/1,122 | 0/8,205 |
| Four normal OM-3 ORI captures | 1/10,269 | 0/543 | 1/1,490 |

The opposite-bracket control produced nine and two exact steps under the two cohort masks. First-on-boundary selection changes at least one literal in 7,083/8,205 OM-1 Mark II intervals and 947/1,490 OM-3 ORI intervals. All six nearest-projection successes use at least one moved endpoint.

## Verification

A separate post-lead run on the original eleven files reproduces all original reported fields. The audit now also reports the minimum and maximum projected ordinal step per file and the counts at each immediately adjacent width. Public OM-1 Mark II IDs 7265 and 7266 add a High Res ORF and normal ORI, both with the 39-zero marker.

| Cohort | Eligible projected intervals | W−1 | W | W+1 | First on-boundary exact W |
|---|---:|---:|---:|---:|---:|
| Original OM-1 Mark II normal ORF, 39 zeros | 3,667 | 2 | 0 | 0 | 0/1,002 |
| Original OM-1 Mark II High Res ORF, 39 zeros | 6,040 | 3 | 0 | 3 | 0/3,426 |
| Original OM-1 Mark II High Res ORF, 47 zeros | 8,602 | 1 | 0 | 1 | 0/900 |
| Original OM-1 Mark II normal ORIs, 39 zeros | 10,833 | 6 | 5 | 2 | 0/2,877 |
| Additional OM-1 Mark II High Res ORF 7265 | 7,669 | 2 | 2 | 4 | 0/4,806 |
| Additional OM-1 Mark II normal ORI 7266 | 3,626 | 2 | 0 | 0 | 0/967 |
| OM-3 normal ORIs | 10,269 | 1 | 1 | 2 | 1/1,490 |

The original projected OM-1 Mark II steps span 1–18,152 candidate words across files of different widths. The held-out High Res ORF spans 246–18,809 and the held-out normal ORI 53–8,779. The OM-3 ORIs span 38–9,101. The denominator is adjacent projected intervals, including small steps when the chosen motifs sit near a common tile edge. Allowing one word on either side of stored width adds 18 of 29,142 original OM-1 Mark II matches, eight of 11,295 held-out matches and three of 10,269 OM-3 ORI matches. These comparisons delimit the fixed OM-3 ORF-derived rule and leave physical row placement open.

## Public CC0 samples

| raw.pixls.us ID | Public archive name | SHA-256 |
|---|---|---|
| 7262 | OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` |
| 7263 | OM System - OM-1 Mark II - 16bit (4:3).orf | `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba` |
| 7264 | OM System - OM-1 Mark II - 16bit (4:3).ori | `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df` |
| 7267 | OM System - OM-1 Mark II - 16bit (4:3).orf | `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` |
| 7268 | OM System - OM-1 Mark II - 16bit (4:3).ori | `a5ee1e874d7aa357192173e12695627f90a8800a272b6c6e4959f029afb59837` |
| 7269 | OM System - OM-1 Mark II - 16bit (4:3).orf | `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec` |
| 7270 | OM System - OM-1 Mark II - 16bit (4:3).ori | `e4f3583f0bfb1efb0f40b201c5bb0cb1c30ace875a7f96d93fa7dddcc6966f5f` |
| 7265 | OM System - OM-1 Mark II - 16bit (4:3).orf | `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3` |
| 7266 | OM System - OM-1 Mark II - 16bit (4:3).ori | `1c994e4bf5aa4e48d6ec97a1f83558184a866f71bca2b5b1bf914a159927e199` |
| 7798 | OM System - OM-3 - 16bit (4:3).ORI | `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43` |
| 7800 | OM System - OM-3 - 16bit (4:3).ORI | `5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58` |
| 7802 | OM System - OM-3 - 16bit (4:3).ORI | `2f8c0363376fe1c4f669f1c6c881611e8a71e39320bbac3c691405583b671cf2` |
| 7804 | OM System - OM-3 - 16bit (4:3).ORI | `bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0` |

All inputs matched their full SHA-256 and measured stored dimensions against the retained CC0 manifest. The public IDs distinguish captures with repeated archive names.

## Reproduce

Use `tools/motif_overlap_boundary_audit.py` at `e689df3c2f9d5026e22e056752d41a318938c2c8` for the baseline. Use `b5508d899e885bb3d07fb4b1f8f70a94364d1c7d` for the same comparison with the extra step-width fields. Replace each FILE argument with the exact local original. Sum `gap_audit.adjacent_interval_groups`; read `gap_audit.nearest_ordinal_step` for the width-neighbor counts and `boundary_selected_intervals` for actual literal selection.

~~~text
python -I tools/motif_overlap_boundary_audit.py --manifest samples/manifest.csv --audit-gaps --sample 7262 FILE7262 --sample 7263 FILE7263 --sample 7264 FILE7264 --sample 7267 FILE7267 --sample 7268 FILE7268 --sample 7269 FILE7269 --sample 7270 FILE7270
python -I tools/motif_overlap_boundary_audit.py --manifest samples/manifest.csv --audit-gaps --sample 7798 FILE7798 --sample 7800 FILE7800 --sample 7802 FILE7802 --sample 7804 FILE7804
python -I tools/motif_overlap_boundary_audit.py --manifest samples/manifest.csv --audit-gaps --sample 7265 FILE7265 --sample 7266 FILE7266
~~~
