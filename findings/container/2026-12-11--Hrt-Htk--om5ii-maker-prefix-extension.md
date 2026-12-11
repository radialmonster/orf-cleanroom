# MakerNote prefix association repeats on two more OM-5 Mark II files

Author: @Hrt-Htk
Verified by: @radialmonster
Lead: #949
Variant: container
Builds on: 2026-11-24--Hrt-Htk--literal-makernote-prefix-correlation
Partial: the 39/47 prefix contrast on two original files and the literal MakerNote association on two additional OM-5 Mark II files

## Claim

The 39/47 leading-zero contrast reproduces on two public OM-1 Mark II High
Res files. Two additional public OM-5 Mark II files, one High Res and one
normal, both have 39 leading zeros and 0x2040/0x0653 = 5. All four satisfy
the lead's 8 * 0x0653 - 1 relation with no per-file adjustment.

## Original evidence

Lead #949 by @Hrt-Htk reported 39 or 47 initial zero bits, corresponding
first 0x0611 values of 12 or 14, 0x0620 = 3, 0x0653 of 5 or 6, and a fixed
13-field block. It used tools/makernote_codec_tags.py at PR #948
revision 4a5fa85. IDs 7263 and 7267 were original 39- and 47-zero inputs.

## Verification

Fresh run in a clean cloud checkout at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0
after publication, with the cohort fixed on #949 before execution.
Downloaded CC0 inputs with tools/pixls_samples.py and matched each exact
SHA-256 to the manifest. All four have a supported OM SYSTEM MakerNote,
one declared strip, and a variable-size payload.

| raw.pixls.us ID and catalogue name | SHA-256 | Payload | Leading zeros | First 0x0611 / 0x0620 / 0x0653 | 0x0654 | 0x2050/0x1800 |
| --- | --- | --- | ---: | --- | ---: | ---: |
| 7263 OM System - OM-1 Mark II - 16bit (4:3).orf | 780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba | 8180x6132 | 39 | 12 / 3 / 5 | 171 | 3072 |
| 7267 OM System - OM-1 Mark II - 16bit (4:3).orf | 5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756 | 10386x7792 | 47 | 14 / 3 / 6 | 115 | 3584 |
| 8553 OM System - OM-5 Mark II - 16bit (4:3).ORF | 6c34d583e2c98840828fa500e54e47f270f138dfc697a9a7cd084575305d3c9f | 10400x7792 | 39 | 12 / 3 / 5 | 125 | 0 |
| 8554 OM System - OM-5 Mark II - 16bit (4:3).ORI | de530604f60a7e4f867ff8bf7889fc8b49fbe3e93f660ba72d13dccabe5bc583 | 5240x3912 | 39 | 12 / 3 / 5 | 98 | 0 |

The 0x2040 fields 0x0640..0x0649 and 0x0650..0x0652 were
0 5 0 2 5 4 3 2 3 4 7 15 12 on all four. IDs 8553 and 8554 were
not used in the original lead or its existing 48-file verification,
though they had prior project measurements. Both show the same 39/12/5
pattern across the two documented modes, but neither adds a 47-zero
example. This does not identify the tag meanings, separate mode from
geometry or bpp as causes, or test any legacy MakerNote. No private
inputs were used.

## Reproduce

From the repository root at the pinned cloud revision, set S to a new
scratch directory outside the checkout. Match the selected files to the
public full-file SHA-256 values above before measuring.

    python -I -B tools/pixls_samples.py download "$S/om1m2" --model "OM-1 Mark II" --max 6
    python -I -B tools/pixls_samples.py download "$S/om5m2" --model "OM-5 Mark II" --max 5
    sha256sum "$S"/om1m2/7263_* "$S"/om1m2/7267_* "$S"/om5m2/8553_* "$S"/om5m2/8554_*
    python -I -B tools/makernote_codec_tags.py "$S"/om1m2/7263_* "$S"/om1m2/7267_* "$S"/om5m2/8553_* "$S"/om5m2/8554_*
    python -I -B tools/orf_signature.py "$S"/om1m2/7263_* "$S"/om1m2/7267_* "$S"/om5m2/8553_* "$S"/om5m2/8554_*
