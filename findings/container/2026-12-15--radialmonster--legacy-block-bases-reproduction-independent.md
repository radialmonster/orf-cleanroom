# Independent reproduction of legacy block offset bases

Author: @radialmonster
Verified by: @ruedbi
Lead: #982
Variant: container
Reproduces: 2026-11-25--radialmonster--legacy-block-bases-reproduction
Builds on: #949, #964, #978

## Claim

Independent verification by @ruedbi reproduces `2026-11-25--radialmonster--legacy-block-bases-reproduction` (lead #982) across all five published files: on E-1 1800, E-300 2878, and E-500 3540, both file-absolute and MakerNote-relative base candidates fail the common MakerNote containment requirement (`outside_envelope`), with the file-absolute `0x2050` candidate ending exactly 36 bytes beyond the declared MakerNote end on all three; C5060WZ 1799 is `unavailable` (`top_entry_absent`) and C7070WZ 780 is `unsupported_header`. Extending `measure()` to seven additional legacy V0 CC0 models reveals that both E-400 2151 and E-330 3624 exhibit the exact same `no_common_base` / `outside_envelope` result and the exact same 36-byte overshoot beyond their declared MakerNotes (`[4138, 4174)` and `[4102, 4138)`), E-10 5424 is `unavailable` (`top_entry_absent`), and SP510UZ 2420, SP550UZ 8609, SP565UZ 3438, and SP570UZ 5491 are `unsupported_header`.

## Original evidence

In `2026-11-25--radialmonster--legacy-block-bases-reproduction` (self-verified by @radialmonster), `tools/legacy_block_shape.py` tested file-absolute and MakerNote-relative bases for type-7 `0x2040` and `0x2050` entries on 1800, 2878, 1799, 780 (discovery) and 3540 (reserved).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_legacy_block_shape.py` (passed, exit 0) and `tools/legacy_block_shape.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `b3a88a2a3fd789d3b7bd2c29c809f4bd8974d9121c43c49cbf868715ea68400f`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

All five original files reproduced every interval, status, and reason identically, and `measure()` extended to seven additional legacy V0 files:

| Stage | Public ID and camera | SHA-256 | Declared MakerNote | Absolute 0x2040 and 0x2050 | MakerNote-relative 0x2040 and 0x2050 | Abs 0x2050 overshoot | Status |
|---|---|---|---|---|---|---:|---|
| original | 1800 Olympus E-1 | `042286653fbae5b085bef4a4e626145385ea6e82e817f166b4904abcef64457c` | [788, 3826) | [1936, 3256), [3262, 3862) | [2724, 4044), [4050, 4650) | +36 | `no_common_base` |
| original | 2878 Olympus E-300 | `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b` | [788, 4078) | [1960, 3484), [3490, 4114) | [2748, 4272), [4278, 4902) | +36 | `no_common_base` |
| original | 3540 Olympus E-500 | `fa5a4759b2de2b573f59629ad1baf64ad04a85fb8fe1fb3cbf68e08a42fff4f0` | [788, 3982) | [2080, 3388), [3394, 4018) | [2868, 4176), [4182, 4806) | +36 | `no_common_base` |
| extension | 2151 Olympus E-400 | `1354e0ac98ea90820227650031d8215637a2aaabd15de995c5a1e00b1986261b` | [788, 4138) | [2092, 3508), [3514, 4174) | [2880, 4296), [4302, 4962) | +36 | `no_common_base` |
| extension | 3624 Olympus E-330 | `ba11eb970ab32e1e9cf3d0176041e4bd11c501d445720c0a344217e785ad65a6` | [788, 4102) | [2092, 3508), [3514, 4138) | [2880, 4296), [4302, 4926) | +36 | `no_common_base` |

Controls and additional non-matching legacy models:
- Original 1799 (`3fc12bc3...`, MakerNote `[1222, 2404)`) and extension 5424 E-10 (`2bfdade7...`, MakerNote `[620, 1378)`): `status = ok`, `extent_comparison = unavailable` (`top_entry_absent`).
- Original 780 (`9d55506f...`) and extensions 2420 SP510UZ (`f0737d78...`), 3438 SP565UZ (`5088771f...`), 5491 SP570UZ (`baab9239...`), 8609 SP550UZ (`05f49918...`): `status = unsupported_header`.

No candidate qualified for the inner-directory check on any of the twelve files. Official offset base, ownership of the exterior 36-byte span, and inner block structure remain open.

## Reproduce

Read `tools/legacy_block_shape.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_legacy_block_shape.py
python -I -B tools/legacy_block_shape.py --sample 1800 FILE1800 --sample 2878 FILE2878 --sample 1799 FILE1799 --sample 780 FILE780
python -I -B tools/legacy_block_shape.py --cohort reserved --sample 3540 FILE3540
```

For the seven extensions, call `legacy_block_shape.measure(data)` on hash-verified copies of 2151, 3624, 5424, 2420, 3438, 5491, and 8609.
