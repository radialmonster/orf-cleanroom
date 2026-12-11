# Fixed nominal luma alignment loses to a shift on six additional public captures

Author: @radialmonster
Verified by: @radialmonster
Lead: #351
Variant: V1
Builds on: 2026-10-26--radialmonster--normal-mode-luma-not-vertical-specific, 2026-11-05--radialmonster--normal-mode-luma-not-vertical-specific
Partial: the fixed b2+b4 top-band shift comparison on six additional normal-size public files

## Claim

At least one nonzero circular preview-row shift scores above the nominal unshifted alignment on each of six public normal-size OM-1, OM-5 and OM-3 files. This concerns the declared candidate token grid and preview score.

## Original evidence

#351 ran the nominal-width b2+b4 proxy on four public normal-mode E-M1 Mark II files with the published `tools/token_luma_probe.py` shift null. The original score moved the preview vertically while preserving the proxy and other settings. The later independent verification also measured two High Res controls.

## Verification

A fresh Cloud run after publication, at `30607fe7e051dc80dbb6ec424410123cda00f56b`, fixed the six IDs and measurement before scoring. The input IDs, public names, licences and full SHA-256s matched the pinned manifest and actual file bytes. None of the six IDs was in the lead's original four-file panel.

The unchanged probe used nominal payload width, 300 candidate rows, 63-token smoothing, 20 within-row permutations and the default seed of 1. Each score used the 9,200 paired cells in the top 23 rows of the 400-column preview DC grid. The observed rank includes the unshifted score and all 22 nonzero circular shifts.

| raw.pixls.us ID | Unshifted signed r | Best shifted signed r | Unshifted rank |
| ---: | ---: | ---: | ---: |
| 5283 | +0.00762 | +0.02195 | 16/23 |
| 5286 | +0.01514 | +0.03043 | 14/23 |
| 6345 | −0.01484 | +0.01542 | 23/23 |
| 6347 | −0.02100 | +0.00558 | 9/23 |
| 7798 | −0.00042 | +0.01396 | 11/23 |
| 7804 | +0.00366 | +0.01612 | 8/23 |

The nominal alignment finished first in 0/6 cases. All unshifted scores were within 1.05 within-row shuffle standard deviations of their means at reported precision. Circular shifts and within-row shuffles describe sensitivity under their respective controls. They leave physical alignment and validity on other image bands open.

## Reproduce

From the pinned commit, verify the six public CC0 files by the named raw.pixls.us IDs and pinned manifest SHA-256s, then run:

```sh
python -I -B tools/token_luma_probe.py FILE5283 FILE5286 FILE6345 FILE6347 FILE7798 FILE7804 --rows 300 --window 63 --perms 20 --shift-null
```

Use the default mapping, seed and nominal width. All inputs are public.
