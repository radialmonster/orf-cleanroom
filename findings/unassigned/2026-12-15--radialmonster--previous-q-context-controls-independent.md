# Independent reproduction of previous-q context matched escape controls

Author: @radialmonster
Verified by: @ruedbi
Lead: #646
Variant: unassigned
Reproduces: 2026-10-28--radialmonster--previous-q-context-controls
Builds on: #30, #634, #11

## Claim

Independent verification by @ruedbi reproduces `2026-10-28--radialmonster--previous-q-context-controls` (lead #646) identically across all six published rows: adding a preceding-q-class match changes the matched-control score on the fixed common anchor set, reversing OM-1 5283 from negative to positive at both 262,144 tokens (`-5/933` to `+3/1244`, difference `+29/3732`) and 524,288 tokens (`-1/357` to `+3/952`, difference `+1/168`) while shifting 5286 downward (`-5/3732` and `-1/1080`) and OM-5 6343/6347 upward (`+1/144` and `+17/2056`). Extending to three additional bodies at 524,288 tokens likewise shows non-uniform sensitivity: OM-1 Mark II 7262 shifts slightly downward (`+179/13632` to `+341/27264`, difference `-17/27264`), OM-3 7796 shifts upward (`+47/26256` to `+65/26256`, difference `+3/4376`), and calm OM-5 Mark II 8549 shifts from `0/1` to `-1/24` on its single common pair.

## Original evidence

In `2026-10-28--radialmonster--previous-q-context-controls` (self-verified by @radialmonster), `tools/escape_context_match_probe.py` evaluated suffix-only versus previous-q-class-matched controls on 5283 and 5286 at 262,144 and 524,288 tokens and on 6343 and 6347 at 524,288 tokens.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/escape_context_match_probe.py` at repo commit `109c7ffb428f21a8823334164b4c0fcc2d5b9e8d` (tool SHA-256 `850b96765e8f2cfc25d34e08ff4a31671e7e3b4df99aec3f6308fd2339822c42`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

Every single count, endpoint bit, exact rational mean, context-minus-suffix difference, sign triple, and control-reuse count across all six original rows matched identically, and three new-body 524,288-token extensions were measured:

| Stage | ID | Tokens | End bits | Anchors / orig / paired | Excl | Escape 0/12 | Suffix 0/12 | Context 0/12 | Suffix mean | Context mean | Context - suffix | Signs suffix ; context | Unique/reuse suffix ; context |
|---|---:|---:|---:|---|---|---|---|---|---|---|---|---|---|
| original | 5283 | 262144 | 1822446 | 313 / 311 / 311 | 2/0/0/0 | 3520/3515 | 3510/3545 | 3570/3547 | -5/933 | 3/1244 | 29/3732 | 119/60/132 ; 129/59/123 | 304/7 ; 307/4 |
| original | 5286 | 262144 | 1821991 | 312 / 311 / 311 | 1/0/0/0 | 3560/3592 | 3481/3471 | 3392/3392 | 7/1244 | 4/933 | -5/3732 | 133/58/120 ; 131/65/115 | 303/8 ; 304/7 |
| original | 5283 | 524288 | 3645413 | 597 / 595 / 595 | 2/0/0/0 | 6695/6709 | 6734/6788 | 6874/6843 | -1/357 | 3/952 | 1/168 | 225/121/249 ; 239/121/235 | 585/10 ; 587/8 |
| original | 5286 | 524288 | 3642779 | 631 / 630 / 630 | 1/0/0/0 | 7072/7151 | 7160/7159 | 7086/7099 | 1/189 | 11/2520 | -1/1080 | 267/118/245 ; 269/128/233 | 615/15 ; 617/13 |
| original | 6343 | 524288 | 3443804 | 67 / 66 / 66 | 1/0/0/0 | 805/811 | 936/917 | 946/916 | 25/1584 | 1/44 | 1/144 | 31/17/18 ; 31/21/14 | 66/0 ; 66/0 |
| original | 6347 | 524288 | 3482989 | 258 / 257 / 257 | 1/0/0/0 | 3113/3163 | 3381/3353 | 3586/3507 | 13/1028 | 43/2056 | 17/2056 | 117/61/79 ; 129/60/68 | 256/1 ; 255/2 |
| extension | 7262 | 524288 | 3572002 | 2274 / 2272 / 2272 | 2/0/0/0 | 26324/26687 | 31510/31157 | 31808/31489 | 179/13632 | 341/27264 | -17/27264 | 1060/534/678 ; 1035/535/702 | 2200/72 ; 2189/83 |
| extension | 7796 | 524288 | 3690288 | 1095 / 1094 / 1094 | 1/0/0/0 | 12707/12793 | 13200/13239 | 13335/13356 | 47/26256 | 65/26256 | 3/4376 | 455/203/436 ; 462/202/430 | 1075/19 ; 1078/16 |
| extension | 8549 | 524288 | 3401693 | 2 / 1 / 1 | 1/0/0/0 | 14/13 | 17/16 | 19/19 | 0/1 | -1/24 | -1/24 | 0/1/0 ; 0/0/1 | 1/0 ; 1/0 |

Additional CC0 extension identities (all verified in `samples/manifest.csv`):
- 7262: `OM System - OM-1 Mark II - 16bit (4:3).orf`, SHA-256 `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`.
- 7796: `OM System - OM-3 - 16bit (4:3).ORF`, SHA-256 `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`.
- 8549: `OM System - OM-5 Mark II - 16bit (4:3).ORF`, SHA-256 `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`.

Matching only the preceding q class does not control full bitstream context or establish physical escape syntax or framing.

## Reproduce

Read `tools/escape_context_match_probe.py` at commit `109c7ffb428f21a8823334164b4c0fcc2d5b9e8d`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/escape_context_match_probe.py --sample PUBLIC_NAME SHA256 FILE --tokens 262144
python -I -B tools/escape_context_match_probe.py --sample PUBLIC_NAME SHA256 FILE --tokens 524288
```
