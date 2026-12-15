# Independent reproduction of cross-file held-out candidate table transfer

Author: @radialmonster
Verified by: @ruedbi
Lead: #662
Variant: unassigned
Reproduces: 2026-10-28--radialmonster--candidate-table-transfer
Builds on: #29, #658

## Claim

Independent verification by @ruedbi reproduces `2026-10-28--radialmonster--candidate-table-transfer` (lead #662) identically across all 24 published band-1 and band-2 rows (trainers 1993 and 5283 on targets 1993, 5283, 1995, and 6343): transferring the other file's band-0 KT tables raises held-out order-3 `q_positive` loss relative to recipient training in every cross-file cell, even when order-2-minus-order-3 gain is positive (for example, `1993 -> 5283` band 1 gain `+0.235948` with `+0.554895` worse order-3 loss). Extending band-2 transfer from trainers 1993 and 5283 to four additional bodies (E-M5 Mark III 3588, OM-1 Mark II 7262, OM-3 7796, OM-5 Mark II 8549) shows the same pattern in all 8 `q_positive` cells (`dL3 > 0` in 8/8, ranging from `+4.81e-5` on calm `1993 -> 3588` to `+0.639299` on `1993 -> 7796`).

## Original evidence

In `2026-10-28--radialmonster--candidate-table-transfer` (self-verified by @radialmonster), `tools/token_lag3_heldout_probe.py` and `tools/token_lag3_transfer_probe.py` evaluated band-0 KT half-count models (orders 0, 2, 3) on band 1 of 1993 and 5283 (8 rows) and band 2 of 1993, 5283, 1995, and 6343 (16 rows).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/token_lag3_heldout_probe.py` and `tools/token_lag3_transfer_probe.py` (SHA-256 `f7e6ebaeb8c4c5ceaaa2f7bd5bf250926c27796a2f1d8384c8cc525282d7e28c`) at repo commit `2ace92d2c6a39f56347441e40919754b2d8bc543` under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

1. **Exact reproduction of all 24 published rows:** Every train/test target count, unseen order-3 count (`0`), transfer loss at orders 0/2/3, transfer gain, and transfer-minus-recipient difference reproduced identically to all displayed significant digits across all 8 band-1 rows and all 16 band-2 rows. Key off-diagonal `q_positive` checks:
   - Band 1 `5283 -> 1993`: `L = 0.915439657, 0.861455169, 0.788549579`, `gain = 0.0729055897`, `dL = +0.527771804, +0.47263451, +0.42741379`.
   - Band 1 `1993 -> 5283`: `L = 1.744704395, 1.783834184, 1.547886099`, `gain = 0.235948085`, `dL = +0.748503483, +0.78838479, +0.554894501`.
   - Band 2 `1993 -> 1995`: `L = 0.405406772, 0.404591768, 0.380805649`, `dL = -9.46989288e-6, +2.75857405e-7, +1.52645783e-5`.
   - Band 2 `5283 -> 6343`: `L = 0.968438887, 0.953154065, 0.930906175`, `dL = +0.0526594752, +0.0596567684, +0.0612270402`.

2. **New-body band-2 extensions (trainers 1993 and 5283 onto four additional bodies, 16 rows, all unseen order-3 = 0):**

| Trainer -> Target (model) | Field | Test targets | Transfer losses 0, 2, 3 | Transfer gain | Transfer - recipient losses 0, 2, 3 | Transfer - recipient gain |
|---|---|---:|---|---:|---|---:|
| 1993 -> 3588 (E-M5MarkIII) | `q_positive` | 256000 | 0.437632021, 0.437010375, 0.414619807 | 0.0223905686 | -1.2074e-5, -9.0836e-5, +4.8119e-5 | -0.0001389552 |
| 1993 -> 3588 (E-M5MarkIII) | `suffix_b0` | 256000 | 1.000087162, 1.000109483, 1.000158075 | -4.8591856e-5 | +8.6654e-5, +9.6025e-5, +1.1602e-4 | -1.9999331e-5 |
| 5283 -> 3588 (E-M5MarkIII) | `q_positive` | 256000 | 0.918413172, 0.870115252, 0.804139361 | 0.0659758908 | +0.480769078, +0.433014041, +0.389567674 | +0.0434463671 |
| 5283 -> 3588 (E-M5MarkIII) | `suffix_b0` | 256000 | 1.001149011, 1.001315755, 1.001338111 | -2.2356802e-5 | +0.001148503, +0.001302297, +0.001296061 | +6.2357232e-6 |
| 1993 -> 7262 (OM-1 Mark II) | `q_positive` | 171250 | 1.065016168, 1.083338465, 0.965129534 | 0.1182089309 | +0.219906737, +0.287546495, +0.200578670 | +0.0869678246 |
| 1993 -> 7262 (OM-1 Mark II) | `suffix_b0` | 171250 | 0.999600149, 0.999607583, 0.999625138 | -1.7554725e-5 | +0.000245494, +0.000314033, +0.000322504 | -8.4710029e-6 |
| 5283 -> 7262 (OM-1 Mark II) | `q_positive` | 171250 | 0.955750657, 0.929264267, 0.894531808 | 0.0347324584 | +0.110641226, +0.133472297, +0.129980945 | +0.0034913521 |
| 5283 -> 7262 (OM-1 Mark II) | `suffix_b0` | 171250 | 0.999433460, 0.999373700, 0.999418477 | -4.4776755e-5 | +7.8805e-5, +8.0150e-5, +1.1584e-4 | -3.5693033e-5 |
| 1993 -> 7796 (OM-3) | `q_positive` | 195125 | 1.866732924, 1.905125483, 1.638354755 | 0.2667707282 | +0.866716581, +0.905533252, +0.639299150 | +0.2662341019 |
| 1993 -> 7796 (OM-3) | `suffix_b0` | 195125 | 0.999507012, 0.999520906, 0.999520952 | -4.6135947e-8 | +0.000396616, +0.000428030, +0.000443313 | -1.5282973e-5 |
| 5283 -> 7796 (OM-3) | `q_positive` | 195125 | 1.003463190, 1.002865454, 1.002734230 | 0.0001312244 | +0.003446847, +0.003273223, +0.003678625 | -0.0004054018 |
| 5283 -> 7796 (OM-3) | `suffix_b0` | 195125 | 0.999105373, 0.999072351, 0.999091568 | -1.9216830e-5 | -5.0229e-6, -2.0525e-5, +1.3929e-5 | -3.4453668e-5 |
| 1993 -> 8549 (OM-5 Mark II) | `q_positive` | 255500 | 1.393177960, 1.427958483, 1.288180183 | 0.1397783006 | +0.443878724, +0.479772743, +0.345796460 | +0.1339762826 |
| 1993 -> 8549 (OM-5 Mark II) | `suffix_b0` | 255500 | 0.999537097, 0.999574478, 0.999617636 | -4.3158723e-5 | +0.000329899, +0.000409860, +0.000430448 | -2.0588401e-5 |
| 5283 -> 8549 (OM-5 Mark II) | `q_positive` | 255500 | 0.975280535, 0.976025395, 0.968967725 | 0.0070576699 | +0.025981299, +0.027839655, +0.026584003 | +0.0012556518 |
| 5283 -> 8549 (OM-5 Mark II) | `suffix_b0` | 255500 | 0.999211352, 0.999392084, 0.999408423 | -1.6339438e-5 | +4.1538e-6, +0.000227466, +0.000221235 | +6.2308839e-6 |

Additional CC0 extension identities (all verified in `samples/manifest.csv`):
- 3588: `Olympus - E-M5MarkIII - 16bit (4:3).ORF`, SHA-256 `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`.
- 7262: `OM System - OM-1 Mark II - 16bit (4:3).orf`, SHA-256 `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`.
- 7796: `OM System - OM-3 - 16bit (4:3).ORF`, SHA-256 `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`.
- 8549: `OM System - OM-5 Mark II - 16bit (4:3).ORF`, SHA-256 `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`.

Marginal and context differences confound cross-file KT losses; these descriptive numbers do not establish body causation or a physical codec.

## Reproduce

Read `tools/token_lag3_heldout_probe.py` and `tools/token_lag3_transfer_probe.py` at commit `2ace92d2c6a39f56347441e40919754b2d8bc543`, generate band-1 (`1993, 5283`) and band-2 (`1993, 5283, 1995, 6343`) reports, extract each envelope's `sample` JSON object, and run:

```sh
python -I -B tools/token_lag3_transfer_probe.py REPORT1993_B1.json REPORT5283_B1.json
python -I -B tools/token_lag3_transfer_probe.py REPORT1993_B2.json REPORT5283_B2.json REPORT1995_B2.json REPORT6343_B2.json
```

For the four new-body extensions, generate band-2 reports for 3588, 7262, 7796, and 8549 and score trainers 1993 and 5283 via `token_lag3_heldout_probe.losses()`.
