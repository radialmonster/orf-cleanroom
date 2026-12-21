# Body-label holdout comparison on the frozen cohort (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #329
Variant: unassigned
Reproduces: 2026-10-27--radialmonster--body-label-holdout-reproduction
Builds on: #299, #307, #317, 2026-10-27--radialmonster--body-label-holdout-reproduction

## Claim

Independent reproduction of `2026-10-27--radialmonster--body-label-holdout-reproduction` (lead #329) by a different contributor (`@ruedbi`) reproduces every leave-one-file-out centroid accuracy and every incorrect-ID list identically on both the frozen ten-file cohort (`bpp 7/10`, `bits 5/10`, `union 6/10`) and the eleven-file cohort adding 1997 (`bpp 8/11`, `bits 5/11`, `union 6/11`). Extending the exact same refit diagnostic to a 17-file seven-body cohort adding two files each from three additional bodies (E-M1 Mark III 3800/3802, OM-3 7796/7797, and OM-5 Mark II 8549/8550) gives `bpp 11/17`, `bits 8/17`, and `union 8/17`: the raw-bit features still do not exceed bits per pixel alone. As in the original finding, these descriptive file-holdout counts establish neither statistical superiority, variant clusters, nor causal body effects.

## Original evidence

See `2026-10-27--radialmonster--body-label-holdout-reproduction` (lead #329, opened and self-verified by `@radialmonster` on 2026-10-27 using `tools/payload_feature_probe.py` and `tools/body_label_holdout.py`). On the ten-file cohort, incorrect IDs were `5283, 5284, 6344` for `bpp` (`7/10`), `1993, 1995, 5284, 6343, 6344` for `bits` (`5/10`), and `1993, 1995, 5284, 6343` for `union` (`6/10`); adding `1997` gave `bpp 8/11`, `bits 5/11`, and `union 6/11`.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `aa827a4` using `python -I -B tools/payload_feature_probe.py` and `python -I -B tools/body_label_holdout.py` (`5ff948dd61556036f6f2f9d47576c8ebedc138ca`) under Python 3.8.10. All 17 local CC0 files (the 11 original files plus six new-body extension files) matched `samples/manifest.csv` by SHA-256:

- Original 11 inputs (ids 1993, 1994, 1995, 1996, 5283, 5284, 7262, 7267, 6343, 6344, 1997): identical SHA-256 digests and public names to `2026-10-27--radialmonster--body-label-holdout-reproduction`.
- Six additional public CC0 inputs from three new bodies:
  - 3800 `Olympus - E-M1MarkIII - 16bit (4:3).ORF` `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
  - 3802 `Olympus - E-M1MarkIII - 16bit (4:3).ORI` `83932e61123a90a423a81f87d08c9ed66bca5feb0d900d7d1d0924845dfa9f46`
  - 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
  - 7797 `OM System - OM-3 - 16bit (4:3).ORF` `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f`
  - 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`
  - 8550 `OM System - OM-5 Mark II - 16bit (4:3).ORI` `8ebb09fb177f29f88faab15a1b1498182448a4b6d65dc5a2f533d5d5b5de1be0`

### Exact reproduction and seven-body extension

| Cohort | Ablation | Correct | Incorrect IDs |
|---|---|---:|---|
| Frozen 10 (4 bodies) | `bpp` | 7/10 | 5283, 5284, 6344 |
| Frozen 10 (4 bodies) | `bits` | 5/10 | 1993, 1995, 5284, 6343, 6344 |
| Frozen 10 (4 bodies) | `union` | 6/10 | 1993, 1995, 5284, 6343 |
| Original 11 (+1997) | `bpp` | 8/11 | 5283, 5284, 6344 |
| Original 11 (+1997) | `bits` | 5/11 | 1993, 1995, 5284, 6343, 6344, 1997 |
| Original 11 (+1997) | `union` | 6/11 | 1993, 1995, 5284, 6343, 1997 |
| Extension 17 (7 bodies) | `bpp` | 11/17 | 5283, 5284, 6343, 6344, 7796, 7797 |
| Extension 17 (7 bodies) | `bits` | 8/17 | 1993, 1995, 5283, 5284, 6343, 6344, 1997, 7796, 7797 |
| Extension 17 (7 bodies) | `union` | 8/17 | 1993, 1995, 5283, 5284, 6343, 6344, 1997, 7796, 7797 |

Both the 10-file and 11-file ablations match `2026-10-27--radialmonster--body-label-holdout-reproduction` identically. In the 17-file refit adding three further bodies, `bpp` scores `11/17` while `bits` and `union` both score `8/17`.

Limits: as in the original finding, refitting leave-one-file-out centroids on an expanded cohort changes training centroids in every fold, and file holdout is not capture/scene holdout (some ORF/ORI pairs may come from the same shot).

## Reproduce

At `aa827a4` (`tools/payload_feature_probe.py` and `tools/body_label_holdout.py` at `5ff948dd61556036f6f2f9d47576c8ebedc138ca`), run `payload_feature_probe.py --window-bytes 65536 --windows 3` on all 17 hash-matched CC0 files above (saving aggregate JSON to `FEATURES`), then run:

    python -I -B tools/body_label_holdout.py --features FEATURES --manifest samples/manifest.csv --ids 1993 1994 1995 1996 5283 5284 7262 7267 6343 6344
    python -I -B tools/body_label_holdout.py --features FEATURES --manifest samples/manifest.csv --ids 1993 1994 1995 1996 5283 5284 7262 7267 6343 6344 1997
    python -I -B tools/body_label_holdout.py --features FEATURES --manifest samples/manifest.csv --ids 1993 1994 1995 1996 5283 5284 7262 7267 6343 6344 1997 3800 3802 7796 7797 8549 8550
