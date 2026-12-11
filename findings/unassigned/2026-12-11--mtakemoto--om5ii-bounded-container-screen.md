# Unchanged bounded container screen on an OM-5 Mark II file

Author: @mtakemoto
Verified by: @radialmonster
Lead: #339
Variant: unassigned
Builds on: 2026-10-27--mtakemoto--public-container-screen-reproduction
Partial: the bounded container screen only, with the original 1993 control and one OM-5 Mark II extension

## Claim

The original control repeats 13 real versus 12 shuffled complete
raw DEFLATE hits. The unchanged method gives 6 real and 6 shuffled
complete raw DEFLATE hits on public OM-5 Mark II 8550. Neither file
has a complete or partial hit in the other tested container modes.

## Original evidence

Lead #339 publishes a bounded offset screen with
tools/code_family_screen.py, including original public 1993. Raw
DEFLATE has no header or checksum and short complete hits also
occurred in the shuffled controls.

## Verification

Fresh Codex Cloud run at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0
after the lead. The held-out input 8550 was fixed before execution
and not used on the original lead. Both inputs matched the verified
public CC0 catalogue identities and full SHA-256.

| File and input | Raw DEFLATE complete | Raw DEFLATE partial | Largest complete output |
| --- | ---: | ---: | ---: |
| 1993 real | 13 | 0 | 10 bytes |
| 1993 shuffled | 12 | 0 | 60 bytes |
| 8550 real | 6 | 0 | 4 bytes |
| 8550 shuffled | 6 | 0 | 7 bytes |

Zlib, gzip, bzip2 and LZMA/XZ each had zero complete and zero partial
hits in all four runs. Defaults are 4096 offsets, 65536-byte input
windows, a 1 MiB output cap and shuffle seed 20261022. The result
does not rule out other framings, offsets, or parameters, or test
the lead's recompression or candidate-grammar claims.

| raw.pixls.us identity | Full SHA-256 | Geometry and bpp |
| --- | --- | --- |
| 1993 Olympus - E-M1MarkII - 16bit (4:3).ORF | 0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8 | 5240x3912, 6.151 |
| 8550 OM System - OM-5 Mark II - 16bit (4:3).ORI | 8ebb09fb177f29f88faab15a1b1498182448a4b6d65dc5a2f533d5d5b5de1be0 | 5240x3912, 6.926 |

Both signatures are variable-size with TIFF compression tag 1.
No private inputs were used.

## Reproduce

From the pinned repository revision. Use the repository downloader for the
two CC0 inputs and keep only the exact SHA-256 matches for this measurement.

    python -I -B tools/pixls_samples.py download SCRATCH --model E-M1MarkII --max 1
    python -I -B tools/pixls_samples.py download SCRATCH --model "OM-5 Mark II"
    sha256sum FILE1993 FILE8550
    python -I -B tools/orf_signature.py FILE1993 FILE8550
    python -I -B tools/code_family_screen.py FILE1993 FILE8550
    python -I -B tools/code_family_screen.py FILE1993 FILE8550 --shuffle
