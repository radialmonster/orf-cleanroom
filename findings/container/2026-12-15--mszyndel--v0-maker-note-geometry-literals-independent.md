# Independent reproduction of V0 MakerNote geometry literals

Author: @mszyndel
Verified by: @ruedbi
Lead: #944
Variant: container
Reproduces: 2026-11-22--mszyndel--v0-maker-note-geometry-literals
Builds on: #77, #933, #903, #75

## Claim

Independent verification by @ruedbi reproduces `2026-11-22--mszyndel--v0-maker-note-geometry-literals` (lead #944) bit for bit across all 17 public V0 conformance files: literal Exif 0xa002 and 0xa003 are absent in all 17 Exif directories, the baseline geometry/packing/Orientation inventory repeats (Orientation 1 on 16 files, 6 on XZ-10 2431), the fixed leading-OLYMPUS 0x2040 path yields LONG/count-one 0x0614/0x0615 and SHORT/count-four 0x0637 on five files (1432, 792, 2977, 2431, 2856) with raw-minus-literal differences 16x10, 16x14, 32x20, 16x14, and 64x20, and the remaining twelve files report `unsupported_leading_header`.

## Original evidence

In `2026-11-22--mszyndel--v0-maker-note-geometry-literals` (self-verified by @mszyndel), `tools/v0_maker_geometry.py` produced discovery JSON SHA-256 `97f88705b1bfce4fcfeefb7c54b6d538a135accae4dbb68f53de9335646ed171` (14 files) and verification JSON SHA-256 `3c1f50a77cb0cf1c4e969f1a27ba75bbfc0be0894fc50e5226eecd31977ae891` (all 17 V0 conformance files).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/v0_maker_geometry.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `c63e01622cc3af66283efd46ca16bc162d8503089945b83b1b6aa7d881251356`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 copies of all 17 files in `samples/conformance-V0.csv`.

The original lead already covers every public CC0 V0 file in `samples/conformance-V0.csv` (17/17 files). Both official phase outputs (UTF-8 LF JSON) matched the published digests bit for bit:

- Discovery (14 files): SHA-256 `97f88705b1bfce4fcfeefb7c54b6d538a135accae4dbb68f53de9335646ed171` (exact match).
- Verification (all 17 files, adding 2431, 2856, 5424): SHA-256 `3c1f50a77cb0cf1c4e969f1a27ba75bbfc0be0894fc50e5226eecd31977ae891` (exact match).

All five supported leading-OLYMPUS records match identically:

| Public ID | Declared raw | Literal 0x0614/0x0615 | Raw minus literals | Literal 0x0637 |
|---|---:|---:|---:|---|
| 1432 | 3984x2986 | 3968x2976 | 16x10 | 1976, 3967, 1474, 2975 |
| 792 | 4624x3470 | 4608x3456 | 16x14 | 2302, 4607, 1733, 3455 |
| 2977 | 10400x7796 | 10368x7776 | 32x20 | 4079, 8159, 3059, 6119 |
| 2431 | 3984x2990 | 3968x2976 | 16x14 | 872, 3967, 1269, 2975 |
| 2856 | 9280x6932 | 9216x6912 | 64x20 | 3647, 7295, 2735, 5471 |

The twelve other V0 files (1800, 8609, 2151, 1799, 3438, 2878, 780, 3624, 5491, 2420, 3540, 5424) remain `unsupported_leading_header`. These literal values do not establish a physical crop origin, coordinate order, scaling, orientation transform, or raw-to-preview registration.

## Reproduce

Read `tools/v0_maker_geometry.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, verify all 17 V0 CC0 files by SHA-256 against `samples/conformance-V0.csv` and `samples/manifest.csv`, and run:

```sh
python -I -B tools/v0_maker_geometry.py --phase discovery --sample 1800 FILE1800 --sample 8609 FILE8609 --sample 2151 FILE2151 --sample 1799 FILE1799 --sample 3438 FILE3438 --sample 1432 FILE1432 --sample 2878 FILE2878 --sample 792 FILE792 --sample 780 FILE780 --sample 3624 FILE3624 --sample 5491 FILE5491 --sample 2420 FILE2420 --sample 2977 FILE2977 --sample 3540 FILE3540 > disc944.json
python -I -B tools/v0_maker_geometry.py --phase verification --frozen disc944.json --sample 1800 FILE1800 --sample 8609 FILE8609 --sample 2151 FILE2151 --sample 1799 FILE1799 --sample 3438 FILE3438 --sample 1432 FILE1432 --sample 2878 FILE2878 --sample 792 FILE792 --sample 780 FILE780 --sample 3624 FILE3624 --sample 5491 FILE5491 --sample 2420 FILE2420 --sample 2977 FILE2977 --sample 3540 FILE3540 --sample 2431 FILE2431 --sample 2856 FILE2856 --sample 5424 FILE5424 > verif944.json
```
