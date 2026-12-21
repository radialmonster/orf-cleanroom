# Independent reproduction of suffix-table column profile and residual

Author: @radialmonster
Verified by: @ruedbi
Lead: #892
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--suffix-table-column-profile-and-residual
Builds on: #155, #880, 2026-11-20--radialmonster--frozen-suffix-table-highres-vertical-shifts

## Claim

Independent verification by @ruedbi reproduces `2026-11-20--radialmonster--suffix-table-column-profile-and-residual` (lead #892) identically across all five published files: on High Res 3801 the unshifted correlation (`+0.60330564`) comes from the across-row column profile (`+0.60493125`) while the residual contribution (`-0.00162561`) and residual correlation (`-0.02032365`) are negative; High Res 3803 (`+0.22356557`) and normal 3804 (`+0.08199220`) retain positive residual correlations above all four reprojected shuffles; OM-5 6344 (`-0.00928530`) and 6347 (`-0.01234864`) are negative. Extending the same decomposition to three additional CC0 files across two further bodies shows that normal E-M5 Mark III 3588 is mostly column-profile (`+0.21435533` of `+0.21782963`) yet retains positive residual `r = +0.02060062` above all four shuffles, High Res OM-5 Mark II 8552 splits nearly evenly (`+0.06965292` column, `+0.07329554` residual; residual `r = +0.15086891` above all four shuffles), and High Res E-M5 Mark III 3573 gives negative residual `r = -0.00367383`.

## Original evidence

In `2026-11-20--radialmonster--suffix-table-column-profile-and-residual` (self-verified by @radialmonster), `tools/suffix_profile_probe.py` decomposed the fixed 1995-trained table's nominal-grid preview correlation into signed column-profile and residual contributions and computed residual Pearson `r` plus four reprojected within-row shuffles (seed 20261021) on 3801, 3803, 6344 (discovery) and 3804, 6347 (verification).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_suffix_profile_probe.py` (2/2 tests passed) and `tools/suffix_profile_probe.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `f37da370ce21a9513edfe37507dd4e064fc92483f13f87818970c81513b83b6a`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

The fitted table SHA-256 matched bit for bit (`c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f`). All five published files reproduced every single column — unshifted `r`, column contribution, residual contribution, target/prediction column energy fractions, residual `r`, and all four reprojected shuffle values — identically to all eight displayed decimal places:

| Stage | File | Unshifted r | Column contrib | Residual contrib | Target / pred col energy frac | Residual r | Four shuffled residual r, in order |
|---|---|---:|---:|---:|---|---:|---|
| original | 3801 | +0.60330564 | +0.60493125 | -0.00162561 | 0.98391339 / 0.60229191 | -0.02032365 | -0.00069447, -0.01083664, -0.00069327, -0.00057234 |
| original | 3803 | +0.41497890 | +0.26636620 | +0.14861270 | 0.25113258 / 0.40993880 | +0.22356557 | +0.00705388, -0.01206758, -0.00198758, +0.01441031 |
| original | 6344 | -0.00844202 | -0.00095746 | -0.00748456 | 0.34524167 / 0.00766189 | -0.00928530 | -0.00640133, +0.00180064, -0.00863192, -0.00661918 |
| original | 3804 | +0.08036543 | +0.01270173 | +0.06766370 | 0.29662675 / 0.03176562 | +0.08199220 | +0.00281048, -0.00279246, -0.00077069, -0.00462698 |
| original | 6347 | -0.01020914 | +0.00064326 | -0.01085240 | 0.21433057 / 0.01695414 | -0.01234864 | +0.00088648, +0.00512461, -0.00492837, +0.01252428 |
| extension | 3588 | +0.21782963 | +0.21435533 | +0.00347430 | 0.96940632 / 0.07029942 | +0.02060062 | -0.00408687, -0.00318985, +0.00480623, -0.00151188 |
| extension | 3573 | -0.00356695 | -0.00203381 | -0.00153314 | 0.81859089 / 0.04001441 | -0.00367383 | +0.00890276, -0.00958694, +0.00739420, -0.02274573 |
| extension | 8552 | +0.14294846 | +0.06965292 | +0.07329554 | 0.74738002 / 0.06569661 | +0.15086891 | -0.00433200, +0.00504773, -0.00449796, +0.00489127 |

Additional CC0 extension identities (all verified in `samples/manifest.csv`):
- 3588: `Olympus - E-M5MarkIII - 16bit (4:3).ORF`, SHA-256 `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`.
- 3573: `Olympus - E-M5MarkIII - 16bit (4:3).ORF`, SHA-256 `391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e`.
- 8552: `OM System - OM-5MarkII - 16bit (4:3).ORF`, SHA-256 `4d79adadf1f736cdbd666bc5f750ee75235b365ecb5fa8dcbc6cd7ca461343ed`.

As noted in the original finding, the two contributions are signed and scene/geometry/preview dependent; physical alignment, sample values, and population transfer remain open.

## Reproduce

Read `tools/suffix_profile_probe.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, match local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_suffix_profile_probe.py
python -I -B tools/suffix_profile_probe.py --phase verification --train TRAIN1995 --sample 3801 FILE3801 --sample 3803 FILE3803 --sample 6344 FILE6344 --sample 3804 FILE3804 --sample 6347 FILE6347
```

For the three extensions, apply `suffix_profile_probe.decompose()` with the same frozen 1995-trained table and reprojected shuffles to 3588, 3573, and 8552.
