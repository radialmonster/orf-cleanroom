# MakerNote-relative JPEG locator on Olympus and OM System files (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #916
Variant: container
Reproduces: 2026-11-21--radialmonster--maker-note-relative-jpeg-locator
Builds on: #155, #907, #912, 2026-11-20--radialmonster--preview-maker-note-length-correspondence, 2026-11-21--radialmonster--maker-note-relative-jpeg-locator

## Claim

Independent reproduction of `2026-11-21--radialmonster--maker-note-relative-jpeg-locator` (lead #916) by a different contributor (`@ruedbi`) reproduces the exact `0x2020/0x0101` + `0x2020/0x0102` MakerNote-relative JPEG extent match on all four discovery E-M1 Mark II and III files (`1994`, `1995`, `3800`, `3802`, all offset `52,224` with exact marker-bounded lengths) and the `maker_header` unresolved outcome on OM System extensions `6343` and `5283` (exit status 1). Extending `tools/preview_relative_locator.py` to six additional public CC0 files not used in lead #916 confirms the exact same split: Olympus files `1993`, `1996`, E-M5 Mark III `3588`, and E-M1 Mark III High Res `3801` all give exact extent matches at `52,224`, while OM System OM-1 Mark II `7262` and OM-3 `7796` remain unresolved (`maker_header`).

## Original evidence

See `2026-11-21--radialmonster--maker-note-relative-jpeg-locator` (lead #916, opened and self-verified by `@radialmonster` on 2026-11-21 using `tools/preview_relative_locator.py` at `19d69be`). Discovery identified `0x0101` as the sole common `0x2020` relative-start tag matching `scanner_start - maker_start`, with exact extent matches on 1994/1995/3800/3802 and `maker_header` unresolved on 6343 and 5283.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `d19cb71` using `python -I -B tools/preview_relative_locator.py` (`19d69be9bdb6a04237317cdcfd9a7d02908c2754`) under Python 3.8.10. All twelve local CC0 files matched `samples/manifest.csv` by SHA-256:

- Original six inputs (`1994`, `1995`, `3800`, `3802`, `6343`, `5283`): identical SHA-256 digests and public names to `2026-11-21--radialmonster--maker-note-relative-jpeg-locator`.
- Six additional public CC0 inputs:
  - 1993 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8`
  - 1996 `Olympus - E-M1MarkII - 16bit (4:3).ORF` `eeb589558062114c1f4db00c2341eac6741fb345be871a40f3428600f84a95a2`
  - 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
  - 3801 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c`
  - 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
  - 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`

### Exact reproduction (`--phase discovery` / `--phase verification`) and six-file extension

Frozen discovery candidate list: `['0x101']` (`257`), verification exit status `1` (expected due to unresolved OM System headers):

| ID | Role / Model | Derived / selected offset | Derived / selected length | Outcome |
|---:|---|---:|---:|---|
| 1994 | orig E-M1MarkII | 52224 | 1174738 | `match` / `exact_extent` |
| 1995 | orig E-M1MarkII | 52224 | 1054035 | `match` / `exact_extent` |
| 3800 | orig E-M1MarkIII | 52224 | 970691 | `match` / `exact_extent` |
| 3802 | orig E-M1MarkIII | 52224 | 958486 | `match` / `exact_extent` |
| 6343 | orig OM-5 | Unresolved | Unresolved | `unknown` / `maker_header` |
| 5283 | orig OM-1 | Unresolved | Unresolved | `unknown` / `maker_header` |
| 1993 | ext E-M1MarkII | 52224 | 962726 | `match` / `exact_extent` |
| 1996 | ext E-M1MarkII | 52224 | 1173671 | `match` / `exact_extent` |
| 3588 | ext E-M5MarkIII | 52224 | 978222 | `match` / `exact_extent` |
| 3801 | ext E-M1MarkIII | 52224 | 933606 | `match` / `exact_extent` |
| 7262 | ext OM-1MarkII | Unresolved | Unresolved | `unknown` / `maker_header` |
| 7796 | ext OM-3 | Unresolved | Unresolved | `unknown` / `maker_header` |

All six original rows match `2026-11-21--radialmonster--maker-note-relative-jpeg-locator` identically.

Limits: as in the original finding, this historical `OLYMPUS\0` header rule leaves OM System headers unresolved (addressed separately in #938/#946), and physical preview-to-raw registration remains open.

## Reproduce

At `d19cb71` (`tools/preview_relative_locator.py` at `19d69be9bdb6a04237317cdcfd9a7d02908c2754`), run:

    python -I -B tools/preview_relative_locator.py --phase discovery --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802 > DISCOVERY_JSON
    python -I -B tools/preview_relative_locator.py --phase verification --frozen DISCOVERY_JSON --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802 --sample 6343 FILE6343 --sample 5283 FILE5283

For the six additional files (`1993`, `1996`, `3588`, `3801`, `7262`, `7796`), call `preview_relative_locator.check(open(path, "rb").read(), [0x0101])`.
