# Independent reproduction of legacy E-300 identity correction

Author: @radialmonster
Verified by: @ruedbi
Lead: #977
Variant: container
Reproduces: 2026-11-25--radialmonster--legacy-e300-identity-correction
Builds on: #964, #949

## Claim

Independent verification by @ruedbi reproduces `2026-11-25--radialmonster--legacy-e300-identity-correction` (lead #977): public raw.pixls.us file 2878 (`Olympus - E-300 - 16bit (4:3).ORF`, SHA-256 `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b`) declares TIFF Make `OLYMPUS IMAGING CORP.` and Model `E-300` (not SP350), payload 3360 by 2504 (`packed-12.8`, compression tag 1, offset 666112, 13461504 bytes), and all five #964 legacy MakerNote rows reproduce identically (with E-400 2151 and E-330 3624 also matching the same `4f4c594d50000200` 27-entry/end-338 type-7 layout).

## Original evidence

In `2026-11-25--radialmonster--legacy-e300-identity-correction` (self-verified by @radialmonster), `tools/orf_signature.py` and `tools/legacy_maker_directory.py` confirmed that 2878 is an Olympus E-300 (`packed-12.8`) and repeated all five #964 table rows (1800, 1799, 780, 2878, 3540).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/orf_signature.py`, `tools/test_legacy_maker_directory.py` (passed), and `tools/legacy_maker_directory.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (`tools/legacy_maker_directory.py` SHA-256 `a9cf61b9b7f2009f77908e3c1b7dadd49a1e41cc3b66ecfc6b5680a97fe2d1b8`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

1. `tools/orf_signature.py` on 2878 returned:
   - `sha256`: `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b`
   - `magic`: `ORF-RO`, `make`: `OLYMPUS IMAGING CORP.`, `model`: `E-300`
   - `payload_w x payload_h`: `3360 x 2504`, `bits_per_sample`: `16`, `compression_tag`: `1`, `payload_offset`: `666112`, `payload_bytes`: `13461504`, `bpp`: `12.800`, `size_class`: `packed-12.8`.
2. `tools/legacy_maker_directory.py` reproduced all five #964/#977 rows identically and extended cleanly to E-400 2151 (`1354e0ac98ea90820227650031d8215637a2aaabd15de995c5a1e00b1986261b`, `4f4c594d50000200`, 3350 bytes, 27/338, `0x2040` `7/1416`, `0x2050` `7/660`) and E-330 3624 (`ba11eb970ab32e1e9cf3d0176041e4bd11c501d445720c0a344217e785ad65a6`, `4f4c594d50000200`, 3314 bytes, 27/338, `0x2040` `7/1416`, `0x2050` `7/624`):

| Stage | Public ID and camera | SHA-256 | Packing / init zeros | Header hex | Note bytes | Entries / end | 0x2040 | 0x2050 |
|---|---|---|---:|---|---:|---|---|---|
| original | 1800 Olympus E-1 | `042286653fbae5b085bef4a4e626145385ea6e82e817f166b4904abcef64457c` | packed-16 / 1 | `4f4c594d50000200` | 3038 | 27/338 | 7/1320 | 7/600 |
| original | 1799 Olympus C5060WZ | `3fc12bc3f6320cfab456111d7805b446e329fdd1907680be55e2e163e5e084bd` | packed-12 / 2 | `4f4c594d50000100` | 1182 | 32/398 | absent | absent |
| original | 780 Olympus C7070WZ | `9d55506f9d6ee31d2d4c4b6df0dcd1d016d358b3e5eb4ed31edd7227dfefd5f8` | packed-12 / 2 | unknown | unknown | unknown | unknown | unknown |
| original | 2878 Olympus E-300 | `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b` | packed-12.8 / 1 | `4f4c594d50000200` | 3290 | 27/338 | 7/1524 | 7/624 |
| original | 3540 Olympus E-500 | `fa5a4759b2de2b573f59629ad1baf64ad04a85fb8fe1fb3cbf68e08a42fff4f0` | packed-12.8 / 1 | `4f4c594d50000200` | 3194 | 27/338 | 7/1308 | 7/624 |
| extension | 2151 Olympus E-400 | `1354e0ac98ea90820227650031d8215637a2aaabd15de995c5a1e00b1986261b` | packed-16 / 3 | `4f4c594d50000200` | 3350 | 27/338 | 7/1416 | 7/660 |
| extension | 3624 Olympus E-330 | `ba11eb970ab32e1e9cf3d0176041e4bd11c501d445720c0a344217e785ad65a6` | packed-12.8 / 3 | `4f4c594d50000200` | 3314 | 27/338 | 7/1416 | 7/624 |

Internal block semantics, offset bases, and physical geometry remain open.

## Reproduce

Read `tools/orf_signature.py` and `tools/legacy_maker_directory.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/orf_signature.py FILE2878
python -I -B tools/test_legacy_maker_directory.py
python -I -B tools/legacy_maker_directory.py --records RETAINED_CC0_JSON --sample 1800 FILE1800 --sample 1799 FILE1799 --sample 780 FILE780 --sample 2878 FILE2878 --sample 3540 FILE3540 --sample 2151 FILE2151 --sample 3624 FILE3624
```
