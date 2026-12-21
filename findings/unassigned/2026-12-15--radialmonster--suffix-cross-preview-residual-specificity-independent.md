# Independent reproduction of suffix cross-preview residual specificity

Author: @radialmonster
Verified by: @ruedbi
Lead: #896
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--suffix-cross-preview-residual-specificity
Builds on: #155, 2026-11-20--radialmonster--suffix-table-column-profile-and-residual

## Claim

Independent verification by @ruedbi reproduces `2026-11-20--radialmonster--suffix-cross-preview-residual-specificity` (lead #896) identically across all nine cells and 36 reprojected shuffle controls of the 3x3 normal-mode E-M1 Mark III matrix (3800, 3804, 3802): 3800 and 3804 beat their four same-file shuffles on the diagonal yet each scores higher against another preview (margins `-0.01190200` and `-0.00432266`), while 3802 has a negative diagonal (`-0.03128048`, margin `-0.02247324`), so 0/3 sources pass cross-preview own-specificity. Extending the matrix to 4x4 by adding normal-mode E-M5 Mark III 3588 (same 5240x3912 raw / 3200x2400 preview / 46x400 DC grid) leaves all three E-M1 Mark III margins unchanged and yields one positive unique diagonal on 3588 (`+0.02060062` vs best competitor `+0.00884349`, margin `+0.01175713`).

## Original evidence

In `2026-11-20--radialmonster--suffix-cross-preview-residual-specificity` (self-verified by @radialmonster), `tools/suffix_cross_preview_probe.py` applied the frozen 1995-trained table (`table_sha256` `c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f`) over 600 nominal rows and 46x400 column-demeaned DC residuals across 3800, 3804, and 3802 (plus four seeded within-row shuffles per cell, seed 20261021).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/suffix_cross_preview_probe.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `896377c0ca23af706e22138e8cfe4ea9d5b2082e2227e9458ba391920af7665f`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

The fitted table SHA-256 matched bit for bit (`c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f`). Every single one of the 9 real cells and 36 reprojected shuffle cells of the 3x3 verification matrix matched the published table to all eight displayed decimal places:

| Source | Preview | Residual r | Four shuffled residual r, in order |
|---|---|---:|---|
| 3800 | 3800 | +0.01478223 | -0.00045416, +0.00031830, -0.00226183, +0.00156390 |
| 3800 | 3804 | +0.02668423 | +0.00184859, +0.00310174, +0.00051786, +0.00084682 |
| 3800 | 3802 | -0.04180493 | +0.00086642, +0.00169058, -0.00004241, +0.00081866 |
| 3804 | 3800 | +0.01321844 | +0.00222395, -0.00025609, -0.00239181, -0.00192150 |
| 3804 | 3804 | +0.08199220 | +0.00281048, -0.00279246, -0.00077069, -0.00462698 |
| 3804 | 3802 | +0.08631487 | +0.00174309, -0.00160081, +0.00224919, +0.00061113 |
| 3802 | 3800 | -0.01274990 | -0.00000162, -0.00134309, -0.00285248, -0.00059704 |
| 3802 | 3804 | -0.00880724 | -0.00464291, -0.00139729, -0.00047456, -0.00270231 |
| 3802 | 3802 | -0.03128048 | +0.00173285, -0.00155694, -0.00173318, -0.00030374 |

Extending the matrix to 4x4 with normal-mode E-M5 Mark III 3588 (`Olympus - E-M5MarkIII - 16bit (4:3).ORF`, SHA-256 `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`, 5240x3912, 46x400 DC grid):

| Source | -> 3800 | -> 3804 | -> 3802 | -> 3588 | Own margin | Unique own max |
|---|---:|---:|---:|---:|---:|---|
| 3800 | +0.01478223 | +0.02668423 | -0.04180493 | +0.00181725 | -0.01190200 | no |
| 3804 | +0.01321844 | +0.08199220 | +0.08631487 | -0.03958393 | -0.00432266 | no |
| 3802 | -0.01274990 | -0.00880724 | -0.03128048 | -0.03448806 | -0.02247324 | no |
| 3588 | +0.00858124 | +0.00884349 | +0.00404501 | +0.02060062 | +0.01175713 | yes |

Adding 3588 leaves the three E-M1 Mark III specificity outcomes negative and demonstrates that diagonal specificity varies across captures and scenes rather than holding uniformly. Physical registration and held-out scene/body/mode transfer remain open.

## Reproduce

Read `tools/suffix_cross_preview_probe.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, match local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/suffix_cross_preview_probe.py --phase verification --train TRAIN1995 --sample 3800 FILE3800 --sample 3804 FILE3804 --sample 3802 FILE3802
```

For the 4x4 extension, evaluate the four-file residual matrix including 3588 using `suffix_cross_preview_probe` with the same frozen 1995-trained table.
