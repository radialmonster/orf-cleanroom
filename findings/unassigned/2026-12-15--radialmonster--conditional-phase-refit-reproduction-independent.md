# Independent reproduction of conditional phase and period refit controls (#512)

Author: @radialmonster
Verified by: @ruedbi
Lead: #512
Variant: unassigned
Reproduces: 2026-10-27--radialmonster--conditional-phase-refit-reproduction
Builds on: #144, 2026-10-27--radialmonster--common-interval-phase-reproduction, 2026-10-27--radialmonster--conditional-phase-refit-reproduction

## Claim

Independent verification by a second person (`@ruedbi`) using `tools/token_phase_rotation_control.py` at `c8c45b0e7e16951ee9839c2acb6d965859b1dc10` reproduces every exact rational joint contrast, fixed-stride contrast, joint-minus-fixed difference, head/rest count, tie count, undefined count, and circular-rotation reference rank on the two original E-M1 Mark II files (`1995`, `1998`) and on the prior verification's third E-M1 Mark II file (`1997`, including all 16 exact rational replicate differences). Extending the identical unchanged protocol to two additional 5240-wide public CC0 bodies (`3588` E-M5 Mark III and `6343` OM-5) yields `16/16` and `5/16` circular-rotation references at least as large as the observed joint-minus-fixed difference, confirming that `0/16` does not generalize across 5240-wide bodies. These remain descriptive comparisons under a fixed block-rotation procedure, not calibrated significance, physical row evidence, or proof of a period change.

## Original evidence

Finding `2026-10-27--radialmonster--conditional-phase-refit-reproduction` (self-verified for lead `#512`) ran `tools/token_phase_rotation_control.py` at `c8c45b0e7e16951ee9839c2acb6d965859b1dc10` (q capped at 40, anchor `10480000`, candidate strides `5176..5304`, all phases, 100 training rows, head `32`, common test interval `[11021008, 11538608)`, 16 circular block-rotation replicates seeded with `random.Random(20261027)` per file):

- `1995` (`8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f`): joint `(5246, 1618; 8634943/50928768)`, fixed `(5240, 2720; 617363/4629888)`, difference `307325/8488128`, references `>=` observed `2/16` (0 ties, 0 undefined; 3168 head, 514432 rest).
- `1998` (`4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71`): joint `(5245, 2006; 157195/1591524)`, fixed `(5240, 3025; 1865455/16976256)`, difference `-566125/50928768`, references `>=` observed `10/16` (0 ties, 0 undefined; 3168 head, 514432 rest).
- `1997` (`89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a`): joint `(5246, 1756; 308089/2122032)`, fixed `(5240, 2828; 686779/5658752)`, difference `404375/16976256`, references `>=` observed `0/16` (0 ties, 0 undefined; 3168 head, 514432 rest), plus 16 exact rational replicate differences.

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `ecb871ef24769883efb87b584f80850d3b1e06fd`, with `tools/token_phase_rotation_control.py` byte-identical to `c8c45b0e7e16951ee9839c2acb6d965859b1dc10`). All five local CC0 files matched their `samples/manifest.csv` SHA-256 digests before running. `python -I -B tools/test_token_phase_rotation_control.py` passed `7/7` tests.

### Exact reproduction of all three E-M1 Mark II files (`1995`, `1998`, `1997`)

Every selected stride, phase, head/rest token count, exact rational contrast, exact rational joint-minus-fixed difference, tie count, undefined count, and circular-rotation rank matched `2026-10-27--radialmonster--conditional-phase-refit-reproduction` identically:

| Public ID and name | SHA-256 | Joint (S, phase; contrast; head/rest) | Fixed (S, phase; contrast) | Observed difference | Refs >= obs (ties, undef) |
| --- | --- | --- | --- | --- | --- |
| 1995, Olympus - E-M1MarkII - 16bit (4:3).ORI | `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f` | 5246, 1618; `8634943/50928768`; 3168/514432 | 5240, 2720; `617363/4629888` | `307325/8488128` | `2/16` (0, 0) |
| 1998, Olympus - E-M1MarkII - 16bit (4:3).ORF | `4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71` | 5245, 2006; `157195/1591524`; 3168/514432 | 5240, 3025; `1865455/16976256` | `-566125/50928768` | `10/16` (0, 0) |
| 1997, Olympus - E-M1MarkII - 16bit (4:3).ORI | `89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a` | 5246, 1756; `308089/2122032`; 3168/514432 | 5240, 2828; `686779/5658752` | `404375/16976256` | `0/16` (0, 0) |

On `1997`, all 16 signed replicate differences (replicates `0..15`) matched the original table exactly: `-572652349/68223328800`, `-16175/2122032`, `16175/900312`, `80875/25208736`, `23875294679/4457812039296`, `-16175/771648`, `-207864809/64605971584`, `170548528487/13373436117888`, `-16175/6366096`, `-115988072197/3343359029472`, `-26553082363/810460862400`, `14691172361/818679945600`, `-1148425/50928768`, `-472834773863/13373436117888`, `-888197707/40933997280`, `-145575/5658752`.

### Extension to two additional 5240-wide bodies (`3588` E-M5 Mark III, `6343` OM-5)

Running the exact same fixed-anchor protocol (`--replicates 16`, strides `5176..5304`, nominal stride `5240`, anchor `10480000`, seed `20261027`) on two additional 5240x3912 public CC0 bodies not used in `#512` gives:

| Public ID and name | SHA-256 | Joint (S, phase; contrast; head/rest) | Fixed (S, phase; contrast) | Observed difference | Refs >= obs (ties, undef) |
| --- | --- | --- | --- | --- | --- |
| 3588, OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | 5303, 1197; `-3770857/12604368`; 3136/514464 | 5240, 1616; `-807263/16976256` | `-373888846157/1485937346432` | `16/16` (0, 0) |
| 6343, OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | 5296, 2329; `65189/12604368`; 3136/514464 | 5240, 1199; `-111269/50417472` | `16175/2192064` | `5/16` (0, 0) |

On `3588`, the joint fit selects `S = 5303` near the upper edge of the fixed `5176..5304` search band, yields a negative common-interval contrast (`-0.299171`), and falls below all 16 circular-rotation replicates (`16/16`). On `6343`, the joint fit selects `S = 5296` with a small positive difference (`+0.007379`), exceeded by `5/16` circular-rotation replicates. On both added bodies, the wider joint stride (`5303`, `5296`) places 98 rather than 99 head windows inside `[11021008, 11538608)`, giving `3136` head and `514464` rest tokens for the joint comparator.

Exact signed replicate differences (`0..15`) for the two extensions:
- `3588`: `-64284508051/1114453009824`, `-19161941223/270153620800`, `113225/4629888`, `-212057755969/6686718058944`, `16175/1414688`, `5307522019/101307607800`, `-65250609169/6686718058944`, `23177010563/818679945600`, `5020021819/818679945600`, `275116439/27688273536`, `436127196187/13373436117888`, `2410075/50928768`, `16175/3601248`, `-2248325/50928768`, `1034727325987/13373436117888`, `-67304185409/1910490873984`.
- `6343`: `-16175/1050364`, `1008003694751/13373436117888`, `-4866019601/557226504912`, `3683200781/636830291328`, `80952316519/3343359029472`, `2895936319/163735989120`, `-16125015737/581453744256`, `-545730923/17055832200`, `-1148425/16976256`, `-60502760027/1114453009824`, `695525/50417472`, `-372025/6366096`, `-29015686967/607883459904`, `111781807217/4457812039296`, `16175/4629888`, `-210275/2400832`.

Limitations: all caveats of `2026-10-27--radialmonster--conditional-phase-refit-reproduction` remain in force. Both `3588` and `6343` are previously studied public CC0 files; the 16-replicate block-rotation control introduces block seams, privileges the 5240-token partition, and does not establish exchangeability, statistical significance, physical rows, escape syntax, or a codec.

## Reproduce

At repo commit `ecb871ef24769883efb87b584f80850d3b1e06fd` (`tools/token_phase_rotation_control.py` unchanged since `c8c45b0e7e16951ee9839c2acb6d965859b1dc10`), run the self-test and invoke the tool on the five hash-verified public CC0 files:

```sh
python -I -B tools/test_token_phase_rotation_control.py
python -I -B tools/token_phase_rotation_control.py --sample 1995 'Olympus - E-M1MarkII - 16bit (4:3).ORI' 8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f "$FILE1995" --replicates 16
python -I -B tools/token_phase_rotation_control.py --sample 1998 'Olympus - E-M1MarkII - 16bit (4:3).ORF' 4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71 "$FILE1998" --replicates 16
python -I -B tools/token_phase_rotation_control.py --sample 1997 'Olympus - E-M1MarkII - 16bit (4:3).ORI' 89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a "$FILE1997" --replicates 16
python -I -B tools/token_phase_rotation_control.py --sample 3588 'OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF' 24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226 "$FILE3588" --replicates 16
python -I -B tools/token_phase_rotation_control.py --sample 6343 'OM System - OM-5 - 16bit (4:3).ORF' ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7 "$FILE6343" --replicates 16
```
