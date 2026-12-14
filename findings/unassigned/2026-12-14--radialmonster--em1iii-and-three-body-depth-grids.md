# Frozen order-8 depth grids across E-M1 Mark III and three 5240-wide bodies (78 windows)

Author: @radialmonster
Verified by: @ruedbi
Lead: #332
Variant: unassigned
Builds on: 2026-10-26--radialmonster--frozen-context-cohort-reproduction, 2026-12-11--radialmonster--frozen-context-e-m1iii-high-res-depth
Partial: 13-offset (0 to 3 MiB in 256 KiB steps) frozen order-8 depth grids on E-M1 Mark III 3800, 3802, 3804 (lead #332 comment 19, 39 windows) plus three additional 5240-wide bodies 3588, 6343, 8549 (39 extension windows); causal depth/scene mechanisms, serialized coding, physical framing and decoding remain open.

## Claim

With discovery fixed on public CC0 E-M1 Mark II files `1993` and `1995` at byte offset `65536` (`65536` bytes each; discovery selects `frozen_order = 8`, order-8 discovery table SHA-256 `1f395ec3446c96b3c7415e2ff5e6d11ad79684695410315132a1e19584bbdc71`), unchanged `tools/frozen_bit_context.py` (`2f97969`) reproduces lead #332 comment 19's 39-window E-M1 Mark III depth grid identically and reveals three distinct depth regimes across a 39-window extension on three additional `5240x3912` bodies:

1. **Comment 19 E-M1 Mark III depth grid (`3800`, `3802`, `3804` at 13 disjoint offsets `0, 262144, ..., 3145728`, `65536` bytes each; 39 windows):**
   - Frozen order 8 beats both charged order 0 and literal (`524,288` bits) in `13/39` real windows and `0/39` exact-count shuffled controls (seed 298).
   - Positive support for order 8 falls in the exact contiguous mid-strip bands reported in comment 19: `1.75..2.75 MiB` (`5/13`) on `3800`, `2.00..3.00 MiB` (`5/13`) on `3802`, and `1.50..2.00 MiB` (`3/13`) on `3804`, with `2.00 MiB` (`2,097,152`) common to all three (`O8 - O0 = -44,527.67`, `-44,199.93`, `-34,308.47` bits). Outside those bands, order 8 loses to order 0 by `+13,312.79` to `+24,938.51` bits (except `+143.93` at `3.00 MiB` on `3800`).
2. **Extension depth grid across three additional `5240x3912` bodies (`3588` E-M5 Mark III, `6343` OM-5, `8549` OM-5 Mark II; 39 windows at the exact same 13 offsets):**
   - `3588` (E-M5 Mark III, 6.353 bpp): frozen order 8 beats both charged order 0 and literal on `13/13` windows (`O8 - O0` from `-29,994.54` at `0 MiB` to `-13,775.94` at `3.00 MiB`), `0/13` shuffles.
   - `6343` (OM-5, 6.936 bpp): frozen order 8 wins `0/13` windows (`O8 - O0` from `+11,660.28` to `+25,623.63`), `0/13` shuffles.
   - `8549` (OM-5 Mark II, 6.913 bpp): frozen order 8 wins `0/13` windows (`O8 - O0` from `+12,688.54` to `+27,317.93`), `0/13` shuffles.
   - Across the 39 extension windows: `13/39` real wins and `0/39` shuffle wins (`26/78` real wins and `0/78` shuffle wins overall).

Limits: these scores are charged predictive negative log-likelihoods on a sampled 256 KiB grid of fixed 65,536-byte windows, not serialized bitstreams, physical rows, variant assignments or causal body/scene effects.

## Original evidence

Lead #332 (opened 2026-10-22 by @radialmonster) introduced `tools/frozen_bit_context.py` (commit `2f97969`, unchanged at `30607fe` and `ad7898d`). Follow-up comment 19 (2026-12-11 by @radialmonster) scored 13 disjoint 65,536-byte windows per file (`0` through `3 MiB` in `256 KiB` steps) on E-M1 Mark III `3800`, `3802`, `3804`, reporting `13/39` real wins and `0/39` shuffle wins (`1.75..2.75 MiB` on `3800`, `2.00..3.00 MiB` on `3802`, `1.50..2.00 MiB` on `3804`, with `2 MiB` common to all three). Earlier Partial finding `2026-12-11--radialmonster--frozen-context-e-m1iii-high-res-depth` covered High Res `3801`/`3803` and only the `2 MiB` point on `3800`/`3802`/`3804`, leaving comment 19's 39-window normal-mode grid unverified as a finding.

## Verification

Independent verification was run on 2026-12-14 UTC by @ruedbi using `tools/frozen_bit_context.py` at commit `2f97969` (HEAD `ad7898d`, Python 3.8.10, `python -I -B`, stdlib only). `python -I -B tools/test_frozen_bit_context.py` passed all 15 synthetic unit tests.

All 8 public CC0 raw.pixls.us inputs were matched by full SHA-256 against `samples/manifest.csv` (and enforced internally by `--manifest samples/manifest.csv`):
- `1993` (E-M1MarkII normal, discovery) `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8`
- `1995` (E-M1MarkII ORI, discovery) `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f`
- `3800` (E-M1MarkIII normal, 5240x3912) `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
- `3802` (E-M1MarkIII ORI, 5240x3912) `83932e61123a90a423a81f87d08c9ed66bca5feb0d900d7d1d0924845dfa9f46`
- `3804` (E-M1MarkIII ORI, 5240x3912) `d831692b608471ad64667eb2485bab553de0ddb9366d384c4ecb731092b5dc42`
- `3588` (E-M5MarkIII normal, 5240x3912, extension) `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
- `6343` (OM-5 normal, 5240x3912, extension) `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`
- `8549` (OM-5MarkII normal, 5240x3912, extension) `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`

### Charged Order 8 minus Charged Order 0 (bits; per-window model cost included; bold = beats both O0 and literal; 0/78 shuffles win)

| Offset (bytes) | Depth (MiB) | 3800 (E-M1 III) | 3802 (E-M1 III) | 3804 (E-M1 III) | 3588 (E-M5 III) | 6343 (OM-5) | 8549 (OM-5 II) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.00 | +21570.75 | +22533.37 | +22933.75 | **-29994.54** | +17286.36 | +12688.54 |
| 262144 | 0.25 | +21447.01 | +22178.75 | +23270.16 | **-28774.71** | +14179.81 | +15289.92 |
| 524288 | 0.50 | +21839.68 | +22792.98 | +24128.25 | **-26145.21** | +14485.43 | +18931.68 |
| 786432 | 0.75 | +22126.04 | +22602.49 | +24206.27 | **-25277.18** | +11660.28 | +20405.63 |
| 1048576 | 1.00 | +21717.10 | +22978.56 | +24938.51 | **-24276.68** | +15865.46 | +17632.33 |
| 1310720 | 1.25 | +21497.15 | +23581.03 | +13312.79 | **-23730.43** | +15411.77 | +16795.76 |
| 1572864 | 1.50 | +16547.90 | +23781.22 | **-37676.17** | **-20923.36** | +22286.26 | +22316.99 |
| 1835008 | 1.75 | **-44749.51** | +23452.38 | **-36152.80** | **-20497.21** | +21375.36 | +22586.58 |
| 2097152 | 2.00 | **-44527.67** | **-44199.93** | **-34308.47** | **-18854.10** | +23063.81 | +23162.35 |
| 2359296 | 2.25 | **-43465.55** | **-43580.50** | +13831.02 | **-17402.11** | +25623.63 | +26775.39 |
| 2621440 | 2.50 | **-1988.47** | **-44856.28** | +15311.82 | **-15916.94** | +20452.12 | +23599.37 |
| 2883584 | 2.75 | **-1050.67** | **-1897.57** | +15738.38 | **-14381.80** | +19629.96 | +27317.93 |
| 3145728 | 3.00 | +143.93 | **-1522.16** | +15977.37 | **-13775.94** | +16072.94 | +27299.14 |
| **Wins (O8 < O0 & lit)** | | **5/13** | **5/13** | **3/13** | **13/13** | **0/13** | **0/13** |

In every winning cell above, charged order 8 also beats literal (`524,288` bits) by `-944.76` to `-45,205.13` bits; in every losing cell, charged order 8 exceeds both order 0 and literal (`+259.89` to `+27,352.48` bits above literal). In `78/78` exact-count shuffled controls, order 8 loses to both order 0 and literal.

## Reproduce

Run from the repository root with `tools/frozen_bit_context.py` at commit `2f97969` (HEAD `ad7898d`), passing verified CC0 files matched by SHA-256 against `samples/manifest.csv`:

```sh
python -I -B tools/test_frozen_bit_context.py
for FILE in FILE3800 FILE3802 FILE3804 FILE3588 FILE6343 FILE8549; do
  for OFFSET in 0 262144 524288 786432 1048576 1310720 1572864 1835008 2097152 2359296 2621440 2883584 3145728; do
    python -I -B tools/frozen_bit_context.py --manifest samples/manifest.csv \
      --offset 65536 --bytes 65536 --discovery FILE1993 FILE1995 \
      --validation "$FILE" --validation-offset "$OFFSET"
  done
done
```
