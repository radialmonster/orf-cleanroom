# Fixed nominal 2W gains on public candidate-token streams (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #848
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--nominal-2w-heldout-gains
Builds on: #29, #658, #666, 2026-11-20--radialmonster--nominal-2w-heldout-gains

## Claim

Independent reproduction of `2026-11-20--radialmonster--nominal-2w-heldout-gains` (lead #848) by a different contributor (`@ruedbi`) reproduces every local loss, `2W`, `2W-128`, and `2W+128` held-out gain to nine decimal places, and every retained target count and exclusive bit endpoint across all four public CC0 files (1993, 5283, 1995, 6343). Extending the exact same `tools/same_field_2w_probe.py` protocol to three additional public CC0 bodies not used in lead #848 (E-M5 Mark III 3588, E-M1 Mark III 3800, OM-1 Mark II 7262 across bands 1 and 2) confirms the same split: calm E-M5 Mark III 3588 gains strongly at `2W` for `q>0` (`+0.000488535` / `+0.000480114`, above both displaced controls), E-M1 Mark III 3800 loses at `2W` in both bands (`-0.000078764` / `-0.000110245`), OM-1 Mark II 7262 gains modestly at `2W` (`+0.000063376` / `+0.000157367`, with `2W+128` slightly higher at `+0.000158873` in band 2), and `suffix_b0` suffers negative gain at `2W` in all six new sample-band pairs (12/12 combined).

## Original evidence

See `2026-11-20--radialmonster--nominal-2w-heldout-gains` (lead #848, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/same_field_2w_probe.py` at `f835a31`). On `q>0`, adding a nominal `2W` donor lowered held-out loss on 1993 (bands 1 and 2), 1995 (band 2), and 6343 (band 2, where `2W+128` gained more), while raising loss on 5283 (bands 1 and 2); on `suffix_b0`, `2W` raised loss in all six measured sample-band pairs.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `aa827a4` using `python -I -B tools/same_field_2w_probe.py` (`f835a31722fd36fe3162b12e0af09b9f9e3e5909`) under Python 3.8.10. All seven local CC0 files matched `samples/manifest.csv` by SHA-256:

- 1993 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` (`5240x3912`)
- 5283 `OM System - OM-1 - 16bit (4:3).ORF` `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` (`5220x3912`)
- 1995 `Olympus - E-M1MarkII - 16bit (4:3).ORI` `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f` (`5240x3912`)
- 6343 `OM System - OM-5 - 16bit (4:3).ORF` `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` (`5240x3912`)
- 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` (`5240x3912`)
- 3800 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` (`5240x3912`)
- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` (`5220x3912`)

### Exact reproduction (`--phase verification`)

All 12 original band support/endpoint entries (`1993`, `5283`, `1995`, `6343`, bands 0..2) and all 48 model loss/gain comparisons matched `2026-11-20--radialmonster--nominal-2w-heldout-gains` to all nine decimal places:

| ID | Band | Field | Local loss | Gain at 2W | Gain at 2W-128 | Gain at 2W+128 |
|---:|---:|---|---:|---:|---:|---:|
| 1993 | 1 | `q>0` | 0.341991039 | +0.000816817 | +0.000059159 | -0.000013832 |
| 1993 | 1 | `b0` | 0.999997911 | -0.000147428 | -0.000104131 | -0.000052856 |
| 1993 | 2 | `q>0` | 0.235245966 | +0.001270045 | +0.000401799 | +0.000298671 |
| 1993 | 2 | `b0` | 1.000103133 | -0.000092898 | -0.000118405 | -0.000059979 |
| 5283 | 1 | `q>0` | 0.991113763 | -0.000009694 | -0.000148241 | -0.000102629 |
| 5283 | 1 | `b0` | 0.998786197 | -0.000111510 | -0.000136125 | -0.000097534 |
| 5283 | 2 | `q>0` | 0.989153971 | -0.000073312 | -0.000039761 | -0.000063523 |
| 5283 | 2 | `b0` | 0.998734145 | -0.000122947 | -0.000131587 | -0.000083458 |
| 1995 | 2 | `q>0` | 0.365945109 | +0.000551154 | -0.000035245 | -0.000100117 |
| 1995 | 2 | `b0` | 1.000040060 | -0.000087230 | -0.000008197 | -0.000119967 |
| 6343 | 2 | `q>0` | 0.844426780 | +0.000140729 | -0.000072114 | +0.000224294 |
| 6343 | 2 | `b0` | 0.999677057 | -0.000149205 | -0.000070637 | -0.000038312 |

### Extension to three additional public CC0 bodies (`3588`, `3800`, `7262`, bands 1 and 2)

Retained / candidate targets / exclusive bit endpoints:
- 3588: band 0 `251535 / 251536 / 1595569`, band 1 `251536 / 251536 / 3192183`, band 2 `251536 / 251536 / 4790340`
- 3800: band 0 `251532 / 251536 / 1725196`, band 1 `251536 / 251536 / 3450828`, band 2 `251536 / 251536 / 5177794`
- 7262: band 0 `242211 / 251576 / 1790936`, band 1 `242422 / 251576 / 3572002`, band 2 `243228 / 251576 / 5338061`

| ID | Band | Field | Local loss | Gain at 2W | Gain at 2W-128 | Gain at 2W+128 |
|---:|---:|---|---:|---:|---:|---:|
| 3588 | 1 | `q>0` | 0.379124790 | +0.000488535 | +0.000004271 | -0.000215604 |
| 3588 | 1 | `b0` | 1.000112618 | -0.000079669 | -0.000025984 | -0.000107030 |
| 3588 | 2 | `q>0` | 0.398138473 | +0.000480114 | -0.000074858 | -0.000187716 |
| 3588 | 2 | `b0` | 1.000138725 | -0.000073756 | -0.000047568 | -0.000065851 |
| 3800 | 1 | `q>0` | 0.953931200 | -0.000078764 | -0.000083106 | -0.000063682 |
| 3800 | 1 | `b0` | 0.998991105 | -0.000087237 | -0.000137841 | -0.000100131 |
| 3800 | 2 | `q>0` | 0.956595664 | -0.000110245 | -0.000074688 | -0.000083252 |
| 3800 | 2 | `b0` | 0.998786818 | -0.000069827 | -0.000120064 | -0.000116478 |
| 7262 | 1 | `q>0` | 0.825180402 | +0.000063376 | -0.000039711 | +0.000061039 |
| 7262 | 1 | `b0` | 0.998839259 | -0.000078447 | -0.000062137 | -0.000133923 |
| 7262 | 2 | `q>0` | 0.801082596 | +0.000157367 | +0.000094355 | +0.000158873 |
| 7262 | 2 | `b0` | 0.998826656 | -0.000105337 | -0.000127947 | -0.000109315 |

Limits: as in the original finding, these results describe only the tested fixed offsets, fields, and bands under the candidate `q+stop+5` parse, and do not establish physical row alignment or a codec.

## Reproduce

At `aa827a4` (`tools/same_field_2w_probe.py` at `f835a31722fd36fe3162b12e0af09b9f9e3e5909`), run the exact verification phase on the four original files:

    python -I -B tools/same_field_2w_probe.py --phase verification --sample 1993 PATH1993 --sample 5283 PATH5283 --sample 1995 PATH1995 --sample 6343 PATH6343

For the three additional bodies (`3588`, `3800`, `7262`), call `same_field_2w_probe.measure(tokens, w, band_index)` for bands `0, 1, 2` and `same_field_2w_probe.pair(res['0'], res[b], w)` for bands `1` and `2`.
