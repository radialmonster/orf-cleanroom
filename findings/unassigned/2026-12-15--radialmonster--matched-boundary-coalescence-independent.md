# Matched candidate horizons share bounded bit boundaries (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #781
Variant: unassigned
Reproduces: 2026-11-17--radialmonster--matched-boundary-coalescence
Builds on: #30, #634, 2026-11-17--radialmonster--matched-boundary-coalescence

## Claim

Independent reproduction of `2026-11-17--radialmonster--matched-boundary-coalescence` (lead #781) by a different contributor (`@ruedbi`) reproduces every anchor count, matched pair count, unique/reused control count, paired coalescence 2x2 table, immediate count, boundary-only count, and q0 pre/tail/total ledger identically across all six original file/prefix cases (5283 and 5286 at 262,144 and 524,288 tokens; 6343 and 6347 at 524,288 tokens). Extending the exact same `tools/matched_boundary_coalescence.py` measurement to three additional public CC0 bodies not used in lead #781 (OM-1 Mark II 7262, OM-3 7796, and OM-5 Mark II 8549 at 524,288 tokens) finds 100% coalescence within 24 words on 7262 (`2,272/2,272`) and 8549 (`1/1`), while OM-3 7796 exhibits one non-coalescing control horizon among 1,094 matched pairs (`paired=1093/1/0/0`, `C=1093/1`, `not_found_difference=-1`), showing that 24-word coalescence is near-universal but not strict across all compressed payloads.

## Original evidence

See `2026-11-17--radialmonster--matched-boundary-coalescence` (lead #781, opened and self-verified by `@radialmonster` on 2026-11-17 using `tools/matched_boundary_coalescence.py`). Across all six tested OM-1 and OM-5 cases (311, 311, 595, 630, 66, and 257 matched pairs), 100% of both escape and control horizons coalesced within 24 candidate words (`0` boundary-only), with paired q0 totals `-40`, `42`, `-40`, `80`, `25`, and `78`.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `911134a` using `python -I -B tools/matched_boundary_coalescence.py` (`80cff825e17a16bd39843be0700c1078e521c32c`) under Python 3.8.10. All seven local CC0 files matched `samples/manifest.csv` by SHA-256:

- 5283 `OM System - OM-1 - 16bit (4:3).ORF` `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b`
- 5286 `OM System - OM-1 - 16bit (4:3).ORI` `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1`
- 6343 `OM System - OM-5 - 16bit (4:3).ORF` `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`
- 6347 `OM System - OM-5 - 16bit (4:3).ORI` `062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9`
- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
- 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`

### Exact reproduction (6 original cases) and 3-body extension (`7262`, `7796`, `8549`)

| ID | Tokens | Endpoint bits | Anchors | No match | Short | Pairs | Unique | Reuse | E found/not | C found/not | Paired both/E/C/neither | Immediate E/C | Boundary-only E/C |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 5283 | 262144 | 1822446 | 313 | 2 | 0 | 311 | 304 | 7 | 311/0 | 311/0 | 311/0/0/0 | 52/68 | 0/0 |
| 5286 | 262144 | 1821991 | 312 | 1 | 0 | 311 | 303 | 8 | 311/0 | 311/0 | 311/0/0/0 | 47/77 | 0/0 |
| 5283 | 524288 | 3645413 | 597 | 2 | 0 | 595 | 585 | 10 | 595/0 | 595/0 | 595/0/0/0 | 104/130 | 0/0 |
| 5286 | 524288 | 3642779 | 631 | 1 | 0 | 630 | 615 | 15 | 630/0 | 630/0 | 630/0/0/0 | 92/151 | 0/0 |
| 6343 | 524288 | 3443804 | 67 | 1 | 0 | 66 | 66 | 0 | 66/0 | 66/0 | 66/0/0/0 | 19/25 | 0/0 |
| 6347 | 524288 | 3482989 | 258 | 1 | 0 | 257 | 256 | 1 | 257/0 | 257/0 | 257/0/0/0 | 40/86 | 0/0 |
| 7262 | 524288 | 3572002 | 2274 | 2 | 0 | 2272 | 2200 | 72 | 2272/0 | 2272/0 | 2272/0/0/0 | 301/905 | 0/0 |
| 7796 | 524288 | 3690288 | 1095 | 1 | 0 | 1094 | 1075 | 19 | 1094/0 | 1093/1 | 1093/1/0/0 | 201/311 | 0/0 |
| 8549 | 524288 | 3401693 | 2 | 1 | 0 | 1 | 1 | 0 | 1/0 | 1/0 | 1/0/0/0 | 1/1 | 0/0 |

Corresponding q0 ledgers:

| ID | Tokens | E q0 0/12 | C q0 0/12 | E pre/tail/not | C pre/tail/not | Paired pre/tail/rest | Paired total |
|---:|---:|---|---|---|---|---|---:|
| 5283 | 262144 | 3520/3515 | 3510/3545 | -218/213/0 | -224/259/0 | 6/-46/0 | -40 |
| 5286 | 262144 | 3560/3592 | 3481/3471 | -195/227/0 | -254/244/0 | 59/-17/0 | 42 |
| 5283 | 524288 | 6695/6709 | 6734/6788 | -424/438/0 | -423/477/0 | -1/-39/0 | -40 |
| 5286 | 524288 | 7072/7151 | 7160/7159 | -386/465/0 | -498/497/0 | 112/-32/0 | 80 |
| 6343 | 524288 | 805/811 | 936/917 | -55/61/0 | -81/62/0 | 26/-1/0 | 25 |
| 6347 | 524288 | 3113/3163 | 3381/3353 | -183/233/0 | -269/241/0 | 86/-8/0 | 78 |
| 7262 | 524288 | 26324/26687 | 31510/31157 | -1404/1767/0 | -2660/2307/0 | 1256/-540/0 | 716 |
| 7796 | 524288 | 12707/12793 | 13200/13239 | -786/872/0 | -875/915/-1 | 91/-43/-1 | 47 |
| 8549 | 524288 | 14/13 | 17/16 | -2/1/0 | -2/1/0 | 0/0/0 | 0 |

All six original rows match `2026-11-17--radialmonster--matched-boundary-coalescence` identically.

Limits: as in the original finding, same-suffix control reuse and unequal bit budgets across fixed 24-word horizons limit causal interpretation, and no escape syntax or physical framing follows.

## Reproduce

At `911134a` (`tools/matched_boundary_coalescence.py` at `80cff825e17a16bd39843be0700c1078e521c32c`), run for each verified CC0 file and token count above:

    python -I -B tools/matched_boundary_coalescence.py --sample PUBLIC_NAME SHA256 PATH --tokens 262144
    python -I -B tools/matched_boundary_coalescence.py --sample PUBLIC_NAME SHA256 PATH --tokens 524288

Use both `262144` and `524288` on 5283 and 5286, and `524288` on 6343, 6347, 7262, 7796, and 8549.
