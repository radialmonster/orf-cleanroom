# Independent reproduction of V0 declared geometry inventory

Author: @radialmonster
Verified by: @ruedbi
Lead: #933
Variant: container
Reproduces: 2026-11-21--radialmonster--v0-declared-geometry
Builds on: #75, #77, 2026-10-19--radialmonster--independent-v0-hash-agreement

## Claim

Independent verification by @ruedbi reproduces `2026-11-21--radialmonster--v0-declared-geometry` (lead #933) bit for bit across the complete 17-file V0 conformance cohort: all 17 files have their selected raw IFD at IFD0 (byte 8) matching `samples/conformance-V0.csv` geometry and packing (nine packed-12, five packed-12.8, three packed-16), SHORT/count-one Orientation equals 1 on 16 files and 6 on XZ-10 2431, DNGVersion (50706) is absent from IFD0 on all 17, and DefaultScale (50718), DefaultCropOrigin (50719), DefaultCropSize (50720), and ActiveArea (50829) are absent from the selected raw IFD on all 17.

## Original evidence

In `2026-11-21--radialmonster--v0-declared-geometry` (self-verified by @radialmonster), `tools/v0_declared_geometry.py` evaluated 14 discovery V0 files (`discovery` JSON SHA-256 `2fc2637dc7ac804bb415ac1c3758b0ab76539b1392dafab47c619a151d9a4a7f`) and added 3 reserved V0 files (2431, 2856, 5424; `verification` JSON SHA-256 `d0bb213d7eb648a55f40cd89d52956943704bb5c869026f6de793d1a8fd720b4`).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/v0_declared_geometry.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `069ceee106257c29eaf5468a357451c89a17d445d44f02647e0f54c8cd40a6e0`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 copies of all 17 files in `samples/conformance-V0.csv`.

The original lead already covers every single public CC0 V0 file in `samples/conformance-V0.csv` (17/17 files). Both official phase outputs (UTF-8 LF JSON) matched the published digests bit for bit:

- Discovery (14 files: 1800, 8609, 2151, 1799, 3438, 1432, 2878, 792, 780, 3624, 5491, 2420, 2977, 3540): SHA-256 `2fc2637dc7ac804bb415ac1c3758b0ab76539b1392dafab47c619a151d9a4a7f` (exact match).
- Verification (all 17 files, adding 2431, 2856, 5424): SHA-256 `d0bb213d7eb648a55f40cd89d52956943704bb5c869026f6de793d1a8fd720b4` (exact match).

All 17 files pass conformance geometry/packing checks with selected raw IFD at offset 8, Orientation 1 on 16 files and 6 on XZ-10 2431 (`a25383acad9b5bb0bb404715e0957f2eb80aa1aaad6c448a71025c03cfa631be`), and all five checked explicit DNG tags absent. Other crop declarations and physical raw-to-preview alignment remain open.

## Reproduce

Read `tools/v0_declared_geometry.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, match all 17 V0 CC0 files by SHA-256 against `samples/conformance-V0.csv` and `samples/manifest.csv`, and run:

```sh
python -I -B tools/v0_declared_geometry.py --phase discovery --sample 1800 FILE1800 --sample 8609 FILE8609 --sample 2151 FILE2151 --sample 1799 FILE1799 --sample 3438 FILE3438 --sample 1432 FILE1432 --sample 2878 FILE2878 --sample 792 FILE792 --sample 780 FILE780 --sample 3624 FILE3624 --sample 5491 FILE5491 --sample 2420 FILE2420 --sample 2977 FILE2977 --sample 3540 FILE3540 > disc933.json
python -I -B tools/v0_declared_geometry.py --phase verification --frozen disc933.json --sample 1800 FILE1800 --sample 8609 FILE8609 --sample 2151 FILE2151 --sample 1799 FILE1799 --sample 3438 FILE3438 --sample 1432 FILE1432 --sample 2878 FILE2878 --sample 792 FILE792 --sample 780 FILE780 --sample 3624 FILE3624 --sample 5491 FILE5491 --sample 2420 FILE2420 --sample 2977 FILE2977 --sample 3540 FILE3540 --sample 2431 FILE2431 --sample 2856 FILE2856 --sample 5424 FILE5424 > verif933.json
```
