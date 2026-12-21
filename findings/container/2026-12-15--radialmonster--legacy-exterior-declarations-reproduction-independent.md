# Independent reproduction of legacy exterior declaration non-overlap

Author: @radialmonster
Verified by: @ruedbi
Lead: #984
Variant: container
Reproduces: 2026-11-25--radialmonster--legacy-exterior-declarations-reproduction
Builds on: #949, #964, #978, #982

## Claim

Independent verification by @ruedbi reproduces `2026-11-25--radialmonster--legacy-exterior-declarations-reproduction` (lead #984) identically across all three published files (E-1 1800 `[3826, 3862)`, E-300 2878 `[4078, 4114)`, E-500 3540 `[3982, 4018)`): each completes with `status = ok`, 3 reached outer IFDs, zero traversal issues, zero overlapping declarations, and `0/36` unique overlap bytes. Extending `audit()` to the matching 36-byte exterior spans on E-400 2151 (`[4138, 4174)`) and E-330 3624 (`[4102, 4138)`) yields the exact same result (`status = ok`, 3 reached IFDs, zero issues, zero overlapping declarations, `0/36` union overlap bytes).

## Original evidence

In `2026-11-25--radialmonster--legacy-exterior-declarations-reproduction` (self-verified by @radialmonster), `tools/legacy_exterior_declarations.py` audited the 36-byte spans between declared MakerNote end and absolute `0x2050` candidate end on 1800, 2878, and 3540 against bounded outer TIFF and Exif declarations without reading target bytes.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_legacy_exterior_declarations.py` (passed, exit 0) and `tools/legacy_exterior_declarations.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `94fb3dadda7ab6a32ec65ec1449d65b6de632efd6550eb962af008a23f5a3876`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

All three published files matched identically, and `audit()` extended cleanly to E-400 2151 and E-330 3624 (whose 36-byte exterior spans were derived in the independent #982 reproduction):

| Stage | Public identity | SHA-256 | Fixed half-open interval | Reached IFDs | Issues | Overlap declarations | Unique overlap bytes |
|---|---|---|---|---:|---|---:|---:|
| original | 1800 Olympus E-1 | `042286653fbae5b085bef4a4e626145385ea6e82e817f166b4904abcef64457c` | [3826, 3862) | 3 | none | 0 | 0/36 |
| original | 2878 Olympus E-300 | `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b` | [4078, 4114) | 3 | none | 0 | 0/36 |
| original | 3540 Olympus E-500 | `fa5a4759b2de2b573f59629ad1baf64ad04a85fb8fe1fb3cbf68e08a42fff4f0` | [3982, 4018) | 3 | none | 0 | 0/36 |
| extension | 2151 Olympus E-400 | `1354e0ac98ea90820227650031d8215637a2aaabd15de995c5a1e00b1986261b` | [4138, 4174) | 3 | none | 0 | 0/36 |
| extension | 3624 Olympus E-330 | `ba11eb970ab32e1e9cf3d0176041e4bd11c501d445720c0a344217e785ad65a6` | [4102, 4138) | 3 | none | 0 | 0/36 |

Private, MakerNote, GPS, and interoperability directories remain outside this audit's scope, and zero outer overlap does not establish byte ownership or official offset semantics.

## Reproduce

Read `tools/legacy_exterior_declarations.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_legacy_exterior_declarations.py
python -I -B tools/legacy_exterior_declarations.py --sample 1800 FILE1800 --sample 2878 FILE2878
python -I -B tools/legacy_exterior_declarations.py --extension --sample 3540 FILE3540
```

For the two additional legacy models, call `legacy_exterior_declarations.audit(data, target)` on hash-verified copies of 2151 with `(4138, 4174)` and 3624 with `(4102, 4138)`.
