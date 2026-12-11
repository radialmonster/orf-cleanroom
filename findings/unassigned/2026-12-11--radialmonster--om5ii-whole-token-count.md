# Candidate count exceeds stored-site count on two OM-5 Mark II files

Author: @radialmonster
Verified by: @radialmonster
Lead: #29
Variant: unassigned
Builds on: 2026-10-21--radialmonster--tokens-per-pixel-on-5240-and-5220-wide-bodies
Partial: item 2 candidate count exceeds stored-site count on two named public inputs only

## Claim

Under the fixed candidate token parse, both tested OM-5 Mark II
files give more complete candidate tokens than stored sites.

## Original evidence

Item 2 of #29 reports variation in candidate tokens per site across
historical files. This test cannot reproduce those exact historical
numbers because the lead does not identify the files. It tests only
the signed count excess on two predeclared public files, not whether
their scenes are calm or busy.

## Verification

A separate Codex Cloud run at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0
used the default candidate grammar over each whole payload. Both
public CC0 file identities and hashes were fixed before execution
and verified against the catalogue and manifest. No prefix was
substituted, and neither file was picked on the basis of these outcomes.

| ID | Payload bytes | Candidate tokens | Stored sites | Excess | Bits consumed | Remaining bits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 8550 | 17748157 | 21333821 | 20498880 | 834941 | 141985252 | 4 |
| 8554 | 17383671 | 21127003 | 20498880 | 628123 | 139069365 | 3 |

The excesses are 4.073105% and 3.064182%. The signature tool reports
5240x3912, variable-size, TIFF compression tag 1 on both. The remainder
is 8 * payload bytes minus bits consumed. Neither a small remainder
nor a count excess establishes physical sample mapping or actual syntax.

| raw.pixls.us identity | Full SHA-256 |
| --- | --- |
| 8550 OM System - OM-5 Mark II - 16bit (4:3).ORI | 8ebb09fb177f29f88faab15a1b1498182448a4b6d65dc5a2f533d5d5b5de1be0 |
| 8554 OM System - OM-5 Mark II - 16bit (4:3).ORI | de530604f60a7e4f867ff8bf7889fc8b49fbe3e93f660ba72d13dccabe5bc583 |

These are public measurements, not necessarily independent captures.
No other numbered claim of #29 was tested.

## Reproduce

At the pinned revision, with SCRATCH outside the checkout. Measure
only the exact matching public identities above.

    python -I -B tools/pixls_samples.py download SCRATCH --model "OM-5 Mark II"
    sha256sum FILE8550 FILE8554
    python -I -B tools/orf_signature.py FILE8550 FILE8554
    python -I -B tools/orf_tokens.py FILE8550 --all
    python -I -B tools/orf_tokens.py FILE8554 --all
