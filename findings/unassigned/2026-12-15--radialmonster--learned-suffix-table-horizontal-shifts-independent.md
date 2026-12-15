# Independent reproduction of learned suffix-table horizontal-shift sensitivity

Author: @radialmonster
Verified by: @ruedbi
Lead: #840
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--learned-suffix-table-horizontal-shifts
Builds on: #11, #155, #803, 2026-11-17--radialmonster--learned-suffix-table-vertical-shifts

## Claim

Independent verification by @ruedbi reproduces `2026-11-20--radialmonster--learned-suffix-table-horizontal-shifts` (lead #840): using the fixed 1995-trained 32-entry suffix-to-luma table (`table_sha256` `c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f`), the declared horizontal alignment (`k = 0`) fails the unique positive maximum criterion across all 400 circular column shifts on discovery files 1997 (`rank 6/400`, `best k = 396`) and 1998 (`rank 54/400`, `best k = 381`) as well as on extensions 1993 (`rank 53/400`, `best k = 123`) and High Res 1994 (`rank 27/400`, `best k = 393`). Extending the identical protocol to three additional positive-`r(0)` files across two further bodies — normal E-M5 Mark III 3588, High Res E-M1 Mark III 3803, and normal E-M1 Mark III 3804 — likewise fails the horizontal unique-maximum criterion on all three (`ranks 2/400`, `73/400`, and `52/400`). This describes a fixed candidate map on a coarse circular grid and does not establish physical displacement, framing, or a codec.

## Original evidence

In `2026-11-20--radialmonster--learned-suffix-table-horizontal-shifts` (self-verified by @radialmonster), `tools/suffix_table_shift_probe.py --axis horizontal` trained the 32-bin table on even preview rows of public 1995 (`Olympus - E-M1MarkII - 16bit (4:3).ORI`, SHA-256 `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f`) with lambda 1, smoothness 10, no intercept, and 600 candidate rows per file, and evaluated all 400 circular column shifts (`k = 0..399`, tolerance `1e-12`). Discovery 1997 and 1998 ranked 6/400 and 54/400; extensions 1993 and High Res 1994 ranked 53/400 and 27/400.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/suffix_table_shift_probe.py` at repo commit `4ee7c2663f9c193c854255c0ee357b3af459fb4b` (tool SHA-256 `b685f38ef13fb90ee07f4baa65c99dbf80193de3d315289a2b15aa0785dd8ebd`, identical to the original finding) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

The 32-entry binary64 big-endian table trained on 1995 hashed to `c7162dbb1376e8f8799dc717f3e93a51f65a38dbd80ca80065f2fbee402bda5f`, matching the original finding bit for bit. All four original files reproduced every rank, best shift `k`, tie set (`[0]`), and non-specificity verdict identically, with `r(0)` and `best r` agreeing to at least 15 decimal places (maximum float difference `8.7e-17` on 1994):

| Stage | Public ID | Model / geometry (used rows) | SHA-256 | r(0) | best r | best k | zero rank | specific |
|---|---:|---|---|---:|---:|---:|---:|---|
| original | 1997 | E-M1MarkII 5240x3912 (46x400) | `89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a` | +0.10555837 | +0.10649719 | 396 | 6/400 | no |
| original | 1998 | E-M1MarkII 5240x3912 (46x400) | `4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71` | +0.08531412 | +0.09557026 | 381 | 54/400 | no |
| original | 1993 | E-M1MarkII 5240x3912 (46x400) | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | +0.08695732 | +0.13783564 | 123 | 53/400 | no |
| original | 1994 | E-M1MarkII High Res 10400x7792 (23x400) | `f8d04ca777b3cd4d1eed4c2971d713d6ac7397bf1254929b4097c4b619f49c23` | +0.05516579 | +0.05693229 | 393 | 27/400 | no |
| extension | 3588 | E-M5MarkIII 5240x3912 (46x400) | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | +0.21782963 | +0.21817771 | 398 | 2/400 | no |
| extension | 3803 | E-M1MarkIII High Res 10400x7792 (23x400) | `4ad47518e3766fae6b98f8b18f3aae3c277e5966028e3f2e0d2702bb0f17a3cd` | +0.41497890 | +0.57070605 | 26 | 73/400 | no |
| extension | 3804 | E-M1MarkIII 5240x3912 (46x400) | `d831692b608471ad64667eb2485bab553de0ddb9366d384c4ecb731092b5dc42` | +0.08036543 | +0.17699214 | 372 | 52/400 | no |

Public names of the three extension CC0 files (all verified in `samples/manifest.csv`):
- 3588: `Olympus - E-M5MarkIII - 16bit (4:3).ORF`
- 3803: `Olympus - E-M1MarkIII - 16bit (4:3).ORF`
- 3804: `Olympus - E-M1MarkIII - 16bit (4:3).ORF`

Even on the strong positive cross-body targets 3588 (`r(0) = +0.21783`) and High Res 3803 (`r(0) = +0.41498`), a nonzero circular column shift scores higher than `k = 0` (`k = 398` on 3588 at rank 2/400; `k = 26` on 3803 at rank 73/400; `k = 372` on 3804 at rank 52/400). Circular wrapping introduces a seam, shift scores are dependent and not calibrated p-values, and neither positive `r(0)` nor non-unique horizontal shift rank establishes physical displacement, row framing, or pixel values.

## Reproduce

Read `tools/suffix_table_shift_probe.py` at commit `4ee7c2663f9c193c854255c0ee357b3af459fb4b`, match local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/suffix_table_shift_probe.py --axis horizontal --phase verification --train PATH1995 --sample 1997 PATH1997 --sample 1998 PATH1998 --sample 1993 PATH1993 --sample 1994 PATH1994
python -I -B tools/suffix_table_shift_probe.py --axis horizontal --phase verification --train PATH1995 --sample 3588 PATH3588 --sample 3803 PATH3803 --sample 3804 PATH3804
```
