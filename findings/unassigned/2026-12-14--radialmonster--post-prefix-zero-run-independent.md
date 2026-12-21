# Post-prefix zero runs reproduce against matched controls (independent verification)

Author: @radialmonster
Verified by: @ruedbi
Lead: #1115
Variant: unassigned
Builds on: #197, 2026-12-12--radialmonster--startup-only-zero-run-verification, 2026-12-14--radialmonster--startup-only-zero-run-independent
Reproduces: 2026-12-12--radialmonster--post-prefix-zero-run-verification

## Claim

Independent verification across all 87 public raw.pixls.us CC0 variable-size payloads in `samples/manifest.csv` reproduces every measurement of `2026-12-12--radialmonster--post-prefix-zero-run-verification` identically: the 96-bit window immediately following the initial zero run and its terminating one (`z+1`) has a strictly longer maximum zero run than its exact-count shuffle (seed `20261021`) in `87/87` files, exceeds the same-width real control at bit `65,536` in `87/87` files, at bit `1,048,576` in `85/87` (exceptions `6946`, `7270`), at bit `2,097,152` in `86/87` (`7270`, with a 19-bit initial run preceded by a `1`), at bit `4,194,304` in `86/87` (`7270`), and at bit `8,388,608` in `87/87` (`431/435` deeper wins overall), while the 192-bit post-prefix window leaves the maximum zero run unchanged and beats its exact-count shuffle in `87/87` files, and all `87/87` post-prefix windows begin with at least 17 zeros. Extending the comparison to two further fixed 96-bit interior offsets across all 87 files yields `87/87` strict post-prefix wins at bit `262,144` and `85/87` at bit `16,777,216`.

## Original evidence

Finding `2026-12-12--radialmonster--post-prefix-zero-run-verification` (self-verified by @radialmonster for lead #1115) scanned all 87 distinct CC0 raw.pixls.us variable-size files in `samples/manifest.csv`, verifying dual-locator agreement (`independent_strips` vs `orf_tokens.locate_data` and `Tiff`), `336/336` synthetic regex comparisons, and exact post-prefix win counts (`87/87` shuffle-96, `87/87` bit 65536, `85/87` bit 1048576, `86/87` bit 2097152, `86/87` bit 4194304, `87/87` bit 8388608, `87/87` shuffle-192, `87/87` unchanged 192-bit max, `87/87` initial zeros >= 17, and `1/435` deeper windows beginning with >= 17 zeros on `7270` at bit `2,097,152`).

## Verification

An independent verification run was performed on 2026-12-14 UTC by @ruedbi on HEAD `d44c23f` (Python 3.8.10, `python -I -B`, stdlib only) across all 87 distinct CC0 raw.pixls.us variable-size files in `samples/manifest.csv`. Every file was obtained via `tools/pixls_samples.py` and matched by full SHA-256 against `samples/manifest.csv` before measurement. The 87-file cohort is exhaustive for the pinned manifest; in addition to exact reproduction of every published count, this run added two further 96-bit deeper interior control offsets (bit `262,144` and bit `16,777,216`, both in-bounds on all 87/87 files).

| Within-file comparison | Strict post-prefix wins (independent run) |
| --- | ---: |
| Exact-count shuffle of 96-bit post-prefix window (seed 20261021) | 87/87 |
| Real control at bit 65,536 | 87/87 |
| Real control at bit 1,048,576 (exceptions: `6946` 17 vs 23, `7270` 17 vs 19) | 85/87 |
| Real control at bit 2,097,152 (exception: `7270` 17 vs 19; initial zeros = 19, preceding bit = 1) | 86/87 |
| Real control at bit 4,194,304 (exception: `7270` 17 vs 20) | 86/87 |
| Real control at bit 8,388,608 | 87/87 |
| Exact-count shuffle of 192-bit post-prefix window (seed 20261021) | 87/87 |
| 192-bit post-prefix max zero run equals 96-bit max | 87/87 |
| Post-prefix window begins with >= 17 zeros | 87/87 |
| Deeper control (5 original offsets) begins with >= 17 zeros | 1/435 (`7270` at 2,097,152) |
| Added real control at bit 262,144 (wider check) | 87/87 |
| Added real control at bit 16,777,216 (wider check) | 85/87 |
| Synthetic zero-run checks vs regex | 336/336 |

All original measurements match `2026-12-12--radialmonster--post-prefix-zero-run-verification` identically, upgrading lead #1115 from `self-verified` to `verified`. Initialization-field semantics and the first coded sample remain open.

## Reproduce

From the repository root at HEAD `d44c23f` (Python 3.8+, `python -I -B`, stdlib only), verify all 87 distinct `source=pixls`, `licence=CC0`, `size_class=variable` files in `samples/manifest.csv` by full SHA-256 against local CC0 downloads from `tools/pixls_samples.py`. Run the 336-case synthetic check and the exact 87-file dual-locator + seeded shuffle (`20261021`) + fixed-offset window script from `2026-12-12--radialmonster--post-prefix-zero-run-verification`, and additionally compare the 96-bit post-prefix `max_zero` against 96-bit real windows at bits `262,144` and `16,777,216`.
