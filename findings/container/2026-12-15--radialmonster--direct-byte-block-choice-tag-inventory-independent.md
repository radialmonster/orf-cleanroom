# Direct block-choice BYTE tag absent in visited public ORF directories (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #900
Variant: container
Reproduces: 2026-11-20--radialmonster--direct-byte-block-choice-tag-inventory
Builds on: #197, #829, 2026-11-20--radialmonster--direct-byte-block-choice-tag-inventory

## Claim

Independent reproduction of `2026-11-20--radialmonster--direct-byte-block-choice-tag-inventory` (lead #900) by a different contributor (`@ruedbi`) reproduces every visited-IFD count, unvisited MakerNote count, BYTE entry count, out-of-bounds count, and exact-count candidate tally (`0`) across all four original public CC0 files (1993, 1994, 1997, 7265). Extending the exact same `tools/patent_tag_inventory.py` inventory to six additional 8x8-divisible public CC0 bodies not used in lead #900 (E-M5 Mark III 3588, E-M1 Mark III 3800, OM-1 5285, OM-5 6343, OM-3 7799, and OM-5 Mark II 8549) yields the same outcome on all six (`3` visited IFDs, `1` unvisited MakerNote, `1` or `2` in-bounds BYTE entries, `0` exact-count candidates, `outcome = no_compatible`).

## Original evidence

See `2026-11-20--radialmonster--direct-byte-block-choice-tag-inventory` (lead #900, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/patent_tag_inventory.py` at `0c15306`). Across 1993, 1994, 1997, and 7265, each file had 3 visited IFDs, 1 unvisited MakerNote, 1 or 2 in-bounds BYTE entries, and 0 exact-count entries matching either `N = (W/8)*(H/8)` or `floor(N/4)+1`.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `151ad72` using `python -I -B tools/patent_tag_inventory.py` (`0c15306b4b65902369794a8c213ad9e1f20a7eca`) under Python 3.8.10. All ten local CC0 files matched `samples/manifest.csv` by SHA-256:

- Original four inputs (`1993`, `1994`, `1997`, `7265`): identical SHA-256 digests and public names to `2026-11-20--radialmonster--direct-byte-block-choice-tag-inventory`.
- Six additional 8x8-divisible public CC0 inputs:
  - 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
  - 3800 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
  - 5285 `OM System - OM-1 - 16bit (4:3).ORF` `862dda54644400335633578ea3a37912fbe56429f755499fdbcab9e993543874`
  - 6343 `OM System - OM-5 - 16bit (4:3).ORF` `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`
  - 7799 `OM System - OM-3 - 16bit (4:3).ORF` `9da7407d27007320c5bcf4e4d0b8c5c7bb533669cf4fabdf4e6a4b567cf318cc`
  - 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`

### Exact reproduction (`--phase verification`) and six-body extension

| ID | Role | Dimensions | N | Packed bytes | IFDs visited | MakerNotes unvisited | BYTE entries | Out of bounds | Exact-count entries |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1993 | original | 5240x3912 | 320295 | 80074 | 3 | 1 | 1 | 0 | 0 |
| 1994 | original | 10400x7792 | 1266200 | 316551 | 3 | 1 | 1 | 0 | 0 |
| 1997 | original | 5240x3912 | 320295 | 80074 | 3 | 1 | 1 | 0 | 0 |
| 7265 | original | 10400x7792 | 1266200 | 316551 | 3 | 1 | 2 | 0 | 0 |
| 3588 | extension | 5240x3912 | 320295 | 80074 | 3 | 1 | 1 | 0 | 0 |
| 3800 | extension | 5240x3912 | 320295 | 80074 | 3 | 1 | 1 | 0 | 0 |
| 5285 | extension | 10400x7792 | 1266200 | 316551 | 3 | 1 | 2 | 0 | 0 |
| 6343 | extension | 5240x3912 | 320295 | 80074 | 3 | 1 | 2 | 0 | 0 |
| 7799 | extension | 10400x7792 | 1266200 | 316551 | 3 | 1 | 2 | 0 | 0 |
| 8549 | extension | 5240x3912 | 320295 | 80074 | 3 | 1 | 2 | 0 | 0 |

All four original rows match `2026-11-20--radialmonster--direct-byte-block-choice-tag-inventory` identically, and all six additional bodies give `outcome = no_compatible` with zero exact-count BYTE entries. (Normal-mode 5220x3912 OM-1/OM-3 payloads are outside the exact 8x8-divisible grid check because `5220 % 8 != 0`.)

Limits: as in the original finding, private MakerNotes, other tag types, and non-8x8 grids remain outside the visited scope.

## Reproduce

At `151ad72` (`tools/patent_tag_inventory.py` at `0c15306b4b65902369794a8c213ad9e1f20a7eca`), run:

    python -I -B tools/patent_tag_inventory.py --phase verification --sample 1993 FILE_1993 --sample 1994 FILE_1994 --sample 1997 FILE_1997 --sample 7265 FILE_7265

For the six additional bodies (`3588`, `3800`, `5285`, `6343`, `7799`, `8549`), call `patent_tag_inventory.inventory(open(path, "rb").read())`.
