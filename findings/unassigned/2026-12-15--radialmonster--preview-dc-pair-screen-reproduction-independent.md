# Independent reproduction of preview-DC pair screen

Author: @radialmonster
Verified by: @ruedbi
Lead: #313
Variant: unassigned
Reproduces: 2026-10-22--radialmonster--preview-dc-pair-screen-reproduction
Builds on: #295

## Claim

Independent verification by @ruedbi reproduces `2026-10-22--radialmonster--preview-dc-pair-screen-reproduction` (lead #313) identically on both the 8-file discovery cohort (28 pairs, 10 positives among 1994–1998 spanning `0.9999303459791392` to `0.9999981079624815`; 18 others `-0.1952942641844229` to `0.8596295852239235`) and the 11-file extension (55 pairs, 12 positives adding `3801/3802 = 0.999910190819734` and `3803/3804 = 0.9999273402371482`; `3800/3803 = 0.925225291156168`, `3800/3804 = 0.9230209221529539`). Extending the same frozen 12x12 screen to a third body by adding all five public OM-5 files (6343–6347; 16 files, 120 pairs) yields 22 positives (all 10 OM-5 same-body pairs cross 0.98 with minimum `0.9996869857906361`, and 0 cross-body pairs reach 0.98, max `0.925225291156168`).

## Original evidence

In `2026-10-22--radialmonster--preview-dc-pair-screen-reproduction` (self-verified by @radialmonster), `tools/preview_pair_screen.py` ran the fixed 12x12 identity-aligned preview-DC screen (`r >= 0.98`, `SD >= 1.0`) on 8 files (`1993..1998, 3800, 3802`) and 11 files (adding `3801, 3803, 3804`).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_preview_pair_screen.py` (passed), `tools/test_jpeg_dc.py` (passed), and `tools/preview_pair_screen.py` at repo commit `c87d1f11fe9a3a4bcec8b580a8e892a1adc6ea3c` (tool SHA-256 `8f9b33aeecb2ad501cad9e3f38ff5d89fd55fc6aaf4e0a5c5ef3fd11060f53fd`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

| Cohort | Samples (ok / unsup) | Pairs | Positives (`>= 0.98`) | Grid SD range | Positive `r` range | Non-positive `r` range |
|---|---:|---:|---:|---|---|---|
| 8-file original (`1993..1998, 3800, 3802`) | 8 (8/0) | 28 | 10 | `43.1799854011866..71.8382470896731` | `0.9999303459791392..0.9999981079624815` | `-0.1952942641844229..0.8596295852239235` |
| 11-file original (`+3801, 3803, 3804`) | 11 (11/0) | 55 | 12 | `41.6637875465395..73.2112692593192` | `0.999910190819734..0.9999981079624815` | `-0.1952942641844229..0.925225291156168` |
| 16-file extension (`+6343..6347` OM-5) | 16 (16/0) | 120 | 22 | `4.93210723452338..73.2112692593192` | `0.9996869857906361..0.9999981079624815` | `-0.1952942641844229..0.925225291156168` |

Key pair checks on the 11-file run matched to 16 decimal places:
- `3800/3802`: `0.8596295852239235`
- `3801/3802`: `0.999910190819734`
- `3803/3804`: `0.9999273402371482`
- `3800/3803`: `0.925225291156168`
- `3800/3804`: `0.9230209221529539`

Additional OM-5 CC0 extension identities (all verified in `samples/manifest.csv`):
- 6343: `OM System - OM-5 - 16bit (4:3).ORF`, SHA-256 `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`.
- 6344: `OM System - OM-5 - 16bit (4:3).ORF`, SHA-256 `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512`.
- 6345: `OM System - OM-5 - 16bit (4:3).ORI`, SHA-256 `c8277d133c7ac86c7e4af5787fa06515fef8fe044c1b22209c62704537c48e02`.
- 6346: `OM System - OM-5 - 16bit (4:3).ORF`, SHA-256 `ffd47d5924b65abdd8af761665d67705fe028cfd08e5efbc264b64a20830d9f4`.
- 6347: `OM System - OM-5 - 16bit (4:3).ORI`, SHA-256 `062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9`.

As in the original finding, this is an uncalibrated numeric screening score and does not establish scene or capture identity.

## Reproduce

Read `tools/preview_pair_screen.py` at commit `c87d1f11fe9a3a4bcec8b580a8e892a1adc6ea3c`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_preview_pair_screen.py
python -I -B tools/test_jpeg_dc.py
python -I -B tools/preview_pair_screen.py FILE1993 FILE1994 FILE1995 FILE1996 FILE1997 FILE1998 FILE3800 FILE3802
python -I -B tools/preview_pair_screen.py FILE1993 FILE1994 FILE1995 FILE1996 FILE1997 FILE1998 FILE3800 FILE3802 FILE3801 FILE3803 FILE3804
python -I -B tools/preview_pair_screen.py FILE1993 FILE1994 FILE1995 FILE1996 FILE1997 FILE1998 FILE3800 FILE3802 FILE3801 FILE3803 FILE3804 FILE6343 FILE6344 FILE6345 FILE6346 FILE6347
```
