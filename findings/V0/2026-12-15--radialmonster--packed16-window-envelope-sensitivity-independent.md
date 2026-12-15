# Independent reproduction of packed-16 nested window envelope sensitivity

Author: @radialmonster
Verified by: @ruedbi
Lead: #872
Variant: V0
Reproduces: 2026-11-20--radialmonster--packed16-window-envelope-sensitivity
Builds on: #301, #310, #325, #797, 2026-10-26--radialmonster--packed16-toy-envelope-reproduction

## Claim

Independent verification by @ruedbi reproduces `2026-11-20--radialmonster--packed16-window-envelope-sensitivity` (lead #872) identically across all three public CC0 packed-16 files (E-1 1800, E-400 2151, E-10 5424) and all four nested window scales (32x24, 64x48, 128x96, and 256x192): under fixed 32x24 limits (`lag2_mean_abs = 33.37921348314607`), identity acceptance drops 7/9 -> 7/9 -> 6/9 -> 5/9 while nonidentity acceptance stays 16/36 -> 17/36 -> 13/36 -> 12/36; under size-specific refitted limits (`lag2_mean_abs = 16.84399638633377` at 256x192), 32x24 through 128x96 match fixed counts identically and 256x192 accepts 3/9 identities and 6/36 nonidentities.

## Original evidence

In `2026-11-20--radialmonster--packed16-window-envelope-sensitivity` (self-verified by @radialmonster), `tools/v0_window_envelope_probe.py` evaluated center-column top/middle/bottom windows across scales 1, 2, 4 (discovery) and 8 (verification) on the complete three-file CC0 packed-16 cohort (1800, 2151, 5424).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_v0_window_envelope_probe.py` (passed, exit 0) and `tools/v0_window_envelope_probe.py --phase verification` at repo commit `2ace92d2c6a39f56347441e40919754b2d8bc543` (tool SHA-256 `53fe6bdb3c29f31c7d532c9452cc34aab63c8a5210468df8c94111352c1db243`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 copies of all three public packed-16 files in `samples/manifest.csv`:
- 1800: `Olympus - E-1 - 16bit (4:3).ORF`, SHA-256 `042286653fbae5b085bef4a4e626145385ea6e82e817f166b4904abcef64457c`
- 2151: `Olympus - E-400 - 16bit (4:3).ORF`, SHA-256 `1354e0ac98ea90820227650031d8215637a2aaabd15de995c5a1e00b1986261b`
- 5424: `Olympus - E-10 - 16bit (4:3).ORF`, SHA-256 `2bfdade72439017a60a47aad1e5bbcb1aca36f2be7a21e94a4257a678fb6f4da`

The original lead already uses every public CC0 packed-16 file in `samples/manifest.csv` (3/3 files, 9/9 windows across all four scales 32x24..256x192). Both envelope lag2 thresholds matched to full IEEE-754 precision (`33.37921348314607` fixed; `16.84399638633377` refitted at scale 8), and every single mapping acceptance cell matched identically:

| Scale (size) | Rule | Identity / 9 | Complement / 9 | XOR high / 9 | Affine perm / 9 | Offset / 9 | Nonidentity / 36 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 (32x24) | fixed | 7 | 7 | 7 | 2 | 0 | 16 |
| 1 (32x24) | refitted | 7 | 7 | 7 | 2 | 0 | 16 |
| 2 (64x48) | fixed | 7 | 7 | 7 | 3 | 0 | 17 |
| 2 (64x48) | refitted | 7 | 7 | 7 | 3 | 0 | 17 |
| 4 (128x96) | fixed | 6 | 6 | 5 | 2 | 0 | 13 |
| 4 (128x96) | refitted | 6 | 6 | 5 | 2 | 0 | 13 |
| 8 (256x192) | fixed | 5 | 5 | 5 | 2 | 0 | 12 |
| 8 (256x192) | refitted | 3 | 3 | 3 | 0 | 0 | 6 |

As in the original finding, these labels describe constructed synthetic-envelope controls on overlapping windows of three captures and do not establish physical mapping, black level, CFA, or held-out transport.

## Reproduce

Read `tools/v0_window_envelope_probe.py` at commit `2ace92d2c6a39f56347441e40919754b2d8bc543`, verify the three CC0 packed-16 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_v0_window_envelope_probe.py
python -I -B tools/v0_window_envelope_probe.py --phase verification --sample 1800 E1_FILE --sample 2151 E400_FILE --sample 5424 E10_FILE
```
