# Independent reproduction of frozen suffix-table High Res vertical shifts

Author: @radialmonster
Verified by: @ruedbi
Lead: #880
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--frozen-suffix-table-highres-vertical-shifts
Builds on: #155, #803, #840, #876, 2026-11-20--radialmonster--frozen-suffix-table-cross-body-transfer

## Claim

Independent verification by @ruedbi reproduces `2026-11-20--radialmonster--frozen-suffix-table-highres-vertical-shifts` (lead #880) across all seven published files: using the fixed 1995-trained suffix table (`table_sha256` `c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f`), High Res E-M1 Mark III 3803 beats all four within-row shuffles (`r(0) = +0.41497890`) and ranks 1/23 vertically (`best nonzero = +0.36291063`, margin `+0.05206827`), known positive High Res 3801 scores `+0.60330564` yet fails vertical specificity (`rank 24/29`, `best nonzero = +0.60699202` at `k = 10`), and 3800, 6343, 6344, 6346, and 3802 fail both criteria. Extending the identical protocol to three additional High Res files across two further bodies yields two more positive unique-zero vertical peaks on OM-5 Mark II High Res 8552 (`r(0) = +0.14294846`, `rank 1/29`, `best nonzero = +0.13985144`) and 8553 (`r(0) = +0.33693738`, `rank 1/23`, `best nonzero = +0.33565366`), while E-M5 Mark III High Res 3573 fails both criteria (`r(0) = -0.00356695`, `rank 16/23`).

## Original evidence

In `2026-11-20--radialmonster--frozen-suffix-table-highres-vertical-shifts` (self-verified by @radialmonster), `tools/suffix_table_highres_probe.py` scored the fixed 1995-fitted table across 600 candidate rows against quantized first-component preview DC at all cyclic vertical shifts (`tolerance = 1e-12`) and four within-row shuffles on 3801, 3800, 6343, 6344, 3803 (discovery) plus 6346 and 3802 (verification).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_suffix_table_highres_probe.py` (2/2 tests passed) and `tools/suffix_table_highres_probe.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `727d1c683ffdb485faf3cf67ab58b126d8c836e3991a2e9b3bc97cefccdcc649`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

The fitted table SHA-256 matched bit for bit (`c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f`). Every single one of the seven original targets reproduced `r(0)`, shuffle range, vertical rank, `best nonzero r`, `best shift`, and both boolean criteria identically to all eight displayed decimal places:

| Stage | Target (model / geometry) | Zero-shift r | Four shuffle r range | Above all 4 | Zero rank | Best nonzero r | Unique zero max |
|---|---|---:|---:|---|---:|---:|---|
| original | 3801 (E-M1MarkIII High Res 8200x6132) | +0.60330564 | -0.01156816 to +0.00095467 | yes | 24/29 | +0.60699202 | no |
| original | 3800 (E-M1MarkIII normal 5240x3912) | -0.00335946 | -0.00134604 to +0.00177945 | no | 17/46 | +0.03124874 | no |
| original | 6343 (OM-5 normal 5240x3912) | -0.00848141 | -0.00353132 to -0.00069597 | no | 46/46 | +0.01607741 | no |
| original | 6344 (OM-5 High Res 8200x6132) | -0.00844202 | -0.00714387 to +0.00560824 | no | 26/29 | +0.00975237 | no |
| original | 3803 (E-M1MarkIII High Res 10400x7792) | +0.41497890 | -0.00509216 to +0.01463996 | yes | 1/23 | +0.36291063 | yes |
| original | 6346 (OM-5 High Res 10400x7792) | -0.00483072 | -0.00841694 to +0.02138506 | no | 17/23 | +0.00416335 | no |
| original | 3802 (E-M1MarkIII normal 5240x3912) | -0.04764431 | -0.00197316 to +0.00109549 | no | 44/46 | -0.00395829 | no |
| extension | 3573 (E-M5MarkIII High Res 10400x7792) | -0.00356695 | -0.01058568 to +0.00996729 | no | 16/23 | +0.00474768 | no |
| extension | 8552 (OM-5MarkII High Res 8200x6132) | +0.14294846 | -0.00842379 to +0.00219626 | yes | 1/29 | +0.13985144 | yes |
| extension | 8553 (OM-5MarkII High Res 10400x7792) | +0.33693738 | -0.01646920 to +0.00738348 | yes | 1/23 | +0.33565366 | yes |

Additional CC0 extension identities (all verified in `samples/manifest.csv`):
- 3573: `Olympus - E-M5MarkIII - 16bit (4:3).ORF`, SHA-256 `391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e`.
- 8552: `OM System - OM-5MarkII - 16bit (4:3).ORF`, SHA-256 `4d79adadf1f736cdbd666bc5f750ee75235b365ecb5fa8dcbc6cd7ca461343ed`.
- 8553: `OM System - OM-5MarkII - 16bit (4:3).ORF`, SHA-256 `6c34d583e2c98840828fa500e54e47f270f138dfc697a9a7cd084575305d3c9f`.

As in the original finding, these are descriptive nominal-grid correlations with circular wrapping and do not establish physical registration, group transfer, variant assignment, assembled pixel values, or a codec.

## Reproduce

Read `tools/suffix_table_highres_probe.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, match local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_suffix_table_highres_probe.py
python -I -B tools/suffix_table_highres_probe.py --phase verification --train TRAIN1995 --sample 3801 FILE3801 --sample 3800 FILE3800 --sample 6343 FILE6343 --sample 6344 FILE6344 --sample 3803 FILE3803 --sample 6346 FILE6346 --sample 3802 FILE3802
```

For the three High Res extensions, evaluate `3573`, `8552`, and `8553` with the same frozen 1995-trained table and `suffix_table_shift_probe.shift_scores(..., axis='vertical')`.
