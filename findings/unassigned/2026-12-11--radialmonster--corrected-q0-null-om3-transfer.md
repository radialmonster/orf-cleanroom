# Corrected q0 null separation transfers weakly to two OM-3 prefixes

Author: @radialmonster
Verified by: @radialmonster
Lead: #231
Variant: unassigned
Builds on: 2026-11-05--radialmonster--corrected-q0-null-definitions-and-separation
Partial: one original E-M1 Mark II control and two additional OM-3 fixed-prefix comparisons

## Claim

The exact corrected null comparison repeats on E-M1 Mark II 1993.
The unchanged candidate parser gives larger q0 shares than all three
controls on two additional OM-3 prefixes. The OM-3 separations from
the nearest null are smaller than the original control's separation.

## Original evidence

Lead #231 fixed a 131072-byte prefix, seed 20261021 and the default
Bernoulli, byte-shuffle and alternating-run-shuffle controls in
tools/token_framing_probe.py. The original control counts for 1993
are recorded in the linked November 5 finding.

## Verification

A new Codex Cloud run at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0
postdates the lead. The author also verified it. The two OM-3 inputs
were not used by the original E-M1 Mark II lead. All three public
CC0 files matched the exact catalogue identity and full-file SHA-256
in the manifest before measurement. No private files were used.

Entries give q0 count / complete candidate tokens. Each window is
1048576 bits. Compare exact count ratios, not unnormalized counts.

| ID | Real | Bernoulli | Byte shuffle | Alternating-run shuffle |
| --- | --- | --- | --- | --- |
| 1993 | 157927 / 172214 | 73358 / 149059 | 78394 / 151830 | 75864 / 151702 |
| 7796 | 74562 / 148854 | 71042 / 148004 | 71484 / 148267 | 71919 / 148106 |
| 7800 | 73362 / 148084 | 70719 / 147826 | 71250 / 147789 | 70779 / 147366 |

In that same comparator order (real first), residual bits are 5/1/6/6,
4/1/0/0 and 1/1/6/5. The real share exceeds the closest control by
40.071179, 1.531553 and 1.330177 percentage points, respectively.
These are single-window, single-seed descriptive comparisons. They
do not establish physical framing, a probability of significance, or a codec.

| raw.pixls.us identity | Full SHA-256 | Geometry, bpp |
| --- | --- | --- |
| 1993 Olympus - E-M1MarkII - 16bit (4:3).ORF | 0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8 | 5240x3912, 6.151 |
| 7796 OM System - OM-3 - 16bit (4:3).ORF | 1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176 | 5220x3912, 7.764 |
| 7800 OM System - OM-3 - 16bit (4:3).ORI | 5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58 | 5220x3912, 7.849 |

All three measured signatures have variable payload size and TIFF tag 1.
The unchanged controls preserve density in expectation, the exact byte
histogram, or the separate run-length multisets, respectively.

## Reproduce

At the pinned revision, with S a new scratch directory outside the checkout
and FILE entries resolved by the hashes above. Download only known CC0
content with the repository helper. The model-wide download can retrieve
other samples not used in the measurement.

    python -I -B tools/pixls_samples.py download "$S" --model E-M1MarkII --max 1
    python -I -B tools/pixls_samples.py download "$S" --model OM-3
    sha256sum FILE1993 FILE7796 FILE7800
    python -I -B tools/token_framing_probe.py --bytes 131072 --seed 20261021 --sample 1993 "Olympus - E-M1MarkII - 16bit (4:3).ORF" FILE1993 --sample 7796 "OM System - OM-3 - 16bit (4:3).ORF" FILE7796 --sample 7800 "OM System - OM-3 - 16bit (4:3).ORI" FILE7800
    python -I -B tools/orf_signature.py FILE1993 FILE7796 FILE7800
