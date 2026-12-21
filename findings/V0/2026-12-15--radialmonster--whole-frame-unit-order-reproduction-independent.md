# Independent reproduction of whole-frame unit-order smoothness

Author: @radialmonster
Verified by: @ruedbi
Lead: #538
Variant: V0
Reproduces: 2026-10-27--radialmonster--whole-frame-unit-order-reproduction
Builds on: #75

## Claim

Independent verification by @ruedbi reproduces `2026-10-27--radialmonster--whole-frame-unit-order-reproduction` (lead #538) identically on both published packed-12.8 files (`2856` E-M5 Mark II High Res: emitted `1.0050986985` vs swapped `1.1698636448`; `2977` PEN-F High Res: emitted `1.0018738394` vs swapped `1.0163898991`). Extending the identical whole-frame threshold-300 command to the three remaining CC0 packed-12.8 bodies in `samples/manifest.csv` (E-300 2878, E-500 3540, and E-330 3624 — completing all 5/5 CC0 packed-12.8 files) likewise yields lower cross/within ratios for emitted order than pair-swapped order on every file (`0.970687` vs `1.245221`, `1.007615` vs `1.202437`, and `1.002903` vs `1.050941`). This descriptive roughness metric does not establish physical pixel order or CFA mapping.

## Original evidence

In `2026-10-27--radialmonster--whole-frame-unit-order-reproduction` (self-verified by @radialmonster), `tools/unit_order_probe.py 300 --all-rows` measured exact within/cross gradient sums and ratios on packed-12.8 files 2856 and 2977.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/unit_order_probe.py` at repo commit `07b13e11f4883ec292f2a0a4bbef1a9ed38607a0` (tool SHA-256 `d09c31553cb3e4d8b078500f00719e2783454a796d50cd536545c233670d6442`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 copies of all five public packed-12.8 files in `samples/manifest.csv`.

Both original files matched every exact integer count and sum identically, and all three additional packed-12.8 bodies were measured whole-frame:

| Stage | Public ID (model / geometry) | SHA-256 | Selected / eligible units | Emitted within / cross (ratio) | Swapped within / cross (ratio) |
|---|---|---|---:|---|---|
| original | 2856 (E-M5 Mark II 9280x6932) | `5c42fa75d6b549514b722e2c50726c03e34fac4909ec3640e147ea7fa825fc8d` | 300,130 / 32,150,616 | 51,312,310 / 51,573,936 (1.0050986985) | 51,312,310 / 60,028,406 (1.1698636448) |
| original | 2977 (PEN-F 10400x7796) | `f87a5f3295aeb4d6ab27bb5b41c5e0f3a211ec9b4e3b1d9f105a650bee1a2f13` | 647,090 / 40,523,608 | 280,790,868 / 281,317,025 (1.0018738394) | 280,790,868 / 285,393,002 (1.0163898991) |
| extension | 2878 (E-300 3360x2504) | `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b` | 327,128 / 4,201,712 | 84,130,095 / 81,663,992 (0.9706870294) | 84,130,095 / 104,760,585 (1.2452212850) |
| extension | 3540 (E-500 3360x2504) | `fa5a4759b2de2b573f59629ad1baf64ad04a85fb8fe1fb3cbf68e08a42fff4f0` | 75,467 / 4,201,712 | 20,964,106 / 21,123,757 (1.0076154452) | 20,964,106 / 25,208,017 (1.2024370131) |
| extension | 3624 (E-330 3280x2450) | `ba11eb970ab32e1e9cf3d0176041e4bd11c501d445720c0a344217e785ad65a6` | 680,806 / 4,013,100 | 426,799,448 / 428,038,589 (1.0029033332) | 426,799,448 / 448,541,076 (1.0509410874) |

Additional CC0 extension public names (all verified in `samples/manifest.csv`):
- 2878: `Olympus - E-300 - 16bit (4:3).ORF`
- 3540: `Olympus - E-500 - 16bit (4:3).ORF`
- 3624: `Olympus - E-330 - 16bit (4:3).ORF`

All five runs used the reference decoder's container and unpacking logic; this roughness metric does not independently establish physical pixel order or CFA mapping.

## Reproduce

Read `tools/unit_order_probe.py` at commit `07b13e11f4883ec292f2a0a4bbef1a9ed38607a0`, match local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/unit_order_probe.py 300 --all-rows --sample ID PUBLIC_NAME FILE
```

Run for IDs 2856, 2977, 2878, 3540, and 3624.
