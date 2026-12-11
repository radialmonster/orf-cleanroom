# OM-5 terminal runs against the same-payload byte-boundary reference

Author: @radialmonster
Verified by: @radialmonster
Lead: #87
Variant: unassigned
Builds on: 2026-10-21--radialmonster--compressed-tail-full-cohort-reproduction
Partial: named OM-5 terminal run lengths with a full-payload empirical boundary comparison, not padding or token framing

## Claim

The public 6345 zero-run and 6343 ten-run endpoints repeat. On 6343,
12813 of 17772486 earlier byte boundaries have at least ten trailing
ones. An additional public OM-5 file, 6347, ends with two trailing ones,
and 4280804 of 18379514 earlier boundaries meet or exceed two.

## Original evidence

The corrected #87 whole-payload histogram covers 87 public compressed
files. The published full-cohort reproduction gives 6345 as one of five
zero endings and 6343 as one of two ten-one endings.

## Verification

A fresh Codex Cloud run at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0
after publication repeated the two exact endpoints and used
tools/byte_boundary_tail_probe.py to extend the measurement to every
earlier byte boundary, including runs that cross bytes. The third file
was fixed before execution. These are not three new captures. Every
full-file SHA-256 matched the public CC0 catalogue and manifest.

| ID | Payload bytes | Final run | Earlier equal | Earlier greater | Earlier boundaries |
| --- | ---: | ---: | ---: | ---: | ---: |
| 6345 | 18317443 | 0 | 9280134 | 9037308 | 18317442 |
| 6343 | 17772487 | 10 | 6332 | 6481 | 17772486 |
| 6347 | 18379515 | 2 | 2239393 | 2041411 | 18379514 |

| raw.pixls.us ID and catalogue name | Full SHA-256 |
| --- | --- |
| 6345 OM System - OM-5 - 16bit (4:3).ORI | c8277d133c7ac86c7e4af5787fa06515fef8fe044c1b22209c62704537c48e02 |
| 6343 OM System - OM-5 - 16bit (4:3).ORF | ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7 |
| 6347 OM System - OM-5 - 16bit (4:3).ORI | 062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9 |

All three measure 5240x3912, variable-size, TIFF compression tag 1.
The reference is descriptive and does not assume independent or
exchangeable boundaries. It supplies no calibrated p-value, padding
interpretation, or last-token endpoint. No private data was used.

## Reproduce

From the pinned checkout use S as a new external scratch directory.
Measure only the named inputs after verifying their SHA-256.

    python -I -B tools/pixls_samples.py download "$S" --model OM-5
    sha256sum FILE6345 FILE6343 FILE6347
    python -I -B tools/byte_boundary_tail_probe.py --sample 6345 "OM System - OM-5 - 16bit (4:3).ORI" FILE6345 --sample 6343 "OM System - OM-5 - 16bit (4:3).ORF" FILE6343 --sample 6347 "OM System - OM-5 - 16bit (4:3).ORI" FILE6347
    python -I -B tools/orf_signature.py FILE6345 FILE6343 FILE6347
