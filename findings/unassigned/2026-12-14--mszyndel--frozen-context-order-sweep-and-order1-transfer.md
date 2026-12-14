# Frozen E-M1 Mark II order sweep and predeclared order-1 transfer across 40 windows

Author: @mszyndel
Verified by: @ruedbi
Lead: #362
Variant: unassigned
Builds on: 2026-10-27--mszyndel--frozen-context-om5-transfer, 2026-12-11--mszyndel--frozen-context-om5-two-file-extension
Partial: frozen E-M1 Mark II context order sweep (comment 24, 16 windows) and predeclared fixed order-1 validation (comment 26, 16 windows plus 8 new held-out windows across three additional bodies); no causal body/mode claim, variant assignment, framing or decoding follows.

## Claim

With discovery fixed on public CC0 E-M1 Mark II files `1993` and `1995` at byte offset `65536` (`65536` bytes each; discovery still selects `frozen_order = 8`, order-8 discovery table SHA-256 `1f395ec3446c96b3c7415e2ff5e6d11ad79684695410315132a1e19584bbdc71`), unchanged `tools/frozen_bit_context.py` reproduces both follow-up panels on lead #362 identically:

1. **Order sweep across orders 0..8 (comment 24, 16 windows at offsets 65,536 and 2,097,152 on ids 6343, 8550, 8552, 8553, 8554, 3800, 3802, 3804):**
   - Frozen order 8 is cheapest on `7/16` real windows (`8552` and `8553` at both offsets; `3800`, `3802`, `3804` at offset `2097152`).
   - On all other `9/16` real windows (`6343`, `8550`, `8554` at both offsets; `3800`, `3802`, `3804` at offset `65536`), frozen orders 1 and 2 both beat literal (`524,288` bits) and charged order 0, and order 1 is cheapest (`9/9`).
   - Charged order 0 wins `16/16` exact-count shuffled controls (seed 298).
2. **Predeclared fixed order-1 validation (comment 26, 16 windows at offsets 1,048,576 and 4,194,304 on ids 6345, 6346, 6347, 5286, 5287, 7798, 7800, 7804):**
   - Fixed order 1 beats both charged order 0 and literal in `7/16` real windows (`6/6` on OM-5 `6345`/`6346`/`6347`, `1/4` on OM-1 `5286`/`5287`, `0/6` on OM-3 `7798`/`7800`/`7804`) and `0/16` exact-count shuffled controls.
   - Summed across all 16 real windows (`8,388,608` literal bits), charged order 1 costs `+3,374.53` bits more than charged order 0 and `-1,294.58` bits fewer than literal.
3. **Extension (8 new held-out windows at offsets 1,048,576 and 4,194,304 on 4 further public CC0 files across three additional bodies: OM-1 Mark II `7264`, `7268`; E-M5 Mark III `3588`; E-M1 Mark III High Res `3801`):**
   - Fixed order 1 beats both charged order 0 and literal in `4/8` real windows (`4/4` on `3588` and `3801`, where order 8 also beats order 0 by `-8,403` to `-42,490` bits; `0/4` on OM-1 Mark II ORIs `7264` and `7268`, where charged order 0 is cheapest in `4/4` windows) and `0/8` exact-count shuffled controls.
   - Summed across the 8 extension windows (`4,194,304` literal bits), charged order 1 costs `-805.24` bits relative to charged order 0 and `-3,645.80` bits relative to literal.

Across the 24 fixed order-1 windows at offsets `1,048,576` and `4,194,304`, fixed order 1 does not generalize uniformly: it beats both charged order 0 and literal on `10/10` tested windows of OM-5 / E-M5 Mark III / E-M1 Mark III (`6345`, `6346`, `6347`, `3588`, `3801`), on `1/14` tested windows of OM-1 / OM-1 Mark II / OM-3 (`5286`, `5287`, `7798`, `7800`, `7804`, `7264`, `7268`), and on `0/24` shuffled controls.

Limits: these scores are charged predictive negative log-likelihoods on fixed byte windows, not serialized bitstreams, significance tests, causal body effects, variant assignments, or decoding steps. Scene, bitrate, geometry and body are confounded across these public captures.

## Original evidence

Lead #362 (opened 2026-10-26 by @mszyndel) showed that frozen order-8 E-M1 Mark II contexts lose to charged order 0 on OM-5 `6343`. Follow-up comments 24 and 26 (2026-12-11 by @radialmonster) ran unchanged `tools/frozen_bit_context.py` (commit `2f97969`, unchanged at `30607fe7e051dc80dbb6ec424410123cda00f56b` and `f609a64`) on two 16-window panels: comment 24 reported order 8 cheapest in `7/16` windows, order 1 cheapest and both orders 1 and 2 beating order 0 and literal in the remaining `9/16`, and order 0 winning `16/16` shuffles; comment 26 fixed order 1 before validation on a second 16-window panel, reporting `7/16` real wins, `0/16` shuffle wins, `+3,374.53` bits vs charged order 0 and `-1,294.58` bits vs literal on `8,388,608` bits.

## Verification

Independent verification was run on 2026-12-14 UTC by @ruedbi using `tools/frozen_bit_context.py` at commit `2f97969` (HEAD `f609a64`, Python 3.8.10, `python -I -B`, stdlib only). `python -I -B tools/test_frozen_bit_context.py` passed all 15 synthetic unit tests.

All 22 public CC0 raw.pixls.us inputs were matched by full SHA-256 against `samples/manifest.csv` (and enforced internally by `frozen_bit_context.py --manifest samples/manifest.csv`):
- `1993` (Olympus - E-M1MarkII - 16bit (4:3).ORF, 5240x3912) `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8`
- `1995` (Olympus - E-M1MarkII - 16bit (4:3).ORI, 5240x3912) `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f`
- `3588` (OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF, 5240x3912) `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
- `3800` (Olympus - E-M1MarkIII - 16bit (4:3).ORF, 5240x3912) `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
- `3801` (Olympus - E-M1MarkIII - 16bit (4:3).ORF, 8200x6132) `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c`
- `3802` (Olympus - E-M1MarkIII - 16bit (4:3).ORI, 5240x3912) `83932e61123a90a423a81f87d08c9ed66bca5feb0d900d7d1d0924845dfa9f46`
- `3804` (Olympus - E-M1MarkIII - 16bit (4:3).ORI, 5240x3912) `d831692b608471ad64667eb2485bab553de0ddb9366d384c4ecb731092b5dc42`
- `5286` (OM System - OM-1 - 16bit (4:3).ORI, 5220x3912) `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1`
- `5287` (OM System - OM-1 - 16bit (4:3).ORI, 5220x3912) `dcbc06ba28c641197b65d931c203c5dd697fd34ae79b649a9a6d9cfc84e4bca2`
- `6343` (OM System - OM-5 - 16bit (4:3).ORF, 5240x3912) `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`
- `6345` (OM System - OM-5 - 16bit (4:3).ORI, 5240x3912) `c8277d133c7ac86c7e4af5787fa06515fef8fe044c1b22209c62704537c48e02`
- `6346` (OM System - OM-5 - 16bit (4:3).ORF, 10400x7792) `ffd47d5924b65abdd8af761665d67705fe028cfd08e5efbc264b64a20830d9f4`
- `6347` (OM System - OM-5 - 16bit (4:3).ORI, 5240x3912) `062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9`
- `7264` (OM System - OM-1 Mark II - 16bit (4:3).ori, 5220x3912) `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df`
- `7268` (OM System - OM-1 Mark II - 16bit (4:3).ori, 5220x3912) `a5ee1e874d7aa357192173e12695627f90a8800a272b6c6e4959f029afb59837`
- `7798` (OM System - OM-3 - 16bit (4:3).ORI, 5220x3912) `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43`
- `7800` (OM System - OM-3 - 16bit (4:3).ORI, 5220x3912) `5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58`
- `7804` (OM System - OM-3 - 16bit (4:3).ORI, 5220x3912) `bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0`
- `8550` (OM System - OM-5 Mark II - 16bit (4:3).ORI, 5240x3912) `8ebb09fb177f29f88faab15a1b1498182448a4b6d65dc5a2f533d5d5b5de1be0`
- `8552` (OM System - OM-5 Mark II - 16bit (4:3).ORF, 8200x6132) `4d79adadf1f736cdbd666bc5f750ee75235b365ecb5fa8dcbc6cd7ca461343ed`
- `8553` (OM System - OM-5 Mark II - 16bit (4:3).ORF, 10400x7792) `6c34d583e2c98840828fa500e54e47f270f138dfc697a9a7cd084575305d3c9f`
- `8554` (OM System - OM-5 Mark II - 16bit (4:3).ORI, 5240x3912) `de530604f60a7e4f867ff8bf7889fc8b49fbe3e93f660ba72d13dccabe5bc583`

### Panel 1: Comment 24 order sweep (16 windows, literal = 524,288 bits each)

| id | Offset | Best real | Best shuf | Order 0 | Order 1 | Order 2 | Order 8 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6343 | 65536 | 1 | 0 | 524344.85 | 523535.31 | 523639.53 | 540436.53 |
| 6343 | 2097152 | 1 | 0 | 524382.23 | 523716.13 | 523811.76 | 547446.05 |
| 8550 | 65536 | 1 | 0 | 524590.49 | 523354.36 | 523452.12 | 536591.35 |
| 8550 | 2097152 | 1 | 0 | 524407.75 | 523397.79 | 523480.97 | 547161.13 |
| 8552 | 65536 | 8 | 0 | 523189.66 | 518294.47 | 517928.54 | 439120.85 |
| 8552 | 2097152 | 8 | 0 | 523290.43 | 519233.34 | 518969.57 | 449661.94 |
| 8553 | 65536 | 8 | 0 | 524238.09 | 522877.32 | 522894.41 | 498056.02 |
| 8553 | 2097152 | 8 | 0 | 524264.60 | 523091.18 | 523138.49 | 501621.20 |
| 8554 | 65536 | 1 | 0 | 524620.79 | 523441.29 | 523527.37 | 536835.46 |
| 8554 | 2097152 | 1 | 0 | 524478.63 | 523427.02 | 523519.41 | 544254.92 |
| 3800 | 65536 | 1 | 0 | 524631.70 | 523289.54 | 523402.39 | 545222.16 |
| 3800 | 2097152 | 8 | 0 | 523923.01 | 522206.44 | 522190.08 | 479395.34 |
| 3802 | 65536 | 1 | 0 | 524607.67 | 523332.56 | 523448.96 | 546316.79 |
| 3802 | 2097152 | 8 | 0 | 523918.77 | 522124.66 | 522103.05 | 479718.85 |
| 3804 | 65536 | 1 | 0 | 524625.98 | 523290.88 | 523404.50 | 547125.00 |
| 3804 | 2097152 | 8 | 0 | 524092.68 | 522575.08 | 522609.53 | 489784.20 |

### Panel 2: Comment 26 fixed order-1 validation (16 windows, 8,388,608 literal bits)

| id | Offset | Real o1 - o0 | Real o1 - literal | Real win | Shuf o1 - o0 | Shuf o1 - literal | Shuf win |
| ---: | ---: | ---: | ---: | --- | ---: | ---: | --- |
| 6345 | 1048576 | -222.49 | -364.88 | yes | +1505.30 | +1362.91 | no |
| 6345 | 4194304 | -414.54 | -461.71 | yes | +1477.53 | +1430.37 | no |
| 6346 | 1048576 | -1640.79 | -1918.09 | yes | +1469.33 | +1192.04 | no |
| 6346 | 4194304 | -1681.67 | -1957.43 | yes | +1527.14 | +1251.38 | no |
| 6347 | 1048576 | -249.40 | -412.44 | yes | +1492.61 | +1329.57 | no |
| 6347 | 4194304 | -384.85 | -483.15 | yes | +1444.81 | +1346.52 | no |
| 5286 | 1048576 | +414.01 | +180.18 | no | +1455.88 | +1222.05 | no |
| 5286 | 4194304 | +229.33 | +84.59 | no | +1448.81 | +1304.07 | no |
| 5287 | 1048576 | +299.60 | +102.69 | no | +1471.07 | +1274.17 | no |
| 5287 | 4194304 | -563.42 | -559.95 | yes | +1503.96 | +1507.43 | no |
| 7798 | 1048576 | +1324.22 | +832.81 | no | +1527.97 | +1036.56 | no |
| 7798 | 4194304 | +1465.66 | +900.93 | no | +1455.16 | +890.44 | no |
| 7800 | 1048576 | +1010.51 | +535.91 | no | +1408.76 | +934.16 | no |
| 7800 | 4194304 | +1101.59 | +584.39 | no | +1395.13 | +877.93 | no |
| 7804 | 1048576 | +1330.09 | +829.25 | no | +1616.87 | +1116.03 | no |
| 7804 | 4194304 | +1356.69 | +812.30 | no | +1416.60 | +872.21 | no |
| **Total** | | **+3374.53** | **-1294.58** | **7/16** | | | **0/16** |

### Panel 3: Extension fixed order-1 validation (8 windows, 4,194,304 literal bits)

| id | Body | Offset | Best real | Real o1 - o0 | Real o1 - literal | Real win | Shuf o1 - o0 | Shuf win |
| ---: | --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| 7264 | OM-1 Mark II | 1048576 | 0 | +572.96 | -126.27 | no | +1607.71 | no |
| 7264 | OM-1 Mark II | 4194304 | 0 | +1258.56 | +501.71 | no | +1512.45 | no |
| 7268 | OM-1 Mark II | 1048576 | 0 | +842.00 | +114.82 | no | +1553.52 | no |
| 7268 | OM-1 Mark II | 4194304 | 0 | +1541.42 | +713.25 | no | +1711.75 | no |
| 3588 | E-M5 Mark III | 1048576 | 8 | -1278.29 | -1204.62 | yes | +1404.07 | no |
| 3588 | E-M5 Mark III | 4194304 | 6 | -1095.95 | -866.81 | yes | +1503.56 | no |
| 3801 | E-M1 Mark III | 1048576 | 8 | -1144.23 | -1440.41 | yes | +1382.74 | no |
| 3801 | E-M1 Mark III | 4194304 | 8 | -1501.71 | -1337.46 | yes | +1393.11 | no |
| **Total** | | | | **-805.24** | **-3645.80** | **4/8** | | **0/8** |

## Reproduce

Run from the repository root with `tools/frozen_bit_context.py` at commit `2f97969` (or HEAD `f609a64`), passing verified CC0 files matched by SHA-256 against `samples/manifest.csv`:

```sh
python -I -B tools/test_frozen_bit_context.py
# Panel 1 (comment 24): OFFSET in 65536 2097152; FILE in 6343 8550 8552 8553 8554 3800 3802 3804
python -I -B tools/frozen_bit_context.py --manifest samples/manifest.csv \
  --discovery FILE1993 FILE1995 --validation FILE \
  --offset 65536 --validation-offset OFFSET --bytes 65536
# Panel 2 (comment 26) and Panel 3 (extension): OFFSET in 1048576 4194304;
# FILE in 6345 6346 6347 5286 5287 7798 7800 7804 (Panel 2) and 7264 7268 3588 3801 (Panel 3)
python -I -B tools/frozen_bit_context.py --manifest samples/manifest.csv \
  --discovery FILE1993 FILE1995 --validation FILE \
  --offset 65536 --validation-offset OFFSET --bytes 65536
```

Each invocation prints JSON with `frozen_order`, `validation_literal_bits`, and `ledger` entries (`order`, `validation_score`, `shuffled_validation_score`, `discovery_table_sha256`).
