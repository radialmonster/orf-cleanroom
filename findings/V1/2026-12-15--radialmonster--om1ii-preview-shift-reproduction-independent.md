# Independent reproduction of OM-1 Mark II fixed preview alignment shift check

Author: @radialmonster
Verified by: @ruedbi
Lead: #980
Variant: V1
Reproduces: 2026-11-25--radialmonster--om1ii-preview-shift-reproduction
Builds on: #351, #368, 2026-10-26--radialmonster--normal-mode-luma-not-vertical-specific

## Claim

Independent verification by @ruedbi reproduces `2026-11-25--radialmonster--om1ii-preview-shift-reproduction` (lead #980) identically across all three published files: under the fixed nominal `b2+b4` top-band comparison (`300` rows, `window 63`, `20` shuffles, `seed 1`), zero vertical preview shift fails to achieve the highest correlation on control OM-1 5283 (`rank 16/23`, `r = +0.00762`, best `k = 7` at `+0.02195`), discovery OM-1 Mark II 7262 (`rank 13/23`, `r = -0.00344`, best `k = 5` at `+0.01740`), and reserved OM-1 Mark II 7264 (`rank 15/23`, `r = +0.01871`, best `k = 16` at `+0.04368`). Extending the identical command to three additional OM-1 Mark II and OM-3 CC0 files (High Res OM-1 Mark II 7263, normal OM-3 7796, and High Res OM-3 7797) likewise places zero shift below competing circular shifts on all three (`ranks 13/15`, `15/23`, and `6/15`).

## Original evidence

In `2026-11-25--radialmonster--om1ii-preview-shift-reproduction` (self-verified by @radialmonster), `tools/token_luma_probe.py --rows 300 --window 63 --perms 20 --seed 1 --map sum --shift-null` evaluated OM-1 5283, OM-1 Mark II 7262, and reserved OM-1 Mark II 7264.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/token_luma_probe.py` at repo commit `4b86a5957f7dfce435dd6ba7b8292d7fd10dcc4b` (tool SHA-256 `a8569ea2d604f4ba9cdcf4bcf6b655982a910dce57bd2687e68c9544ec9910e4`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

Every single published figure on 5283, 7262, and 7264 — zero-shift `r`, shuffle mean and SD, `z`, escape count, best nonzero `k` and `r`, zero-shift rank, and nonzero shift mean and SD — matched identically to all printed decimal places, and three additional OM-1 Mark II / OM-3 files were evaluated with the exact same CLI command:

| Stage | Public ID (model / geometry / used) | Zero-shift r | Shuffle mean ± SD | z | Escapes | Best nonzero k, r | Zero rank | Nonzero mean ± SD |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| original | 5283 (OM-1 5220x3912, 23x400) | +0.00762 | -0.00341 ± 0.02534 | +0.44 | 1922 | 7, +0.02195 | 16/23 | +0.01051 ± 0.00810 |
| original | 7262 (OM-1 Mark II 5220x3912, 23x400) | -0.00344 | +0.00104 ± 0.02252 | -0.20 | 5973 | 5, +0.01740 | 13/23 | -0.00462 ± 0.01166 |
| original | 7264 (OM-1 Mark II 5220x3912, 23x400) | +0.01871 | -0.00006 ± 0.01656 | +1.13 | 6325 | 16, +0.04368 | 15/23 | +0.02396 ± 0.01135 |
| extension | 7263 (OM-1 Mark II High Res 8180x6132, 15x400) | +0.00684 | +0.00820 ± 0.02042 | -0.07 | 890 | 14, +0.03551 | 13/15 | +0.01672 ± 0.01054 |
| extension | 7796 (OM-3 5220x3912, 23x400) | -0.01857 | -0.00405 ± 0.01592 | -0.91 | 3268 | 14, +0.00516 | 15/23 | -0.01571 ± 0.01149 |
| extension | 7797 (OM-3 High Res 8180x6132, 15x400) | +0.00187 | +0.00032 ± 0.02196 | +0.07 | 482 | 13, +0.02277 | 6/15 | -0.00148 ± 0.01542 |

Additional CC0 extension identities (all verified in `samples/manifest.csv`):
- 7263: `OM System - OM-1 Mark II - 16bit (4:3).orf`, SHA-256 `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba`.
- 7796: `OM System - OM-3 - 16bit (4:3).ORF`, SHA-256 `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`.
- 7797: `OM System - OM-3 - 16bit (4:3).ORF`, SHA-256 `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f`.

These descriptive candidate-grid circular shifts do not establish physical row registration, sensor values, or V1 membership.

## Reproduce

Read `tools/token_luma_probe.py` at commit `4b86a5957f7dfce435dd6ba7b8292d7fd10dcc4b`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run on 5283, 7262, 7264, 7263, 7796, and 7797:

```sh
python -I -B tools/token_luma_probe.py FILE --rows 300 --window 63 --perms 20 --seed 1 --map sum --shift-null
```
