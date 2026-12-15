# Two-suffix phrase comparisons at fixed nominal offsets (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #852
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--two-suffix-phrase-phase-comparisons
Builds on: #11, #31, #89, 2026-11-20--radialmonster--two-suffix-phrase-phase-comparisons

## Claim

Independent reproduction of `2026-11-20--radialmonster--two-suffix-phrase-phase-comparisons` (lead #852) by a different contributor (`@ruedbi`) reproduces all 36 phase/lag observed match counts, exact block-permutation expectations (to six decimal places), retained target counts, and exclusive payload bit endpoints across all six public CC0 files (3800, 1331, 3210, 3573, 3970, 4126). Extending the exact same `tools/phrase_match_probe.py` protocol to four additional public CC0 bodies not used in lead #852 (E-M1 Mark II 1993, OM-1 5283, OM-5 6343, OM-5 Mark II 8549) yields zero additional joint W-and-2W phase-switch cases (`0/4`, `0/7` across all extensions combined): 1993 and 5283 keep both phases on the same side of the mean at all three lags, while 6343 and 8549 switch sides at W only and stay below the mean in both phases at 2W.

## Original evidence

See `2026-11-20--radialmonster--two-suffix-phrase-phase-comparisons` (lead #852, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/phrase_match_probe.py` at `ed79e61`). On the three discovery files (3800, 1331, 3210), observed two-suffix match counts switched sides of the exact block-permutation mean between phases 0 and 1 at both lags W and 2W, while none of the three verification files (3573, 3970, 4126) showed that joint pattern (3970 switched at 2W only).

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `0edf3c1` using `python -I -B tools/phrase_match_probe.py` (`ed79e61e7fd6d4e91d5fae8e30499738b3271de0`) under Python 3.8.10. All ten local CC0 files matched `samples/manifest.csv` by SHA-256:

- 3800 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` (`5240x3912`)
- 1331 `Olympus - E-M10 - 16bit (4:3).ORF` `d7f6ac99ee1f824e81ec0e71599f0f87f9b2e2675f7ddfdb21202281b8bdc5e0` (`4640x3472`)
- 3210 `Olympus - TG-6 - 16bit (4:3).ORF` `edd6f928bc790c79852a17fce56718d26563c7a593894d22970ef0fdb86ba45f` (`4040x3016`)
- 3573 `Olympus - E-M5 Mark III - 16bit (4:3).ORF` `391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e` (`10400x7792`)
- 3970 `Olympus - E-PL10 - 16bit (4:3).ORF` `6911f11810545cc2c55882ef6fa6aa2f25d34674865f8ade15e47990865e37ed` (`4640x3472`)
- 4126 `Olympus - E-M10 Mark IV - 16bit (4:3).ORF` `ce03e936cb2e8131343e7045a3249f78477bd2ae944e121ace72058b89fef509` (`5200x3904`)
- 1993 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` (`5240x3912`)
- 5283 `OM System - OM-1 - 16bit (4:3).ORF` `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` (`5220x3912`)
- 6343 `OM System - OM-5 - 16bit (4:3).ORF` `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` (`5240x3912`)
- 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` (`5240x3912`)

### Exact reproduction (`--phase verification`, all 36 cells)

All 36 observed counts, expected counts (to 6 decimal places), retained target counts `P`, and bit endpoints matched `2026-11-20--radialmonster--two-suffix-phrase-phase-comparisons` identically:

| ID | Phase | P | Lag 2 | Lag W | Lag 2W | End bit |
|---:|---:|---:|---:|---:|---:|---:|
| 3800 | 0 | 125757 | 129 / 130.806133 | 117 / 130.263163 | 118 / 130.007002 | 1725196 |
| 3800 | 1 | 125662 | 113 / 129.243444 | 151 / 130.403900 | 141 / 129.981788 | 1725196 |
| 1331 | 0 | 125279 | 123 / 137.709536 | 135 / 136.590316 | 127 / 137.734483 | 1680879 |
| 1331 | 1 | 125172 | 103 / 137.444588 | 144 / 136.416354 | 143 / 137.182107 | 1680879 |
| 3210 | 0 | 124999 | 135 / 125.094669 | 136 / 125.727744 | 131 / 124.945151 | 1792528 |
| 3210 | 1 | 124876 | 130 / 125.253469 | 117 / 125.255956 | 117 / 125.313201 | 1792528 |
| 3573 | 0 | 119589 | 181 / 122.444061 | 127 / 122.566363 | 117 / 122.161504 | 1748164 |
| 3573 | 1 | 119544 | 169 / 122.325824 | 130 / 122.411790 | 107 / 121.984978 | 1748164 |
| 3970 | 0 | 125277 | 134 / 125.069548 | 110 / 124.295902 | 126 / 124.495992 | 1814803 |
| 3970 | 1 | 125170 | 112 / 124.745689 | 113 / 124.181316 | 119 / 124.781731 | 1814803 |
| 4126 | 0 | 124799 | 129 / 129.203892 | 127 / 128.762060 | 141 / 128.812308 | 1737857 |
| 4126 | 1 | 124704 | 132 / 128.595614 | 124 / 129.214212 | 145 / 128.748442 | 1737857 |

### Extension to four additional public CC0 bodies (`1993`, `5283`, `6343`, `8549`)

| ID | Model | Phase | P | Lag 2 | Lag W | Lag 2W | End bit |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1993 | E-M1MarkII | 0 | 125759 | 210 / 269.054956 | 252 / 245.088509 | 230 / 266.483969 | 1595634 |
| 1993 | E-M1MarkII | 1 | 125664 | 192 / 272.762123 | 259 / 247.942712 | 207 / 269.117900 | 1595634 |
| 5283 | OM-1 | 0 | 124118 | 129 / 126.352087 | 139 / 125.645930 | 115 / 126.023080 | 1822446 |
| 5283 | OM-1 | 1 | 124019 | 130 / 126.423494 | 152 / 126.346805 | 105 / 126.603716 | 1822446 |
| 6343 | OM-5 | 0 | 125639 | 174 / 145.357018 | 128 / 144.966055 | 142 / 145.080893 | 1725464 |
| 6343 | OM-5 | 1 | 125544 | 150 / 145.642408 | 154 / 144.704863 | 140 / 144.810828 | 1725464 |
| 8549 | OM-5MarkII | 0 | 125759 | 125 / 137.373991 | 123 / 136.641303 | 132 / 137.164122 | 1696078 |
| 8549 | OM-5MarkII | 1 | 125664 | 116 / 136.372661 | 137 / 136.196545 | 136 / 137.257995 | 1696078 |

Limits: as in the original finding, these are descriptive two-suffix counts on fixed nominal blocks under the candidate `q+stop+5` parse and do not establish physical framing, dictionary coding, or statistical significance.

## Reproduce

At `0edf3c1` (`tools/phrase_match_probe.py` at `ed79e61e7fd6d4e91d5fae8e30499738b3271de0`), run the exact verification phase on the six original files:

    python -I -B tools/phrase_match_probe.py --phase verification --sample 3800 PATH3800 --sample 1331 PATH1331 --sample 3210 PATH3210 --sample 3573 PATH3573 --sample 3970 PATH3970 --sample 4126 PATH4126

For the four additional bodies (`1993`, `5283`, `6343`, `8549`), call `phrase_match_probe.measure(tokens, w, phase)` for `phase in (0, 1)` on `suffix_joint_probe.scan_prefix(payload, 262144)` from `orf_tokens.locate_data(data)`.
