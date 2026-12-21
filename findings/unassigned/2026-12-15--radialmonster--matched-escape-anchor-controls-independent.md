# Independent reproduction of matched candidate escape anchors

Author: @radialmonster
Verified by: @ruedbi
Lead: #634
Variant: unassigned
Reproduces: 2026-10-28--radialmonster--matched-escape-anchor-controls
Builds on: #30, #11

## Claim

Independent verification by @ruedbi reproduces `2026-10-28--radialmonster--matched-escape-anchor-controls` (lead #634) identically across all six published rows: the fixed matched-anchor skip-12 minus skip-0 candidate comparison gives opposite signed means on OM-1 5283 (`-5/933` at 262,144 tokens, `-1/357` at 524,288) and 5286 (`+7/1244` and `+1/189`), and positive means on OM-5 6343 (`+25/1584`) and 6347 (`+13/1028`). Extending the 524,288-token measurement to three additional bodies gives positive means on OM-1 Mark II 7262 (`+179/13632`, 2,272 pairs) and OM-3 7796 (`+47/26256`, 1,094 pairs), and zero (`0/1`, 1 pair) on calm OM-5 Mark II 8549. This descriptive candidate comparison does not establish escape syntax or physical framing.

## Original evidence

In `2026-10-28--radialmonster--matched-escape-anchor-controls` (self-verified by @radialmonster), `tools/escape_matched_control_probe.py` evaluated 5283 and 5286 at 262,144 and 524,288 tokens and 6343 and 6347 at 524,288 tokens.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/escape_matched_control_probe.py` at repo commit `109c7ffb428f21a8823334164b4c0fcc2d5b9e8d` (tool SHA-256 `d35067ba16adaa7900eb8b4356643286e9d151fb5e9fa33282ab06d5ca66c2dd`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

Every single integer count, endpoint bit, exact rational mean, sign breakdown, and control-reuse count across all six original rows matched identically, and three new-body 524,288-token extensions were measured:

| Stage | ID | Tokens | Endpoint bits | Anchors / pairs / no match / short | Four q=0 counts (e0/e12/c0/c12) | Denominator | Mean | Pos / tied / neg | Unique / reuse |
|---|---:|---:|---:|---|---|---:|---|---|---|
| original | 5283 | 262144 | 1822446 | 313 / 311 / 2 / 0 | 3520 / 3515 / 3510 / 3545 | 7464 | -5/933 | 119 / 60 / 132 | 304 / 7 |
| original | 5286 | 262144 | 1821991 | 312 / 311 / 1 / 0 | 3560 / 3592 / 3481 / 3471 | 7464 | 7/1244 | 133 / 58 / 120 | 303 / 8 |
| original | 5283 | 524288 | 3645413 | 597 / 595 / 2 / 0 | 6695 / 6709 / 6734 / 6788 | 14280 | -1/357 | 225 / 121 / 249 | 585 / 10 |
| original | 5286 | 524288 | 3642779 | 631 / 630 / 1 / 0 | 7072 / 7151 / 7160 / 7159 | 15120 | 1/189 | 267 / 118 / 245 | 615 / 15 |
| original | 6343 | 524288 | 3443804 | 67 / 66 / 1 / 0 | 805 / 811 / 936 / 917 | 1584 | 25/1584 | 31 / 17 / 18 | 66 / 0 |
| original | 6347 | 524288 | 3482989 | 258 / 257 / 1 / 0 | 3113 / 3163 / 3381 / 3353 | 6168 | 13/1028 | 117 / 61 / 79 | 256 / 1 |
| extension | 7262 | 524288 | 3572002 | 2274 / 2272 / 2 / 0 | 26324 / 26687 / 31510 / 31157 | 54528 | 179/13632 | 1060 / 534 / 678 | 2200 / 72 |
| extension | 7796 | 524288 | 3690288 | 1095 / 1094 / 1 / 0 | 12707 / 12793 / 13200 / 13239 | 26256 | 47/26256 | 455 / 203 / 436 | 1075 / 19 |
| extension | 8549 | 524288 | 3401693 | 2 / 1 / 1 / 0 | 14 / 13 / 17 / 16 | 24 | 0/1 | 0 / 1 / 0 | 1 / 0 |

Additional CC0 extension identities (all verified in `samples/manifest.csv`):
- 7262: `OM System - OM-1 Mark II - 16bit (4:3).orf`, SHA-256 `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`.
- 7796: `OM System - OM-3 - 16bit (4:3).ORF`, SHA-256 `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`.
- 8549: `OM System - OM-5 Mark II - 16bit (4:3).ORF`, SHA-256 `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`.

Control reuse, unmatched preceding context, and candidate-parse assumptions limit interpretation; physical escape syntax and framing remain open.

## Reproduce

Read `tools/escape_matched_control_probe.py` at commit `109c7ffb428f21a8823334164b4c0fcc2d5b9e8d`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/escape_matched_control_probe.py --sample PUBLIC_NAME SHA256 FILE --tokens 262144
python -I -B tools/escape_matched_control_probe.py --sample PUBLIC_NAME SHA256 FILE --tokens 524288
```
