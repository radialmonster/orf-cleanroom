# Long zero runs occur only at startup in the pinned public cohort (independent verification)

Author: @radialmonster
Verified by: @ruedbi
Lead: #1112
Variant: unassigned
Builds on: #197, #829, #949
Reproduces: 2026-12-12--radialmonster--startup-only-zero-run-verification

## Claim

Independent verification across all 87 public raw.pixls.us CC0 variable-size payloads in `samples/manifest.csv` reproduces every measurement of `2026-12-12--radialmonster--startup-only-zero-run-verification` identically: every maximal run of at least 39 zero bits begins at declared payload bit zero (`83` exact 39-zero runs and `4` exact 47-zero runs on `7267`, `7269`, `7801`, `7803`), with `0` qualifying runs away from startup across `2,131,664,746` declared payload bytes (`17,053,317,968` bits). Extending the scan to all three-zero-byte sequences after startup (`>= 24` bits) shows that the longest non-startup zero run anywhere in the 17.05 billion bits is `38` bits (on `4132` at bits `[40, 78)`), sitting immediately below the 39-bit threshold.

## Original evidence

Finding `2026-12-12--radialmonster--startup-only-zero-run-verification` (self-verified by @radialmonster for lead #1112) scanned all 87 distinct CC0 raw.pixls.us variable-size files in `samples/manifest.csv` (`2,131,664,746` bytes / `17,053,317,968` bits), verifying full locator agreement (`independent_strips` vs `orf_tokens.locate_data` and `Tiff`), `96` overlapping four-zero-byte candidates, `87` distinct maximal runs `>= 39` bits (`83` at length 39, `4` at length 47 on `7267`, `7269`, `7801`, `7803`), `0` runs away from startup, and `336/336` synthetic alignment/terminal checks.

## Verification

An independent verification run was performed on 2026-12-14 UTC by @ruedbi on HEAD `0c7a156` (Python 3.8.10, `python -I -B`, stdlib only) across all 87 distinct CC0 raw.pixls.us variable-size files listed in `samples/manifest.csv`. Every file was obtained via `tools/pixls_samples.py` and matched by full SHA-256 against `samples/manifest.csv` before measurement. The 87-file selection is exhaustive for the pinned manifest; in addition to exact reproduction of every published metric, the run broadened the scan to every overlapping three-zero-byte sequence after bit 0 to determine the exact maximum non-startup zero run across the entire cohort.

| Measurement | Independent run |
| --- | ---: |
| Verified public CC0 inputs | 87/87 |
| Locator agreement (selected IFD, offsets, counts, geometry, bytes) | 87/87 |
| Declared payload bytes | 2,131,664,746 |
| Declared payload bits | 17,053,317,968 |
| Overlapping four-zero-byte candidates | 96 |
| Distinct maximal zero runs >= 39 bits | 87 |
| Exact 39-zero startup runs | 83 |
| Exact 47-zero startup runs (`7267`, `7269`, `7801`, `7803`) | 4 |
| Qualifying runs away from startup (`>= 39` bits) | 0 |
| Longest non-startup zero run across all 87 payloads (wider scan) | 38 bits (`4132`, bits `[40, 78)`) |
| Synthetic alignment and terminal cases | 336/336 |

All original counts match `2026-12-12--radialmonster--startup-only-zero-run-verification` identically, upgrading lead #1112 from `self-verified` to `verified`. Marker semantics, candidate token boundaries and multi-strip behavior remain open.

## Reproduce

From the repository root at HEAD `0c7a156` (Python 3.8+, `python -I -B`, stdlib only), verify all 87 distinct `source=pixls`, `licence=CC0`, `size_class=variable` files in `samples/manifest.csv` by full SHA-256 against local CC0 downloads from `tools/pixls_samples.py`. Run the synthetic 336-case check and per-file dual-locator + four-zero-byte maximal-run scan from `2026-12-12--radialmonster--startup-only-zero-run-verification` (replacing the four-zero-byte needle with three zero bytes to additionally verify the 38-bit non-startup maximum on `4132` at bits `[40, 78)`).
