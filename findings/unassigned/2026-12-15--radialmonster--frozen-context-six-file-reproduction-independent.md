# Frozen-context six-file comparison (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #541
Variant: unassigned
Reproduces: 2026-10-27--radialmonster--frozen-context-six-file-reproduction
Builds on: #362, 2026-10-27--mszyndel--frozen-context-om5-transfer, 2026-10-27--radialmonster--frozen-context-six-file-reproduction

## Claim

Independent reproduction of `2026-10-27--radialmonster--frozen-context-six-file-reproduction` (lead #541) by a different contributor (`@ruedbi`) reproduces all twelve original single-file order-0, order-8, and shuffled order-8 predictive scores across the six selected public CC0 files (3800, 5286, 6347, 7262, 7804, 8549) and both reversal windows on 3801 to six decimal places, with identical discovery order-8 table SHA-256 `1f395ec3446c96b3c7415e2ff5e6d11ad79684695410315132a1e19584bbdc71`. Extending the exact same frozen model to three additional public CC0 files not used in lead #541 (E-M5 Mark III 3588, OM-1 Mark II High Res 7263, and OM-3 7796 at offsets 65536 and 131072) shows that the sign reversal also occurs on 3588 and 7263 (order 8 beats order 0 by `-28,935` to `-30,320` bits and `-19,023` to `-22,170` bits), while OM-3 7796 loses to order 0 (`+57,245` / `+58,021` bits).

## Original evidence

See `2026-10-27--radialmonster--frozen-context-six-file-reproduction` (lead #541, opened and self-verified by `@radialmonster` on 2026-10-27 using `tools/frozen_bit_context.py`). With discovery 1993/1995 at offset 65536 (65536-byte windows), order 8 scored worse than order 0 in all twelve single-file windows across 3800, 5286, 6347, 7262, 7804, and 8549 (offsets 65536 and 131072), while additional file 3801 reversed the comparison (`481076.615023` / `480315.303872` vs order-0 `523993.934341` / `523970.759166`).

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `8ea7079` using `python -I -B tools/frozen_bit_context.py` (`2f97969e7e7c21018a442002adfa049d64a7cc52`) under Python 3.8.10. All twelve local CC0 inputs (two discovery, seven original validation, three extension validation) matched `samples/manifest.csv` by SHA-256:

- 1993 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8`
- 1995 `Olympus - E-M1MarkII - 16bit (4:3).ORI` `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f`
- 3800 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
- 5286 `OM System - OM-1 - 16bit (4:3).ORI` `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1`
- 6347 `OM System - OM-5 - 16bit (4:3).ORI` `062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9`
- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- 7804 `OM System - OM-3 - 16bit (4:3).ORI` `bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0`
- 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`
- 3801 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c`
- 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
- 7263 `OM System - OM-1 Mark II - 16bit (4:3).orf` `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba`
- 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`

### Exact reproduction of all 14 original windows (`3800..8549` and `3801`)

All 14 original windows reproduced `discovery_table_sha256` (`1f395ec3446c96b3c7415e2ff5e6d11ad79684695410315132a1e19584bbdc71`) and every rounded 6-decimal score identically:

| ID | Offset | Order 0 score | Order 8 score | Shuffled order 8 score | Order 8 - Order 0 |
|---:|---:|---:|---:|---:|---:|
| 3800 | 65536 | 524631.702539 | 545222.164275 | 577377.263161 | +20590.461736 |
| 3800 | 131072 | 524627.419189 | 545484.857764 | 578080.034190 | +20857.438574 |
| 5286 | 65536 | 524015.035474 | 575184.426699 | 585329.189535 | +51169.391225 |
| 5286 | 131072 | 523992.987496 | 576669.478807 | 585479.122813 | +52676.491311 |
| 6347 | 65536 | 524201.834600 | 546297.319423 | 583172.393387 | +22095.484823 |
| 6347 | 131072 | 524242.999843 | 546713.909173 | 583022.646793 | +22470.909329 |
| 7262 | 65536 | 523614.294312 | 560149.832111 | 590758.839816 | +36535.537799 |
| 7262 | 131072 | 523532.730319 | 570098.518265 | 592615.752799 | +46565.787945 |
| 7804 | 65536 | 523853.079775 | 587351.678985 | 587276.225974 | +63498.599210 |
| 7804 | 131072 | 523898.798895 | 585735.058619 | 587162.813853 | +61836.259724 |
| 8549 | 65536 | 524602.440499 | 537651.748961 | 578663.810528 | +13049.308463 |
| 8549 | 131072 | 524554.692424 | 538160.671705 | 579255.586553 | +13605.979282 |
| 3801 | 65536 | 523993.934341 | 481076.615023 | 585196.944560 | -42917.319319 |
| 3801 | 131072 | 523970.759166 | 480315.303872 | 585896.913975 | -43655.455294 |

### Extension to three additional public CC0 files (`3588`, `7263`, `7796`)

| ID | Offset | Order 0 score | Order 8 score | Shuffled order 8 score | Order 8 - Order 0 |
|---:|---:|---:|---:|---:|---:|
| 3588 | 65536 | 524276.364881 | 493956.829425 | 582223.065622 | -30319.535456 |
| 3588 | 131072 | 524274.561366 | 495339.398505 | 581625.713086 | -28935.162860 |
| 7263 | 65536 | 523570.243444 | 504547.470524 | 591784.783809 | -19022.772920 |
| 7263 | 131072 | 523600.452330 | 501430.703520 | 592231.225674 | -22169.748810 |
| 7796 | 65536 | 523955.609635 | 581200.700732 | 585634.123877 | +57245.091096 |
| 7796 | 131072 | 523952.273132 | 581972.893514 | 586162.384195 | +58020.620382 |

Limits: as in the original finding, these are predictive negative log-likelihood scores plus declared model cost on fixed 65,536-byte windows, not an ORF codec, reconstruction, or causal body claim.

## Reproduce

At `8ea7079` (`tools/frozen_bit_context.py` at `2f97969e7e7c21018a442002adfa049d64a7cc52`), run separately for each validation file (`3800`, `5286`, `6347`, `7262`, `7804`, `8549`, `3801`, `3588`, `7263`, `7796`) and each `OFFSET` (`65536` and `131072`):

    python -I -B tools/frozen_bit_context.py --manifest samples/manifest.csv --discovery FILE1993 FILE1995 --validation FILE --offset 65536 --validation-offset OFFSET --bytes 65536
