# MakerNote scalar length correspondence on Olympus E-M1/E-M5 files (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #912
Variant: container
Reproduces: 2026-11-20--radialmonster--preview-maker-note-length-correspondence
Builds on: #155, #907, 2026-11-20--radialmonster--preview-outer-tiff-declaration-audit, 2026-11-20--radialmonster--preview-maker-note-length-correspondence

## Claim

Independent reproduction of `2026-11-20--radialmonster--preview-maker-note-length-correspondence` (lead #912) by a different contributor (`@ruedbi`) reproduces all six original E-M1 Mark II and III marker-bounded scanner JPEG lengths, MakerNote envelope containment, sole common length match at `0x2020/0x0102`, zero file-absolute start matches, and `[7, 6, 3]` scalar LONG counts identically. Extending `tools/preview_scalar_correspondence.py` to six additional public CC0 Olympus files not used in lead #912 (E-M1 Mark II 1993, 1996, 1997; E-M5 Mark III 3588; E-M1 Mark III 3803, 3804) confirms the exact same correspondence on all six (`0x2020/0x0102` equals the marker-bounded scanner JPEG length, MakerNote envelope contains the JPEG, and 0 inspected scalars match the absolute start `52,224`).

## Original evidence

See `2026-11-20--radialmonster--preview-maker-note-length-correspondence` (lead #912, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/preview_scalar_correspondence.py` at `b5d2ab9`). Across discovery (1994, 1995, 3800, 3802) and verification (1998, 3801), `0x2020/0x0102` was the sole common scalar LONG matching the marker-bounded JPEG length, every MakerNote envelope contained the JPEG, and 0 checked scalars equaled `52,224`.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `7df6e35` using `python -I -B tools/preview_scalar_correspondence.py` (`b5d2ab9f649d36db242c53f5d2da6a1d86e35504`) under Python 3.8.10. All twelve local CC0 files matched `samples/manifest.csv` by SHA-256:

- Original six inputs (`1994`, `1995`, `3800`, `3802`, `1998`, `3801`): identical SHA-256 digests and public names to `2026-11-20--radialmonster--preview-maker-note-length-correspondence`.
- Six additional public CC0 Olympus files:
  - 1993 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8`
  - 1996 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `eeb589558062114c1f4db00c2341eac6741fb345be871a40f3428600f84a95a2`
  - 1997 `Olympus - E-M1MarkII - 16bit (4:3).ORI` `89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a`
  - 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
  - 3803 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `4ad47518e3766fae6b98f8b18f3aae3c277e5966028e3f2e0d2702bb0f17a3cd`
  - 3804 `Olympus - E-M1MarkIII - 16bit (4:3).ORI` `d831692b608471ad64667eb2485bab553de0ddb9366d384c4ecb731092b5dc42`

### Exact reproduction (`--phase discovery` / `--phase verification`) and six-file extension

Frozen discovery candidate intersection: `{'ifd0': [], 'camera_settings': [258], 'image_processing': []}` (`258 = 0x0102`), matching lead #912 identically.

| ID | Role / Model | Scanner JPEG length | 0x2020/0x0102 equals length | Absolute-start matches | MakerNote envelope |
|---:|---|---:|---|---:|---|
| 1994 | orig E-M1MarkII | 1174738 | Yes | 0 | Contains JPEG |
| 1995 | orig E-M1MarkII | 1054035 | Yes | 0 | Contains JPEG |
| 3800 | orig E-M1MarkIII | 970691 | Yes | 0 | Contains JPEG |
| 3802 | orig E-M1MarkIII | 958486 | Yes | 0 | Contains JPEG |
| 1998 | orig E-M1MarkII | 1061926 | Yes | 0 | Contains JPEG |
| 3801 | orig E-M1MarkIII | 933606 | Yes | 0 | Contains JPEG |
| 1993 | ext E-M1MarkII | 962726 | Yes | 0 | Contains JPEG |
| 1996 | ext E-M1MarkII | 1173671 | Yes | 0 | Contains JPEG |
| 1997 | ext E-M1MarkII | 1054119 | Yes | 0 | Contains JPEG |
| 3588 | ext E-M5MarkIII | 978222 | Yes | 0 | Contains JPEG |
| 3803 | ext E-M1MarkIII | 1243018 | Yes | 0 | Contains JPEG |
| 3804 | ext E-M1MarkIII | 1056123 | Yes | 0 | Contains JPEG |

All six original files report scalar counts `[7, 6, 3]` across `(ifd0, camera_settings, image_processing)` and match `2026-11-20--radialmonster--preview-maker-note-length-correspondence` identically.

Limits: as in the original finding, this checks literal scalar length correspondence on Olympus-header MakerNotes only; relative offset conventions, OM SYSTEM headers, and physical preview-to-raw registration remain outside this tool's scope.

## Reproduce

At `7df6e35` (`tools/preview_scalar_correspondence.py` at `b5d2ab9f649d36db242c53f5d2da6a1d86e35504`), run:

    python -I -B tools/preview_scalar_correspondence.py --phase discovery --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802 > DISCOVERY_JSON
    python -I -B tools/preview_scalar_correspondence.py --phase verification --frozen DISCOVERY_JSON --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802 --sample 1998 FILE1998 --sample 3801 FILE3801

For the six additional Olympus files (`1993`, `1996`, `1997`, `3588`, `3803`, `3804`), call `preview_scalar_correspondence.measure(open(path, "rb").read())`.
