# Fixed-support suffix bridge ratios at five sizes (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #856
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--fixed-support-bridge-scale-ratios
Builds on: #11, #32, #64, #160, 2026-11-20--radialmonster--fixed-support-bridge-scale-ratios

## Claim

Independent reproduction of `2026-11-20--radialmonster--fixed-support-bridge-scale-ratios` (lead #856) by a different contributor (`@ruedbi`) reproduces all 60 pooled bridge-energy ratios, exclusive bit endpoints, `q >= 17` escape counts, retained superblock counts, and retained token counts across the four public CC0 files (1993, 5283, 1998, 6343) at scales 32, 64, 128, 256, and 512. Extending the exact same `tools/bridge_scale_probe.py` measurement to four additional public CC0 bodies not used in lead #856 (E-M5 Mark III 3588, E-M1 Mark III 3800, OM-1 Mark II 7262, OM-3 7796) confirms the strong file- and body-dependence: calm E-M5 Mark III 3588 mirrors E-M1 Mark II 1993 (`signed_digit` decreases monotonically from `0.702789` to `0.584921`, `signed_low3` stays below 1 across all five sizes), whereas 3800, 7262, and 7796 keep `signed_low3` and `unsigned_suffix` above 1 at every size and `signed_digit` near or above 1 (`0.957096` to `1.179144`).

## Original evidence

See `2026-11-20--radialmonster--fixed-support-bridge-scale-ratios` (lead #856, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/bridge_scale_probe.py` at `515213d`). On 1993 and 1998, all five `signed_digit` and `signed_low3` ratios stayed below 1 (with 1993 decreasing `0.717170 -> 0.592966` and 1998 rebounding `0.607485 -> 0.636130` at scale 512); on 5283 `signed_digit` crossed below 1 only at 512 (`0.978003`); on 6343 every cell stayed above 1.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `8ea7079` (`tools/bridge_scale_probe.py` at `515213deb711ae1741de10f52240b06755b571aa`) under Python 3.8.10 (`python -I -B`). All eight local CC0 inputs were verified by SHA-256 against `samples/manifest.csv`:

- 1993 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` (`5240x3912`)
- 5283 `OM System - OM-1 - 16bit (4:3).ORF` `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` (`5220x3912`)
- 1998 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71` (`5240x3912`)
- 6343 `OM System - OM-5 - 16bit (4:3).ORF` `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` (`5240x3912`)
- 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` (`5240x3912`)
- 3800 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` (`5240x3912`)
- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` (`5220x3912`)
- 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` (`5220x3912`)

### Exact reproduction of the four original files (`--phase verification`)

All 60 cells, all four endpoints (`1595634`, `1822446`, `1595500`, `1725464`), all escape counts (`1`, `313`, `2`, `34`), and all retained superblocks (`511`, `330`, `511`, `479`) matched `2026-11-20--radialmonster--fixed-support-bridge-scale-ratios` identically:

| ID | Mapping | 32 | 64 | 128 | 256 | 512 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1993 | `signed_digit` | 0.717170 | 0.669464 | 0.623047 | 0.604593 | 0.592966 |
| 1993 | `signed_low3` | 0.816898 | 0.808050 | 0.793235 | 0.808143 | 0.814288 |
| 1993 | `unsigned_suffix` | 1.009671 | 0.992038 | 1.000936 | 1.030975 | 1.113811 |
| 5283 | `signed_digit` | 1.016028 | 1.031273 | 1.034708 | 1.002495 | 0.978003 |
| 5283 | `signed_low3` | 1.071118 | 1.099451 | 1.145617 | 1.159853 | 1.272819 |
| 5283 | `unsigned_suffix` | 1.112909 | 1.153782 | 1.200032 | 1.303223 | 1.653744 |
| 1998 | `signed_digit` | 0.704068 | 0.649035 | 0.642484 | 0.607485 | 0.636130 |
| 1998 | `signed_low3` | 0.817457 | 0.794500 | 0.796371 | 0.822017 | 0.843950 |
| 1998 | `unsigned_suffix` | 1.009303 | 0.988672 | 1.029411 | 1.032209 | 1.146097 |
| 6343 | `signed_digit` | 1.067483 | 1.076075 | 1.096149 | 1.139563 | 1.197221 |
| 6343 | `signed_low3` | 1.120464 | 1.195013 | 1.287160 | 1.469966 | 2.267286 |
| 6343 | `unsigned_suffix` | 1.250918 | 1.431866 | 1.723846 | 2.250428 | 4.149247 |

### Extension to four additional public CC0 bodies (`3588`, `3800`, `7262`, `7796`)

| ID | Model | Exclusive bit endpoint | `q>=17` tokens | Retained superblocks | Retained tokens |
| --- | --- | ---: | ---: | ---: | ---: |
| 3588 | E-M5MarkIII | 1595569 | 1 | 511 | 261632 |
| 3800 | E-M1MarkIII | 1725196 | 2 | 510 | 261120 |
| 7262 | OM-1MarkII | 1790936 | 1156 | 119 | 60928 |
| 7796 | OM-3 | 1846686 | 557 | 163 | 83456 |

| ID | Mapping | 32 | 64 | 128 | 256 | 512 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 3588 | `signed_digit` | 0.702789 | 0.649486 | 0.615436 | 0.587814 | 0.584921 |
| 3588 | `signed_low3` | 0.804662 | 0.787842 | 0.781793 | 0.787065 | 0.795655 |
| 3588 | `unsigned_suffix` | 1.008962 | 1.000651 | 1.025911 | 1.000155 | 1.095117 |
| 3800 | `signed_digit` | 1.006394 | 0.979949 | 1.028658 | 1.020139 | 1.077744 |
| 3800 | `signed_low3` | 1.019937 | 1.013680 | 1.027373 | 1.062993 | 1.079141 |
| 3800 | `unsigned_suffix` | 1.108683 | 1.104866 | 1.119978 | 1.124727 | 1.213259 |
| 7262 | `signed_digit` | 1.010916 | 1.008473 | 1.024228 | 1.033355 | 1.179144 |
| 7262 | `signed_low3` | 1.129145 | 1.258690 | 1.381899 | 1.430710 | 2.048896 |
| 7262 | `unsigned_suffix` | 1.327011 | 1.590970 | 2.009784 | 2.314906 | 4.230870 |
| 7796 | `signed_digit` | 1.004882 | 1.005826 | 1.068930 | 0.957096 | 0.997740 |
| 7796 | `signed_low3` | 1.025198 | 1.020344 | 1.105436 | 1.087888 | 1.037496 |
| 7796 | `unsigned_suffix` | 1.086265 | 1.111209 | 1.140159 | 1.197300 | 1.173703 |

Limits: as in the original finding, escape-superblock omission selects differing token subsets across files (`119` to `511` of `512` superblocks), and these conditional permutation ratios are descriptive diagnostics rather than evidence of physical rows or value assembly.

## Reproduce

At `8ea7079` (`tools/bridge_scale_probe.py` at `515213deb711ae1741de10f52240b06755b571aa`), run the exact verification phase on the four original files:

    python -I -B tools/bridge_scale_probe.py --phase verification --sample 1993 PATH1993 --sample 5283 PATH5283 --sample 1998 PATH1998 --sample 6343 PATH6343

For the four additional bodies (`3588`, `3800`, `7262`, `7796`), call `bridge_scale_probe.measure(tokens)` on `suffix_joint_probe.scan_prefix(payload, 262144)` from `orf_tokens.locate_data(data)`.
