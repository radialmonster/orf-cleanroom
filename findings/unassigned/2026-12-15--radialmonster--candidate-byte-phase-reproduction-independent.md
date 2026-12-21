# Independent reproduction of candidate word-start byte-phase association

Author: @radialmonster
Verified by: @ruedbi
Lead: #1039
Variant: unassigned
Reproduces: 2026-11-25--radialmonster--candidate-byte-phase-reproduction
Builds on: #11

## Claim

Independent verification by @ruedbi reproduces `2026-11-25--radialmonster--candidate-byte-phase-reproduction` (lead #1039) identically across all three published E-M1 Mark II files (1993, 1997, 1998): only 1993 `b4` exceeds all three fixed phase-rotation controls (`257, 4093, 16381`) in both windows (`[0, 262144)` and `[1048576, 1310720)`), and 7/9 prefix-selected high-minus-low directions persist later. Extending `analyze()` to four additional public CC0 bodies (E-M5 Mark III 3588, E-M1 Mark III 3800, OM-5 6343, OM-5 Mark II 8549) yields 0/12 field comparisons exceeding all three rotation controls in both windows and 6/12 retained directions, reinforcing that word-start byte-phase association does not transfer consistently.

## Original evidence

In `2026-11-25--radialmonster--candidate-byte-phase-reproduction` (self-verified by @radialmonster), `tools/candidate_byte_phase.py` measured word-start bit-offset-mod-8 MI against `q` bins, `b4`, and `b2` in windows `[0, 262144)` and `[1048576, 1310720)` on 1993, 1997 (discovery), and 1998 (repeat).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_candidate_byte_phase.py` (passed, exit 0) and `tools/candidate_byte_phase.py` at repo commit `2ace92d2c6a39f56347441e40919754b2d8bc543` (tool SHA-256 `c161dc423a57784a836e25c3c1043dce5b0294d629cee6587c2e1869c871828d`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

Every MI value, max rotation control, bit interval (`1998`: `[0, 1595500)` and `[6383452, 7979955)`), selected phase pair (`1993 b4`: phases 5 vs 2, `9582/32931` vs `9172/32493` and `8258/30113` vs `8802/35391`; `1998 b2`: phases 1 vs 5, `10542/32441` vs `10321/32501` and `10474/32199` vs `10584/32291`), and boolean verdict matched identically across all nine original comparisons, and four additional bodies were evaluated with `analyze(payload)`:

| Stage | Public ID (model) | Field | Prefix MI / max rot | Later MI / max rot | Direction retained | Above all rot both windows |
|---|---|---|---:|---:|---|---|
| original | 1993 (E-M1MarkII) | q bins | 7.644e-5 / 1.106e-4 | 4.651e-4 / 2.695e-4 | no | no |
| original | 1993 (E-M1MarkII) | b4 | 4.707e-5 / 4.215e-5 | 3.830e-4 / 3.315e-4 | yes | yes |
| original | 1993 (E-M1MarkII) | b2 | 1.639e-5 / 3.907e-5 | 8.260e-5 / 9.205e-5 | yes | no |
| original | 1997 (E-M1MarkII) | q bins | 1.008e-4 / 1.504e-4 | 1.059e-4 / 8.784e-5 | yes | no |
| original | 1997 (E-M1MarkII) | b4 | 4.589e-5 / 5.727e-5 | 4.001e-5 / 3.071e-5 | yes | no |
| original | 1997 (E-M1MarkII) | b2 | 2.006e-5 / 6.219e-5 | 3.145e-5 / 4.268e-5 | yes | no |
| original | 1998 (E-M1MarkII) | q bins | 6.941e-5 / 8.710e-5 | 6.387e-5 / 9.211e-5 | yes | no |
| original | 1998 (E-M1MarkII) | b4 | 1.748e-5 / 3.248e-5 | 4.085e-5 / 1.796e-5 | yes | no |
| original | 1998 (E-M1MarkII) | b2 | 1.454e-5 / 3.934e-5 | 1.533e-5 / 6.733e-5 | no | no |
| extension | 3588 (E-M5MarkIII) | q / b4 / b2 | 6.31e-5/1.19e-4 ; 8.13e-6/3.82e-5 ; 1.02e-5/4.52e-5 | 7.04e-5/9.99e-5 ; 5.19e-5/3.49e-5 ; 1.01e-5/2.03e-5 | yes / yes / no | no / no / no |
| extension | 3800 (E-M1MarkIII) | q / b4 / b2 | 6.94e-5/1.39e-4 ; 1.69e-5/2.50e-5 ; 6.72e-6/1.80e-5 | 7.22e-5/8.90e-5 ; 2.34e-5/2.28e-5 ; 1.32e-5/2.00e-5 | yes / no / yes | no / no / no |
| extension | 6343 (OM-5) | q / b4 / b2 | 1.00e-4/1.01e-4 ; 2.48e-5/2.01e-5 ; 2.17e-5/2.54e-5 | 1.92e-4/1.05e-4 ; 2.29e-5/3.07e-5 ; 6.47e-5/3.17e-5 | no / no / yes | no / no / no |
| extension | 8549 (OM-5MarkII) | q / b4 / b2 | 8.55e-5/8.62e-5 ; 1.92e-5/3.18e-5 ; 1.31e-5/2.67e-5 | 4.90e-5/1.49e-4 ; 2.13e-5/2.74e-5 ; 4.85e-6/1.61e-5 | yes / no / yes | no / no / no |

Additional CC0 extension identities (all verified in `samples/manifest.csv`):
- 3588: `Olympus - E-M5MarkIII - 16bit (4:3).ORF`, SHA-256 `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` (`w0=[0,1595569)`, `w1=[6389703,7990135)`).
- 3800: `Olympus - E-M1MarkIII - 16bit (4:3).ORF`, SHA-256 `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` (`w0=[0,1725196)`, `w1=[6906271,8635649)`).
- 6343: `OM System - OM-5 - 16bit (4:3).ORF`, SHA-256 `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` (`w0=[0,1725464)`, `w1=[6884049,8607740)`).
- 8549: `OM System - OM-5 Mark II - 16bit (4:3).ORF`, SHA-256 `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` (`w0=[0,1696078)`, `w1=[6838133,8550303)`).

These descriptive fixed-rotation comparisons do not determine physical byte alignment or true codeword boundaries.

## Reproduce

Read `tools/candidate_byte_phase.py` at commit `2ace92d2c6a39f56347441e40919754b2d8bc543`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_candidate_byte_phase.py
python -I -B tools/candidate_byte_phase.py --sample 1993 FILE1993 --sample 1997 FILE1997
python -I -B tools/candidate_byte_phase.py --cohort repeat --sample 1998 FILE1998
```

For the four additional bodies, call `candidate_byte_phase.analyze(payload)` on hash-verified copies of 3588, 3800, 6343, and 8549.
