# Independent replay reproduces conditional clamp and wrap limits

Author: @radialmonster
Verified by: @mszyndel
Lead: #1257
Variant: unassigned
Reproduces: 2026-12-12--radialmonster--om3-clamped-candidate-limits
Builds on: #961, #1229, #1232, #197

## Claim

A fresh independent-person replay reproduces all published integer counts
and displayed six-decimal dark means of #1257 and its self-verified finding:
three white clamp seeds, the forward-polarity and modulo controls, the
published 1200-row white extension and all six dark controls. The saturation
of the constant nominal white class is a consequence of the fixed candidate
recurrence, not evidence that the codes are physical samples.

## Original evidence

Lead #1257 by @radialmonster uses the existing capped-k5 prefix and fixed
#961 adjacent-suffix assembly. It tests original white, ISO 200 dark and
ISO 800 dark captures with `tools/horizontal_predictor_control.py` from
#1256. Finding `2026-12-12--radialmonster--om3-clamped-candidate-limits`
adds four darks and extends the white stop from 600 to 1200 nominal rows.
The source contribution is `668fff397129916ba1e0193c572ff7c3b5f102af`.

## Verification

Run by @mszyndel on 2026-12-13 UTC, after publication and a clean scan of
the unchanged lead text. Two generated tests passed before scoring: clamp
versus wrap at endpoints, and row resets/checkerboard bookkeeping. The seven
published files were replayed at stop 600 first, followed by the white wrap
and published stop-1200 controls. All published counts match exactly and the
six dark means match to the displayed six decimals. Original saved JSON
reports were not supplied, so no unavailable reference checksum or equality
of unpublished floating digits is claimed.

The existing tool and its candidate/parser and metadata imports were used
without changes, as available at `9de4d70`. This is a new independent-person
run of the same algorithm, not an independently written parser or physical
registration. The public captures have prior project exposure.

Keep nominal rows 20 through stop-1, columns 20 through W-21, and two
horizontal parity lanes reset to the same seed at each interior row. Seeds
are zero or the floored median of the literal SHORT/count-four 0x0606 and
0x0600 arrays, without a claim about their units. Test both operand signs
with the same 0..4095 clamp; the wrap control uses modulo 4096. The later
half starts at nominal column 2610 on these W=5220 files, with state carried
through the midpoint. Nominal class 0 has equal row/column parity. Complete
ordinary interior support is required. No offset, seed or arithmetic is fitted.

All complete hashes matched retained public CC0 provenance before each run.
PA identities come from `samples/om3-flat-338-provenance.json` (#338), PB
identities from public Zenodo record 23923547 in
`samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`, pinned at
the run's base. No private input or unavailable-only number is used.

| Public input | SHA-256 |
|---|---|
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` |
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PA200014.ORF | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |

### Published white and dark figures reproduced

| White reversed-clamp seed | Stop 600: class 0 at 4095 | Stop 600: class 1 at 4095 | Stop 1200: class 0 at 4095 | Stop 1200: class 1 at 4095 |
|---|---|---|---|---|
| Zero | 751100/751100 | 2547/751100 | 1528100/1528100 | 6294/1528100 |
| 0x0606 median 1023 | 751100/751100 | 2554/751100 | 1528100/1528100 | 6306/1528100 |
| 0x0600 median 255 | 751100/751100 | 2547/751100 | 1528100/1528100 | 6296/1528100 |

At stop 600, forward clamping has zero later top-code occupancies in both
classes for every seed. Reversed wrap with seed 1023 has 580 and 460 top-code
occupancies in the two later classes, each with denominator 751100.

| Public dark | Declared ISO | Literal 0x0606 seed | Later class 0 mean | Later class 1 mean |
|---|---:|---:|---:|---:|
| PA200010.ORF | 200 | 1019 | 1015.651941 | 1017.525182 |
| PA200011.ORF | 200 | 1019 | 1017.134043 | 1014.973676 |
| PA200012.ORF | 800 | 1020 | 2073.950134 | 2137.347578 |
| PA200013.ORF | 800 | 1019 | 2083.337734 | 2132.690288 |
| PA200014.ORF | 800 | 1020 | 2107.154023 | 2109.789519 |
| PA200015.ORF | 800 | 1019 | 2097.862841 | 2116.134869 |

Both later classes have count 751100 and zero top-code occupancies in all
six darks under reversed clamp with their literal 0x0606 seed. Declared ISO
is a capture label; these comparisons do not establish acquisition causation.

### Wider white window and additional archive controls

After the published runs matched, the predeclared stop-1800 white run added
600 nominal rows beyond the finding's stop-1200 window, preserving all other
choices. The release has only one declared saturated-white capture; this is
a wider run on that same file, not a second white capture.

| Reversed-clamp seed | Stop 1800: later class 0 at 4095 | Stop 1800: later class 1 at 4095 |
|---|---|---|
| Zero | 2305100/2305100 | 8984/2305100 |
| 0x0606 median 1023 | 2305100/2305100 | 8999/2305100 |
| 0x0600 median 255 | 2305100/2305100 | 8986/2305100 |

Two additional public archive captures absent from the lead and finding
were then checked with the unchanged stop-600 default. With reversed clamp
and each file's floored 0x0606 median:

| Public capture | Literal seed | Later class 0 mean | Later class 1 mean | Top-code occupancies, classes 0/1 |
|---|---:|---:|---:|---|
| PB040038.ORF | 1018 | 1016.605855 | 1016.149105 | 0/0 |
| PB040039.ORF | 1020 | 2213.645938 | 2252.889092 | 0/0 |

Each class has 751100 positions. The two captures' conditions are not
asserted equivalent to #338; their different responses do not establish
causation. All commands exited zero with empty stderr.

The already measured white operand of -4 in nominal class 0 becomes +4
per lane step under reversed polarity. From these fixed seeds, clamping must
reach 4095 within at most 1024 lane steps, before the later band begins.
The persistent class-0 top code is therefore a control on the assumed
recurrence. It does not validate physical saturation, tag units, CFA order,
pixel values, camera initialization or an actual codec. Those clauses remain
open under V1 G1/G11.

## Reproduce

Read `tools/horizontal_predictor_control.py`, its imports and its tests at
`9de4d70`. Match every full public hash, then run with verified paths in place
of uppercase placeholders:

```text
python -I -B tools/test_horizontal_predictor_control.py
python -I -B tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --sample PA210010.ORF WHITE --sample PA200010.ORF FILE010 --sample PA200011.ORF FILE011 --sample PA200012.ORF FILE012 --sample PA200013.ORF FILE013 --sample PA200014.ORF FILE014 --sample PA200015.ORF FILE015
python -I -B tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --boundary wrap --sample PA210010.ORF WHITE
python -I -B tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --stop-row 1200 --sample PA210010.ORF WHITE
python -I -B tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --stop-row 1800 --sample PA210010.ORF WHITE
python -I -B tools/horizontal_predictor_control.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF FILE038 --sample PB040039.ORF FILE039
```

Read `seeds` and `measurements`, especially `-1/0606` and the three
reversed-seed `later_checkerboard` entries. The tool reads samples and prints
aggregate code counts and moments, without writes or image output.
