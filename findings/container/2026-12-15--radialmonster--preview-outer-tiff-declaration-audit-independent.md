# Scanner-selected preview extents and outer TIFF declarations (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #907
Variant: container
Reproduces: 2026-11-20--radialmonster--preview-outer-tiff-declaration-audit
Builds on: #155, #313, 2026-10-22--radialmonster--preview-dc-pair-screen-reproduction, 2026-11-20--radialmonster--preview-outer-tiff-declaration-audit

## Claim

Independent reproduction of `2026-11-20--radialmonster--preview-outer-tiff-declaration-audit` (lead #907) by a different contributor (`@ruedbi`) reproduces all six original E-M1 Mark II and III scanner offsets (`52,224`), marker-bounded JPEG lengths (`1,174,738`, `1,054,035`, `970,691`, `958,486`, `1,173,671`, `1,056,123`), dimensions (`3200x2400`), outer IFD counts (`1`), and zero direct TIFF 513/514 pairs (`no_declared_pair`) identically. Extending `tools/preview_ifd_extent_probe.py` to six additional public CC0 bodies not used in lead #907 (E-M5 Mark III 3588, OM-1 5283, OM-5 6343, OM-1 Mark II 7262, OM-3 7796, and OM-5 Mark II 8549) yields the exact same pattern across all six: 3200x2400 scanner-selected preview starting at `52,224` with varying marker-bounded lengths (`919,676` to `1,037,774`), `1` visited outer IFD, and `0` positive 513/514 pairs, disabled offsets, or orphan lengths.

## Original evidence

See `2026-11-20--radialmonster--preview-outer-tiff-declaration-audit` (lead #907, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/preview_ifd_extent_probe.py` at `13d282f`). Across 1994, 1995, 3800, 3802, 1996, and 3804, each file had a 3200x2400 JPEG at offset `52,224`, 1 reached outer IFD, and 0 direct TIFF 513/514 pairs.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `151ad72` using `python -I -B tools/preview_ifd_extent_probe.py` (`13d282faba9066f923dff3757886e44bd645e1fc`) under Python 3.8.10. All twelve local CC0 files matched `samples/manifest.csv` by SHA-256:

- Original six inputs (`1994`, `1995`, `3800`, `3802`, `1996`, `3804`): identical SHA-256 digests and public names to `2026-11-20--radialmonster--preview-outer-tiff-declaration-audit`.
- Six additional public CC0 bodies:
  - 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
  - 5283 `OM System - OM-1 - 16bit (4:3).ORF` `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b`
  - 6343 `OM System - OM-5 - 16bit (4:3).ORF` `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`
  - 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
  - 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
  - 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`

### Exact reproduction (`--phase verification`) and six-body extension

| ID | Role / Model | Scanner offset | Marker-bounded length | Dimensions | Outer IFDs | Positive 513/514 pairs | Classification |
|---:|---|---:|---:|---|---:|---:|---|
| 1994 | orig E-M1MarkII | 52224 | 1174738 | 3200x2400 | 1 | 0 | no_declared_pair |
| 1995 | orig E-M1MarkII | 52224 | 1054035 | 3200x2400 | 1 | 0 | no_declared_pair |
| 3800 | orig E-M1MarkIII | 52224 | 970691 | 3200x2400 | 1 | 0 | no_declared_pair |
| 3802 | orig E-M1MarkIII | 52224 | 958486 | 3200x2400 | 1 | 0 | no_declared_pair |
| 1996 | orig E-M1MarkII | 52224 | 1173671 | 3200x2400 | 1 | 0 | no_declared_pair |
| 3804 | orig E-M1MarkIII | 52224 | 1056123 | 3200x2400 | 1 | 0 | no_declared_pair |
| 3588 | ext E-M5MarkIII | 52224 | 978222 | 3200x2400 | 1 | 0 | no_declared_pair |
| 5283 | ext OM-1 | 52224 | 962481 | 3200x2400 | 1 | 0 | no_declared_pair |
| 6343 | ext OM-5 | 52224 | 1002661 | 3200x2400 | 1 | 0 | no_declared_pair |
| 7262 | ext OM-1MarkII | 52224 | 927479 | 3200x2400 | 1 | 0 | no_declared_pair |
| 7796 | ext OM-3 | 52224 | 919676 | 3200x2400 | 1 | 0 | no_declared_pair |
| 8549 | ext OM-5MarkII | 52224 | 1037774 | 3200x2400 | 1 | 0 | no_declared_pair |

All twelve files have `0` disabled offsets and `0` orphan lengths. All six original rows match `2026-11-20--radialmonster--preview-outer-tiff-declaration-audit` identically.

Limits: as in the original finding, private MakerNotes and nested JPEG Exif remain outside the outer-TIFF scope, and physical preview-to-raw registration remains open.

## Reproduce

At `151ad72` (`tools/preview_ifd_extent_probe.py` at `13d282faba9066f923dff3757886e44bd645e1fc`), run:

    python -I -B tools/preview_ifd_extent_probe.py --phase verification --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802 --sample 1996 FILE1996 --sample 3804 FILE3804

For the six additional bodies (`3588`, `5283`, `6343`, `7262`, `7796`, `8549`), call `preview_ifd_extent_probe.measure(open(path, "rb").read())`.
