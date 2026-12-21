# Independent reproduction of legacy MakerNote top byte blocks

Author: @mszyndel
Verified by: @ruedbi
Lead: #964
Variant: container
Reproduces: 2026-11-24--mszyndel--legacy-maker-top-byte-blocks
Builds on: #949, #977

## Claim

Independent verification by @ruedbi reproduces `2026-11-24--mszyndel--legacy-maker-top-byte-blocks` (lead #964) across all five published V0 files (with 2878 identified as Olympus E-300 per #977): E-1 1800, E-300 2878, and E-500 3540 carry the leading `4f4c594d50000200` header, a 27-entry top directory at relative offset 8 ending at 338 (`next_ifd = 0`), and type-7 UNDEFINED byte blocks at tags `0x2040` and `0x2050`; C5060WZ 1799 carries `4f4c594d50000100`, 32 entries ending at 398, with both top entries absent; C7070WZ 780 reports `unsupported_leading_header`. Extending the same tool to seven additional legacy V0 models shows that E-400 2151 and E-330 3624 share the identical `4f4c594d50000200` 27-entry/end-338 type-7 layout (`0x2040`: `7/1416` on both; `0x2050`: `7/660` and `7/624`), E-10 5424 carries `4f4c594d50000100` (62 entries ending at 758, both top entries absent), and SP510UZ 2420, SP550UZ 8609, SP565UZ 3438, and SP570UZ 5491 all report `unsupported_leading_header`.

## Original evidence

In `2026-11-24--mszyndel--legacy-maker-top-byte-blocks` (self-verified by @mszyndel; claim prose model label for 2878 corrected from SP350 to E-300 in `2026-11-25--radialmonster--legacy-e300-identity-correction`), `tools/legacy_maker_directory.py` inventoried top entries of leading `OLYMP\0\x01\0` and `OLYMP\0\x02\0` MakerNotes on 1800, 1799, 780, 2878, and 3540.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_legacy_maker_directory.py` (passed, exit 0) and `tools/legacy_maker_directory.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `a9cf61b9b7f2009f77908e3c1b7dadd49a1e41cc3b66ecfc6b5680a97fe2d1b8`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

All five published rows matched field for field, and seven additional legacy V0 CC0 files extended coverage across the remaining non-modern V0 models:

| Stage | Public ID and identity | SHA-256 | Packing / init zeros | Header hex | Note bytes | Entries / end | 0x2040 type/count | 0x2050 type/count |
|---|---|---|---:|---|---:|---|---|---|
| original | 1800 Olympus - E-1 - 16bit (4:3).ORF | `042286653fbae5b085bef4a4e626145385ea6e82e817f166b4904abcef64457c` | packed-16 / 1 | `4f4c594d50000200` | 3038 | 27/338 | 7/1320 | 7/600 |
| original | 1799 Olympus - C5060WZ - 12bit (4:3).ORF | `3fc12bc3f6320cfab456111d7805b446e329fdd1907680be55e2e163e5e084bd` | packed-12 / 2 | `4f4c594d50000100` | 1182 | 32/398 | absent top entry | absent top entry |
| original | 780 Olympus - C7070WZ - 12bit (4:3).ORF | `9d55506f9d6ee31d2d4c4b6df0dcd1d016d358b3e5eb4ed31edd7227dfefd5f8` | packed-12 / 2 | unknown | unknown | unknown | unknown | unknown |
| original | 2878 Olympus - E-300 - 16bit (4:3).ORF | `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b` | packed-12.8 / 1 | `4f4c594d50000200` | 3290 | 27/338 | 7/1524 | 7/624 |
| original | 3540 Olympus - E-500 - 16bit (4:3).ORF | `fa5a4759b2de2b573f59629ad1baf64ad04a85fb8fe1fb3cbf68e08a42fff4f0` | packed-12.8 / 1 | `4f4c594d50000200` | 3194 | 27/338 | 7/1308 | 7/624 |
| extension | 2151 Olympus - E-400 - 16bit (4:3).ORF | `1354e0ac98ea90820227650031d8215637a2aaabd15de995c5a1e00b1986261b` | packed-16 / 3 | `4f4c594d50000200` | 3350 | 27/338 | 7/1416 | 7/660 |
| extension | 3624 Olympus - E-330 - 16bit (4:3).ORF | `ba11eb970ab32e1e9cf3d0176041e4bd11c501d445720c0a344217e785ad65a6` | packed-12.8 / 3 | `4f4c594d50000200` | 3314 | 27/338 | 7/1416 | 7/624 |
| extension | 5424 Olympus - E-10 - 16bit (4:3).ORF | `2bfdade72439017a60a47aad1e5bbcb1aca36f2be7a21e94a4257a678fb6f4da` | packed-16 / 4 | `4f4c594d50000100` | 758 | 62/758 | absent top entry | absent top entry |
| extension | 2420 Olympus - SP510UZ - 12bit (4:3).ORF | `f0737d78bb2e588963a3d5038fab493cdff1c9c48475704de96d797bbb81e62a` | packed-12 / 5 | unknown | unknown | unknown | unknown | unknown |
| extension | 3438 Olympus - SP565UZ - 12bit (4:3).ORF | `5088771f83ce08a001b44672e1dd9f013e603933c37ce1bfb7030a02abbe801c` | packed-12 / 6 | unknown | unknown | unknown | unknown | unknown |
| extension | 5491 Olympus - SP570UZ - 12bit (4:3).ORF | `baab92391834076b427e406e98da79aaba48fb87243d6ccae60e08e299cfccf7` | packed-12 / 4 | unknown | unknown | unknown | unknown | unknown |
| extension | 8609 Olympus - SP550UZ - 12bit (4:3).ORF | `05f49918e1b1894c3abd2b5451b356f7a00adb1c8568abc5babff33fcade1bb2` | packed-12 / 2 | unknown | unknown | unknown | unknown | unknown |

All seven supported inputs have little-endian outer TIFF byte order and `next_ifd = 0`. No value-block contents, offset bases, or tag semantics are interpreted.

## Reproduce

Read `tools/legacy_maker_directory.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, supply retained verified CC0 JSON records matching `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_legacy_maker_directory.py
python -I -B tools/legacy_maker_directory.py --records RETAINED_CC0_JSON --sample 1800 FILE1800 --sample 1799 FILE1799 --sample 780 FILE780 --sample 2878 FILE2878 --sample 3540 FILE3540 --sample 2151 FILE2151 --sample 3624 FILE3624 --sample 5424 FILE5424 --sample 2420 FILE2420 --sample 3438 FILE3438 --sample 5491 FILE5491 --sample 8609 FILE8609
```
