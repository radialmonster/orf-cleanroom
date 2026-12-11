# Manifest mode stays rank redundant in a 34-file five-body design

Author: @radialmonster
Verified by: @radialmonster
Lead: #318
Variant: container
Builds on: 2026-12-11--radialmonster--expanded-metadata-design-rank
Partial: exact rank replay and a fixed five-body public metadata cohort, including the mode redundancy

## Claim

The 12-file design still has rank 11 over 15 columns and saturates its 11 observed design cells. A public 34-file variable-size roster spanning five bodies has rank 12 over 13 columns and 23 observed cells. Removing the manifest mode column preserves rank on both rosters.

## Original evidence

Lead #318 measured the original frozen 12 file IDs with `tools/cohort_design_audit.py` at `0dc8abc988844867ee7dff8fd1172ef505773834`. It reported rank 11, nullity 4 and body/mode/geometry/extension rank increments of 2/0/3/1.

## Verification

Fresh Cloud measurement after publication, by the same account, at `30607fe7e051dc80dbb6ec424410123cda00f56b`. The manifest SHA-256 was `23eeff28098d170355e7c60ad3424ec299965a724850845b45d3987dc11755d8`. The predeclared second roster included all variable-size public CC0 manifest records matching the exact model strings for anchors 1993, 5283, 7262, 6343 and 7796. It retained ten of the original IDs and added 24. The 34 IDs had distinct recorded SHA-256s and no conflicting audited identity or size-class rows.

| Roster | Files | Full rank / columns | Full observed cells | Rank / columns after removing manifest mode |
| --- | ---: | --- | ---: | --- |
| Original | 12 | 11/15 | 11 | 11/14 |
| Five-body variable-size | 34 | 12/13 | 23 | 12/12 |

The five-body design increments were 4/0/5/1 for body, manifest mode, geometry and extension. Its remaining alias is the normal indicator equalling the sum of the 5220×3912 and 5240×3912 geometry indicators. Twenty records have normal labels and fourteen have High Res labels. This is metadata support. The audit neither established capture independence nor tested feature effects. No raw bytes were opened.

## Reproduce

At the pinned commit, run the unchanged public manifest audit for each fixed roster:

```sh
python -I -B tools/test_cohort_design_audit.py
python -I -B tools/cohort_design_audit.py --manifest samples/manifest.csv --ids 1799 2151 1993 1994 1995 1996 5283 5284 7262 7267 6343 6344
python -I -B tools/cohort_design_audit.py --manifest samples/manifest.csv --ids 1993 1994 1995 1996 1997 1998 5283 5284 5285 5286 5287 6343 6344 6345 6346 6347 7262 7263 7264 7265 7266 7267 7268 7269 7270 7796 7797 7798 7799 7800 7801 7802 7803 7804
```

Use the tool's full-design and omit-mode exact-rank reports. This requires only committed public metadata.
