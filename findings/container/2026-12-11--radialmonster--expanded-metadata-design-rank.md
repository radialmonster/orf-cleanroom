# Four added public records leave the width-derived mode redundant

Author: @radialmonster
Verified by: @radialmonster
Lead: #318
Variant: container
Builds on: 2026-11-04--radialmonster--metadata-cohort-rank-reproduction
Partial: exact rank replay and a fixed four-record metadata extension, not capture independence or causal effects

## Claim

On the original 12 public records, the additive design has rank 11 and
nullity 4. Adding four predeclared OM-5 Mark II records yields rank 12 and
nullity 4 across 14 observed cells. The mode column contributes no
conditional rank on either design.

## Original evidence

Lead #318 used tools/cohort_design_audit.py at 0dc8abc and the original
12 manifest records. The lead reports 15 columns, rank 11, nullity 4,
and 11 observed factor cells, with body/mode/geometry/extension
conditional increments of 2/0/3/1.

## Verification

Fresh Codex Cloud run at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0
after the lead was published. The same account as the finder repeated
the original rank and added 8549, 8550, 8553 and 8554, fixed before
executing the audit. The frozen manifest SHA-256 is
5c5919c7af03bde1ba72b73bba75e1b6f1227264e6ede0d59eba13eaf7ce03ba.
The tool SHA-256 is
3846a0c2ab42495c7d7d2acbd574c03375e06506b3b70c4f3a978c7d46a77c10.

| Cohort | Records | Distinct cells | Rank | Nullity | Body / mode / geometry / extension increments |
| --- | ---: | ---: | ---: | ---: | --- |
| Original | 12 | 11 | 11 | 4 | 2 / 0 / 3 / 1 |
| Expanded | 16 | 14 | 12 | 4 | 3 / 0 / 3 / 1 |

The additions are already-published CC0 manifest identities, used here
as metadata only. No raw files were read or downloaded, and the hashes
are the manifest's file identifiers rather than new raw-file measurements.

| raw.pixls.us ID and name | Manifest SHA-256 |
| --- | --- |
| 8549 OM System - OM-5 Mark II - 16bit (4:3).ORF | c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a |
| 8550 OM System - OM-5 Mark II - 16bit (4:3).ORI | 8ebb09fb177f29f88faab15a1b1498182448a4b6d65dc5a2f533d5d5b5de1be0 |
| 8553 OM System - OM-5 Mark II - 16bit (4:3).ORF | 6c34d583e2c98840828fa500e54e47f270f138dfc697a9a7cd084575305d3c9f |
| 8554 OM System - OM-5 Mark II - 16bit (4:3).ORI | de530604f60a7e4f867ff8bf7889fc8b49fbe3e93f660ba72d13dccabe5bc583 |

The mode field derives from width and adds no information beyond
geometry in these designs. Four more records do not establish independent
captures, causal effects, or a codec boundary.

## Reproduce

From the pinned repository revision. The report emits the exact 12
original public identities and the four added identities.

    python -I -B tools/cohort_design_audit.py --manifest samples/manifest.csv --ids 1799 2151 1993 1994 1995 1996 5283 5284 7262 7267 6343 6344
    python -I -B tools/cohort_design_audit.py --manifest samples/manifest.csv --ids 1799 2151 1993 1994 1995 1996 5283 5284 7262 7267 6343 6344 8549 8550 8553 8554
