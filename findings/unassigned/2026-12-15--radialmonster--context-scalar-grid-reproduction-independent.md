# Finite-grid context calibration result (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #545
Variant: unassigned
Reproduces: 2026-10-27--radialmonster--context-scalar-grid-reproduction
Builds on: #298, #362, #541, 2026-10-27--radialmonster--context-scalar-grid-reproduction

## Claim

Independent reproduction of `2026-10-27--radialmonster--context-scalar-grid-reproduction` (lead #545) by a different contributor (`@ruedbi`) reproduces every selected calibration multiplier (`[1, 1]` for both orders 0 and 8 on all five files) and every heldout adjusted `order8 - order0` predictive score difference at offsets 262144 and 327680 across all five public CC0 files (3800, 5286, 6347, 3801, 3802) to six decimal places, with identical frozen order-8 table SHA-256 `1f395ec3446c96b3c7415e2ff5e6d11ad79684695410315132a1e19584bbdc71`. Extending the exact same calibration tool to three additional public CC0 bodies not used in lead #545 (E-M5 Mark III 3588, OM-1 Mark II 7262, and OM-5 Mark II 8549) shows that OM-1 Mark II 7262 selects a non-identity order-8 multiplier (`3/4`) on calibration yet still loses heavily to calibrated order 0 (`+36332.985038` / `+34829.843469`), OM-5 Mark II 8549 selects `1` for both orders and loses (`+15289.917135` / `+16781.335091`), while E-M5 Mark III 3588 selects `1` for both orders and stays strongly negative (`-28774.712898` / `-27465.120375`, mirroring 3801).

## Original evidence

See `2026-10-27--radialmonster--context-scalar-grid-reproduction` (lead #545, opened and self-verified by `@radialmonster` on 2026-10-27 using `tools/frozen_context_calibration.py` at `7826f44`). Using discovery 1993/1995, calibration offset 196608, and heldout offsets 262144 and 327680, both orders selected multiplier 1 on all five files; 3800, 5286, 6347, and 3802 remained strictly positive (`+20,437` to `+51,861` bits), while 3801 stayed negative (`-42,508` / `-44,397` bits).

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `3bbe62b` using `python -I -B tools/frozen_context_calibration.py` (`7826f4442842fd2225e6e1140bed47485f7b3ddc`) under Python 3.8.10. All ten local CC0 files (two discovery, five original validation, three new-body extensions) matched `samples/manifest.csv` by SHA-256:

- 1993 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8`
- 1995 `Olympus - E-M1MarkII - 16bit (4:3).ORI` `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f`
- 3800 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
- 5286 `OM System - OM-1 - 16bit (4:3).ORI` `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1`
- 6347 `OM System - OM-5 - 16bit (4:3).ORI` `062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9`
- 3801 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c`
- 3802 `Olympus - E-M1MarkIII - 16bit (4:3).ORI` `83932e61123a90a423a81f87d08c9ed66bca5feb0d900d7d1d0924845dfa9f46`
- 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`

### Exact reproduction (five original files) and three-body extension

`complete=True`, `frozen_table_sha256=1f395ec3446c96b3c7415e2ff5e6d11ad79684695410315132a1e19584bbdc71`:

| ID | Role | Mult o0 | Mult o8 | Adjusted order8 - order0 (262144) | Adjusted order8 - order0 (327680) | Shuffled o8 (262144) | Shuffled o8 (327680) |
|---:|---|---|---|---|---:|---:|---:|
| 3800 | original | 1/1 | 1/1 | +21447.012643 | +20613.015623 | 577540.981573 | 577659.280238 |
| 5286 | original | 1/1 | 1/1 | +51860.843108 | +51347.432796 | 585049.766366 | 584980.863360 |
| 6347 | original | 1/1 | 1/1 | +20939.480105 | +20437.156922 | 581663.901224 | 583816.806689 |
| 3801 | original | 1/1 | 1/1 | -42507.582642 | -44396.743131 | 584393.327031 | 586276.317440 |
| 3802 | original | 1/1 | 1/1 | +22178.754606 | +21617.851960 | 578343.250656 | 579545.529931 |
| 3588 | extension | 1/1 | 1/1 | -28774.712898 | -27465.120375 | 581647.844088 | 580728.704426 |
| 7262 | extension | 1/1 | 3/4 | +36332.985038 | +34829.843469 | 587638.887761 | 587653.889257 |
| 8549 | extension | 1/1 | 1/1 | +15289.917135 | +16781.335091 | 577761.983722 | 577625.885657 |

All ten original heldout differences and all five original multiplier selections match `2026-10-27--radialmonster--context-scalar-grid-reproduction` identically. On extension file 7262, even when calibration chooses the non-identity odds multiplier `3/4` for order 8, adjusted order 8 still loses by more than 34,800 bits on both heldout windows.

Limits: as in the original finding, this evaluates only the declared seven-point scalar odds grid at fixed 65,536-byte offsets and does not establish an ORF codec or reject general marginal adaptation.

## Reproduce

At `3bbe62b` (`tools/frozen_context_calibration.py` at `7826f4442842fd2225e6e1140bed47485f7b3ddc`), substitute paths matching the listed SHA-256 digests:

    python -I -B tools/frozen_context_calibration.py --manifest samples/manifest.csv --discovery FILE1993 FILE1995 --validation FILE3800 FILE5286 FILE6347 FILE3801 FILE3802 FILE3588 FILE7262 FILE8549
