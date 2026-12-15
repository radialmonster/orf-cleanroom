# Independent reproduction of preview external-boundary audit

Author: @radialmonster
Verified by: @ruedbi
Lead: #928
Variant: container
Reproduces: 2026-11-21--radialmonster--preview-external-boundary
Builds on: #155, #907, #924, 2026-11-21--radialmonster--metadata-first-jpeg-cohort

## Claim

Independent verification by @ruedbi reproduces `2026-11-21--radialmonster--preview-external-boundary` (lead #928) bit for bit: the fixed MakerNote scalar interval starts beyond the declared MakerNote end on SH-2 792 (`+29592`), XZ-2 1432 (`+48948`), and XZ-10 2431 (`+48808`), while XZ-1 1759 is contained (`-1425920`). All four outer TIFF graph walks report zero positive, disabled, or orphan 513/514 declarations, and the selected raw strip from IFD0 (offset 8) is disjoint from the candidate interval on all four. Extending `measure()` to four additional Olympus CC0 files (TG-4 1135, TG-5 1723, TG-6 3210, E-M1 1051) shows every one is contained inside its MakerNote with zero outer 513/514 declarations and zero strip overlap.

## Original evidence

In `2026-11-21--radialmonster--preview-external-boundary` (self-verified by @radialmonster), `tools/preview_external_boundary.py` produced discovery JSON SHA-256 `0cdb46945456cde697b6404ae8df2cae902abbff5955eb0e155399eabea76130` (792, 1432, 1759) and verification JSON SHA-256 `4793473e1402dee6a9bd51ba1cf67ee1f9a718b78c457a84fc3887e66bdf3c32` (adding reserved 2431).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/preview_external_boundary.py` at repo commit `40b8896317538eeac2ae3f7607ea1abeb291ddb3` (tool SHA-256 `63cc3ce31989a49b89bf14fc874f43f881d5ee64736c0ab76dd961d2895e3c30`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

Both official JSON reports (LF line endings) matched the published digests bit for bit:
- Discovery JSON SHA-256: `0cdb46945456cde697b6404ae8df2cae902abbff5955eb0e155399eabea76130` (exact match).
- Verification JSON SHA-256: `4793473e1402dee6a9bd51ba1cf67ee1f9a718b78c457a84fc3887e66bdf3c32` (exact match).

The four original files and four additional Olympus CC0 extension files (`measure()`) gave:

| Stage | ID | Public catalogue name | SHA-256 | MakerNote interval | Scalar interval | Selected strip (IFD 8) | Start delta | End delta | Contained |
|---|---:|---|---|---|---|---|---:|---:|---|
| original | 792 | Olympus - SH-2 - 12bit (4:3).ORF | `6e6b9b7dd9ded7c4b364b83116c817ca2d6daac15f2e9ef7796159b08c3288a1` | [1862, 167016) | [196608, 1298786) | [1476608, 25544528) | +29592 | +1131770 | no |
| original | 1432 | Olympus - XZ-2 - 12bit (4:3).orf | `675fefe7c9e99281783b987889d723b5f46692f5c20e19fed5e422c7c6d2636b` | [1850, 147660) | [196608, 1248662) | [1476608, 19320944) | +48948 | +1101002 | no |
| original | 1759 | Olympus - XZ-1 - 16bit (4:3).orf | `3f5fb6f36ad4132323cab790e30b0bc10217aa7fb703518005a5800c908ba8a3` | [3172, 1478144) | [52224, 1162133) | [1478144, 10811567) | -1425920 | -316011 | yes |
| original | 2431 | Olympus - XZ-10 - 12bit (4:3).ORF | `a25383acad9b5bb0bb404715e0957f2eb80aa1aaad6c448a71025c03cfa631be` | [1850, 147800) | [196608, 1271490) | [1476608, 19344848) | +48808 | +1123690 | no |
| extension | 1135 | Olympus - TG-4 - 16bit (4:3).ORF | `a056d3fad56762d8a125806a0a4857341f115bc6303085b7297758be8d93b20a` | [3400, 1485312) | [52224, 1070004) | [1485312, 16995888) | -1433088 | -415308 | yes |
| extension | 1723 | Olympus - TG-5 - 16bit (4:3).ORF | `1fd6d09b8c93a9bb629e1871859c18a6763397301396844c34217330de094453` | [3092, 1497088) | [52224, 1059880) | [1497088, 12867562) | -1444864 | -437208 | yes |
| extension | 3210 | Olympus - TG-6 - 16bit (4:3).ORF | `edd6f928bc790c79852a17fce56718d26563c7a593894d22970ef0fdb86ba45f` | [3092, 1514496) | [52224, 979310) | [1514496, 13511228) | -1462272 | -535186 | yes |
| extension | 1051 | Olympus - E-M1 - 16bit (4:3).orf | `19ba17e778ae802d4039f0e88bb1cd68825780788b8058c479067e32b9a63eda` | [3572, 1491456) | [52224, 974610) | [1491456, 15410600) | -1439232 | -516846 | yes |

All eight files completed with `relation = no_positive_declaration`, zero disabled/orphan 513/514 tags, and zero overlap between the candidate scalar interval and the selected raw strip (`overlap_count = 0`). Alternative declaration scopes, official tag meanings, and physical preview-to-raw registration remain open.

## Reproduce

Read `tools/preview_external_boundary.py` at commit `40b8896317538eeac2ae3f7607ea1abeb291ddb3`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/preview_external_boundary.py --phase discovery --sample 792 FILE792 --sample 1432 FILE1432 --sample 1759 FILE1759 > disc928.json
python -I -B tools/preview_external_boundary.py --phase verification --frozen disc928.json --sample 792 FILE792 --sample 1432 FILE1432 --sample 1759 FILE1759 --sample 2431 FILE2431 > verif928.json
```

For the four extension controls, call `preview_external_boundary.measure(data)` on hash-verified copies of 1135, 1723, 3210, and 1051.
