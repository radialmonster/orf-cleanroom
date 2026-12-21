# Paired candidate coalescence at common absolute bit cutoffs (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #860
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--paired-common-end-candidate-coalescence
Builds on: #30, #634, #781, 2026-11-20--radialmonster--paired-common-end-candidate-coalescence

## Claim

Independent reproduction of `2026-11-20--radialmonster--paired-common-end-candidate-coalescence` (lead #860) by a different contributor (`@ruedbi`) reproduces all six original file/prefix cases (5283 and 5286 at 262,144 and 524,288 tokens; 6343 and 6347 at 524,288 tokens) identically across all four common bit cutoffs (36, 60, 84, and 156 bits), including every joint 4-tuple, boundary-only count, and 156-bit q0/complete-word ratio. Extending the exact same `tools/equal_bit_coalescence.py` measurement to three additional public CC0 bodies not used in lead #860 (OM-1 Mark II 7262, OM-3 7796, and OM-5 Mark II 8549 at 524,288 tokens) confirms discordant pair outcomes and boundary-only hits at 36 bits (`411/246` on 7262, `146/114` on 7796), 100% shared-word coalescence at 156 bits on 7262 (`2272/0/0/0`) and 8549 (`1/0/0/0`), and one non-coalescing control pair at 156 bits on OM-3 7796 (`1093/1/0/0`, `0/0` boundary-only).

## Original evidence

See `2026-11-20--radialmonster--paired-common-end-candidate-coalescence` (lead #860, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/equal_bit_coalescence.py` at `80cff82`). At 36 bits, both sides met in `187/311` pairs on 5283 and `170/311` on 5286 (boundary-only `43/42` and `45/37`); at 156 bits, all six tested cases reached 100% both-meet with zero boundary-only pairs.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `d1a6c49` using `python -I -B tools/equal_bit_coalescence.py` (`80cff825e17a16bd39843be0700c1078e521c32c`) under Python 3.8.10. All seven local CC0 files matched `samples/manifest.csv` by SHA-256:

- 5283 `OM System - OM-1 - 16bit (4:3).ORF` `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b`
- 5286 `OM System - OM-1 - 16bit (4:3).ORI` `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1`
- 6343 `OM System - OM-5 - 16bit (4:3).ORF` `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`
- 6347 `OM System - OM-5 - 16bit (4:3).ORI` `062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9`
- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
- 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`

### Exact reproduction (`--phase verification`, 6 original cases) and 3-body extension

Each cutoff cell is `both / escape only / control only / neither`; boundary-only at 156 bits is `0/0` in all nine rows:

| ID | Prefix tokens | Endpoint bits | Pairs | 36 bits | 60 bits | 84 bits | 156 bits | Boundary-only 36 E/C |
|---:|---:|---:|---:|---|---|---|---|---|
| 5283 | 262144 | 1822446 | 311 | 187/60/50/14 | 278/16/17/0 | 307/4/0/0 | 311/0/0/0 | 43/42 |
| 5286 | 262144 | 1821991 | 311 | 170/55/65/21 | 273/12/26/0 | 301/5/5/0 | 311/0/0/0 | 45/37 |
| 5283 | 524288 | 3645413 | 595 | 349/116/95/35 | 530/32/33/0 | 580/7/8/0 | 595/0/0/0 | 77/79 |
| 5286 | 524288 | 3642779 | 630 | 351/120/124/35 | 565/25/39/1 | 617/7/6/0 | 630/0/0/0 | 95/81 |
| 6343 | 524288 | 3443804 | 66 | 40/13/9/4 | 58/5/3/0 | 64/2/0/0 | 66/0/0/0 | 7/6 |
| 6347 | 524288 | 3482989 | 257 | 155/32/56/14 | 231/7/18/1 | 247/3/7/0 | 257/0/0/0 | 36/34 |
| 7262 | 524288 | 3572002 | 2272 | 1498/286/409/79 | 2088/78/98/8 | 2239/18/14/1 | 2272/0/0/0 | 411/246 |
| 7796 | 524288 | 3690288 | 1094 | 609/205/207/73 | 962/64/64/4 | 1046/28/20/0 | 1093/1/0/0 | 146/114 |
| 8549 | 524288 | 3401693 | 1 | 1/0/0/0 | 1/0/0/0 | 1/0/0/0 | 1/0/0/0 | 0/0 |

Pooled 156-bit `q0 / complete-word` counts:

| ID | Prefix tokens | Escape at 0 | Escape at 12 | Control at 0 | Control at 12 |
|---:|---:|---:|---:|---:|---:|
| 5283 | 262144 | 3102/6540 | 2884/6053 | 3144/6601 | 2920/6076 |
| 5286 | 262144 | 3146/6583 | 2951/6095 | 3087/6584 | 2833/6066 |
| 5283 | 524288 | 5913/12560 | 5489/11602 | 6052/12649 | 5629/11652 |
| 5286 | 524288 | 6204/13229 | 5818/12240 | 6339/13327 | 5841/12282 |
| 6343 | 524288 | 736/1449 | 681/1341 | 897/1503 | 816/1385 |
| 6347 | 524288 | 2809/5603 | 2626/5183 | 3203/5768 | 2934/5308 |
| 7262 | 524288 | 22570/46983 | 21166/43691 | 29370/49639 | 26710/45600 |
| 7796 | 524288 | 11438/23510 | 10652/21761 | 11989/23714 | 11113/21862 |
| 8549 | 524288 | 13/22 | 11/20 | 17/24 | 15/22 |

All six original rows match `2026-11-20--radialmonster--paired-common-end-candidate-coalescence` identically.

Limits: as in the original finding, this is a finite diagnostic of the literal stateless candidate parser; controls may be reused and no escape syntax or physical framing follows.

## Reproduce

At `d1a6c49` (`tools/equal_bit_coalescence.py` at `80cff825e17a16bd39843be0700c1078e521c32c`), run the exact verification phase on the four original files:

    python -I -B tools/equal_bit_coalescence.py --phase verification --sample 5283 PATH5283 --sample 5286 PATH5286 --sample 6343 PATH6343 --sample 6347 PATH6347

For the three additional bodies (`7262`, `7796`, `8549`), call `equal_bit_coalescence.measure(payload, 524288)` on payloads located by `matched_boundary_coalescence.locate_snapshot(data)`.
