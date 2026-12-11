# Literal Figure 8 parsing stops early on two E-M1 Mark III inputs

Author: @radialmonster
Verified by: @radialmonster
Lead: #196
Variant: V1
Builds on: 2026-10-21--radialmonster--figure8-negative-highres-e-m1-mark-ii
Partial: fixed-origin literal Figure 8 control and its extension to two public E-M1 Mark III files, not general candidate syntax

## Claim

At bit origin 45 with the existing category-plus-extend reading, both
literal Figure 8 tables meet their unused code prefix before reaching
the requested count on two public E-M1 Mark III files. The original
E-M1 Mark II 1993 control gives the same literal Table 1 count as #196.

## Original evidence

Lead #196 transcribes the patent tables and uses
tools/huffman_figure8_probe.py at 47a4805, 156 nominal rows, start
bit 45. The reported 1993 Table 1 count is 3483. No completed,
literal Figure 8 ORF syntax is established by the lead.

## Verification

Fresh Codex Cloud run at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0
after the lead was published. The same account as the finder verified
it. The exact control and two Mark III inputs not in the original lead
were fixed before measurement. The three public CC0 content hashes
below all matched the catalogue and manifest before execution.

| ID | Table 1 literal values / end bit | Table 2 literal values / end bit | Table 1 / 2 completion r |
| --- | --- | --- | --- |
| 1993 | 3483 / 20078 | 2484 / 28892 | -0.12956 / -0.16255 |
| 3800 | 670 / 3890 | 329 / 3892 | +0.03142 / +0.00816 |
| 3802 | 712 / 4233 | 349 / 4113 | +0.17650 / +0.16530 |

Each literal parse stopped at the unused 111111111 code, not EOF.
Giving the unused code an ad hoc category 5 allowed each completed
parse to reach 817440 values. The correlations use embedded JPEG DC
in memory only. Neither count completion nor a positive correlation
establishes a literal parse, a reconstruction, or a more general rule.
The Mark III inputs are not assigned to V1 by this measurement.

| raw.pixls.us ID and name | Full SHA-256 | Payload bpp |
| --- | --- | ---: |
| 1993 Olympus - E-M1MarkII - 16bit (4:3).ORF | 0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8 | 6.151 |
| 3800 Olympus - E-M1MarkIII - 16bit (4:3).ORF | 1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f | 6.425 |
| 3802 Olympus - E-M1MarkIII - 16bit (4:3).ORI | 83932e61123a90a423a81f87d08c9ed66bca5feb0d900d7d1d0924845dfa9f46 | 6.395 |

All three signatures are 5240x3912, variable-size, TIFF compression
tag 1. The two extensions are previously exposed files, not
necessarily independent captures. No private files were used.

## Reproduce

From the pinned revision, with S an external scratch directory.
Use only the files matching the full SHA-256 values above. Other
files acquired by the model-wide downloader are not measured.

    python -I -B tools/pixls_samples.py download "$S" --model E-M1MarkII --max 1
    python -I -B tools/pixls_samples.py download "$S" --model E-M1MarkIII
    sha256sum FILE1993 FILE3800 FILE3802
    python -I -B tools/huffman_figure8_probe.py FILE1993 FILE3800 FILE3802 --rows 156 --start 45
    python -I -B tools/orf_signature.py FILE1993 FILE3800 FILE3802
