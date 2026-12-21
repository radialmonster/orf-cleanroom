# E-M1 Mark II payload dimensions and literal MakerNote values (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #903
Variant: container
Reproduces: 2026-11-20--radialmonster--em1-ii-literal-active-area-tags
Builds on: #11, #163, 2026-11-20--radialmonster--em1-ii-literal-active-area-tags

## Claim

Independent reproduction of `2026-11-20--radialmonster--em1-ii-literal-active-area-tags` (lead #903) by a different contributor (`@ruedbi`) reproduces all six E-M1 Mark II declared payload dimensions, literal MakerNote `0x0614/0x0615` active dimensions, border differences, and `0x0637` tuples identically (`5240x3912`, `5184x3888`, `[2607, 5183, 1959, 3887]` on normal 1993/1995/1997/1998; `10400x7792`, `10368x7776`, `[4104, 8159, 3084, 6119]` on High Res 1994/1996). Extending `tools/orf_active_area.py` to eight additional public CC0 files across seven additional bodies (E-M5 Mark III 3588, E-M1 Mark III 3800 and High Res 3801, OM-1 5283, OM-5 6343, OM-1 Mark II 7262, OM-3 7796, and OM-5 Mark II 8549) shows that all seven normal-mode bodies repeat the exact same `5184x3888` active area and `[2607, 5183, 1959, 3887]` tuple (with `56x24` borders on 5240-wide bodies and `36x24` borders on 5220-wide OM-1/OM-1 Mark II/OM-3), while High Res 3801 gives `8200x6132`, active `8160x6120`, border `40x12`, and `[5215, 10367, 3919, 7775]`, whose conditional inclusive spans (`5153x3857`) also differ from half of `8160x6120` (`4080x3060`) on both axes.

## Original evidence

See `2026-11-20--radialmonster--em1-ii-literal-active-area-tags` (lead #903, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/orf_active_area.py`). Under the conditional inclusive left/right/top/bottom reading, neither normal (`2577x1929` vs `2592x1944`) nor High Res (`4056x3036` vs `5184x3888`) spanned half of `0x0614/0x0615` on either axis.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `151ad72` using `python -I -B tools/orf_active_area.py` (`d0f625f`, with `--self-test` passing 3/3 checks) under Python 3.8.10. All 14 local CC0 files matched `samples/manifest.csv` by SHA-256:

- Original six E-M1 Mark II inputs (`1993`, `1995`, `1997`, `1996`, `1998`, `1994`): identical SHA-256 digests and public names to `2026-11-20--radialmonster--em1-ii-literal-active-area-tags`.
- Eight additional public CC0 inputs across seven bodies:
  - 3588 `OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF` `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
  - 3800 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
  - 3801 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c`
  - 5283 `OM System - OM-1 - 16bit (4:3).ORF` `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b`
  - 6343 `OM System - OM-5 - 16bit (4:3).ORF` `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`
  - 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
  - 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
  - 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`

### Exact reproduction (6 original files) and 7-body extension (8 files)

| IDs | Model / mode | Payload | Active 0x0614/0x0615 | Border | Literal 0x0637 | Conditional inclusive spans | Half of active |
|---|---|---|---|---|---|---|---|
| 1993, 1995, 1997, 1998 | E-M1MarkII normal (orig) | 5240x3912 | 5184x3888 | 56x24 | 2607, 5183, 1959, 3887 | 2577x1929 | 2592x1944 |
| 1994, 1996 | E-M1MarkII High Res (orig) | 10400x7792 | 10368x7776 | 32x16 | 4104, 8159, 3084, 6119 | 4056x3036 | 5184x3888 |
| 3588, 3800, 6343, 8549 | E-M5 III / E-M1 III / OM-5 / OM-5 II (ext) | 5240x3912 | 5184x3888 | 56x24 | 2607, 5183, 1959, 3887 | 2577x1929 | 2592x1944 |
| 5283, 7262, 7796 | OM-1 / OM-1 II / OM-3 (ext) | 5220x3912 | 5184x3888 | 36x24 | 2607, 5183, 1959, 3887 | 2577x1929 | 2592x1944 |
| 3801 | E-M1MarkIII High Res (ext) | 8200x6132 | 8160x6120 | 40x12 | 5215, 10367, 3919, 7775 | 5153x3857 | 4080x3060 |

All six original rows match `2026-11-20--radialmonster--em1-ii-literal-active-area-tags` identically, and the conditional inclusive-span half-dimension test fails on both axes across all 14 files.

Limits: as in the original finding, tag semantics, coordinate convention, and physical crop origin remain open.

## Reproduce

At `151ad72` (`tools/orf_active_area.py` at `d0f625f`), run:

    python -I -B tools/orf_active_area.py --self-test
    python -I -B tools/orf_active_area.py FILE_1993 FILE_1995 FILE_1997 FILE_1996 FILE_1998 FILE_1994 FILE_3588 FILE_3800 FILE_3801 FILE_5283 FILE_6343 FILE_7262 FILE_7796 FILE_8549
