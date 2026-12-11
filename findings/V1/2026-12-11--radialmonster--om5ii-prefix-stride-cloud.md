# The fixed 300-row stride score varies within OM-5 Mark II

Author: @radialmonster
Verified by: @radialmonster
Lead: #144
Variant: V1
Builds on: 2026-10-21--radialmonster--wide-row-stride-new-bodies
Partial: the historical 8549 prefix score and its unchanged extension to two further normal-mode OM-5 Mark II files

## Claim

The historical candidate stride S=5327 and z=6.21 repeat on public 8549.
With the same 300-row, head-32 scan, two other 5240-wide OM-5 Mark II files
maximize the score at S=5324 and S=5300. On the latter file the runner-up at
5303 is nearly tied (4.94 versus 4.99), so one sharp peak does not describe
every scanned file. This is a candidate-prefix score, not a physical row width.

## Original evidence

Lead #144 used tools/token_row_stride.py at 2972c34 on nine public files.
For 8549 its reported stored geometry is 5240x3912 and its peak is 5327.
It asks whether that score transfers to other files.

## Verification

A fresh run in Codex Cloud at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0
after the lead, with IDs fixed on the lead before execution. The verifier
is also the lead author. The two extensions are absent from the original
nine-file table. All three exact full-file SHA-256 values matched the
public CC0 manifest. The same result was also obtained in a separate
cloud checkout at bbd1d04. The measurement and imported tools are
unchanged between those revisions.

| raw.pixls.us ID and catalogue name | Full SHA-256 | Payload bpp | Best S | S-W | z | Runner-up S, z |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 8549 OM System - OM-5 Mark II - 16bit (4:3).ORF | c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a | 6.913 | 5327 | +87 | 6.21 | 5328, 5.17 |
| 8550 OM System - OM-5 Mark II - 16bit (4:3).ORI | 8ebb09fb177f29f88faab15a1b1498182448a4b6d65dc5a2f533d5d5b5de1be0 | 6.926 | 5324 | +84 | 6.34 | 5313, 5.30 (5314 also rounds to 5.30) |
| 8554 OM System - OM-5 Mark II - 16bit (4:3).ORI | de530604f60a7e4f867ff8bf7889fc8b49fbe3e93f660ba72d13dccabe5bc583 | 6.784 | 5300 | +60 | 4.99 | 5303, 4.94 |

Each scan parsed 1,932,000 candidate tokens and tested all strides from
5240 through 6440 inclusive. The synthetic test selected S=137 (z=62.22).
All three measured signatures are variable-size, 5240x3912, TIFF
compression tag 1. These files can include related captures and are not
independent evidence of a model-wide distribution. No significance,
physical row boundary, or whole-frame constancy was inferred.

## Reproduce

At the pinned revision, with S a scratch directory outside the checkout.
Select the named three samples only and match the hashes above.

    python -I -B tools/pixls_samples.py download "$S" --model "OM-5 Mark II"
    sha256sum "$S"/8549_* "$S"/8550_* "$S"/8554_*
    python -I -B tools/token_row_stride.py --self-test
    python -I -B tools/token_row_stride.py "$S"/8549_* "$S"/8550_* "$S"/8554_* --rows 300 --head 32
    python -I -B tools/orf_signature.py "$S"/8549_* "$S"/8550_* "$S"/8554_*
