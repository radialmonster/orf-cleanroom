# Independent reproduction of 6343 payload width correction

Author: @radialmonster
Verified by: @ruedbi
Lead: #684
Variant: unassigned
Reproduces: 2026-10-28--radialmonster--correct-6343-payload-width
Builds on: #671, #677, #681

## Claim

Independent verification by @ruedbi reproduces `2026-10-28--radialmonster--correct-6343-payload-width` (lead #684): `tools/orf_signature.py` confirms that the selected TIFF payload width is 5240 for OM-5 6343 (5240x3912, 17,772,487 bytes) and 5220 for OM-1 5283 (5220x3912, 20,003,129 bytes), matching controls 1993 (5240x3912, 15,760,125 bytes) and 1995 (5240x3912, 15,768,425 bytes), as well as extensions OM-5 High Res 6344 (8200x6132, 40,815,647 bytes) and OM-5 Mark II 8549 (5240x3912, 17,712,547 bytes).

## Original evidence

In `2026-10-28--radialmonster--correct-6343-payload-width` (self-verified by @radialmonster), `tools/orf_signature.py` corrected prose grouping 6343 with 5220-wide 5283 in two earlier nominal-offset findings, showing 6343 is 5240x3912 while 5283 is 5220x3912.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/orf_signature.py` (SHA-256 `1dab1d4b54b987bfa5458ea7f419fb3aee047107374ac9375edf5fe0a1af48cd`) at repo commit `4b86a5957f7dfce435dd6ba7b8292d7fd10dcc4b` under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

All four published rows reproduced identically, and two additional OM-5-family files (6344 and 8549) were measured:

| Stage | Public ID | Model | SHA-256 | Payload width | Payload height | Payload bytes | bpp |
|---|---:|---|---|---:|---:|---:|---:|
| original | 5283 | OM-1 | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | 5220 | 3912 | 20003129 | 7.836 |
| original | 6343 | OM-5 | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | 5240 | 3912 | 17772487 | 6.936 |
| original | 1993 | E-M1MarkII | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | 5240 | 3912 | 15760125 | 6.151 |
| original | 1995 | E-M1MarkII | `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f` | 5240 | 3912 | 15768425 | 6.154 |
| extension | 6344 | OM-5 | `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512` | 8200 | 6132 | 40815647 | 6.494 |
| extension | 8549 | OM-5MarkII | `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` | 5240 | 3912 | 17712547 | 6.913 |

All six files report `ORF-RO`, `bits_per_sample = 16`, `compression_tag = 1`, and `size_class = variable`. These selected TIFF IFD dimensions do not establish physical row framing.

## Reproduce

Read `tools/orf_signature.py` at commit `4b86a5957f7dfce435dd6ba7b8292d7fd10dcc4b`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/orf_signature.py FILE5283 FILE6343 FILE1993 FILE1995 FILE6344 FILE8549
```
