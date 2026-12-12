# Motif projection improves vertical preview contrast on PB040043.ORI

Author: @radialmonster
Verified by: @radialmonster
Lead: #1139
Variant: unassigned
Builds on: #155, #197, #951, #1133, #1136

## Claim

On public CC0 PB040043.ORI, the piecewise motif projection raises the vertical correlation between candidate quotient contrast and the embedded preview from −0.0180 to +0.2899. A same-endpoint linear projection reaches +0.1181. The positive result is concentrated in the middle and lower spatial bands. Horizontal correlation remains weak. Both projections improve the PB040042.ORI horizontal score by similar amounts, and the two High Res ORF siblings have negative identity scores on both axes. This is agreement with rendered camera contrast. The test leaves physical row positions and sample values unresolved.

## Original evidence

The original #1139 run used [the measurement tool from #1140](https://github.com/radialmonster/orf-cleanroom/blob/b04e20f/tools/motif_quotient_preview.py), a bit-40 capped k=5 walk, fixed 24×24 grids, and one-cell cardinal shift controls. It compared the same source words in nominal coordinates, a piecewise motif projection and a global linear projection with the same endpoints. The linear control was added after the first nominal-versus-piecewise run. The input files and hashes are in the [pinned public Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/b04e20f/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json).

## Verification

After the lead was posted, a separate byte cursor measured the quotient and literal motif starts on PB040043.ORI. For each retained interval of source length L, each source offset i was directly assigned to target offset floor(i × target length / L), using the independent formula rather than the original tool's inverse interval-to-bin calculation. The same preview luminance source and fixed grid were used. The source hash matched the pinned CC0 provenance. All 462 common horizontal and 462 common vertical edges reproduced the original identity and four shift scores to seven decimals. A fresh invocation of the published measurement tool reproduced all three original comparator files.

| File | Nominal H / V | Linear H / V | Piecewise H / V |
| --- | --- | --- | --- |
| PB040042.ORI | +0.4578 / +0.6034 | +0.6076 / +0.6175 | +0.6136 / +0.6198 |
| PB040043.ORI | +0.0298 / −0.0180 | −0.0933 / +0.1181 | +0.0040 / +0.2899 |
| PB040042.ORF | −0.0690 / −0.0275 | −0.0690 / −0.0275 | −0.0690 / −0.0275 |
| PB040043.ORF | −0.1859 / −0.0805 | −0.1828 / −0.0873 | −0.1967 / −0.0994 |
| raw.pixls.us 7798 | +0.0100 / −0.0138 | +0.0166 / +0.0791 | −0.1701 / −0.0893 |
| raw.pixls.us 7802 | −0.0439 / +0.0989 | −0.0347 / +0.1484 | +0.0714 / +0.1301 |

The direct per-word map also ran on the two additional CC0 OM-3 ORIs 7798 and 7802. Their verified SHA-256 digests are [in the pinned manifest](https://github.com/radialmonster/orf-cleanroom/blob/b04e20f/samples/manifest.csv). Common H/V edge support is 231/198 on 7798 and 275/244 on 7802. On 7802 the best shifted piecewise horizontal score is +0.1534, higher than its piecewise identity score. Neither additional ORI reproduces the PB040043.ORI vertical result.

On PB040043.ORI, the 689 supported anchor intervals contribute 19,951,609 words. The vertical contrast result holds on two of the three fixed bands. Row indices are zero-based and both ends of each tested edge lie inside its band.

| Grid rows | Vertical edges | Nominal r | Linear r | Piecewise r | Best one-cell shifted piecewise r |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1–7 | 132 | −0.2007 | −0.0597 | −0.1985 | +0.0112 |
| 8–15 | 154 | +0.0615 | +0.0932 | +0.5689 | +0.3535 |
| 16–22 | 132 | −0.0408 | +0.1743 | +0.2628 | +0.0906 |

## Reproduce

```text
python -I -B tools/motif_quotient_preview.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json PB040042.ORI PB040043.ORI PB040042.ORF PB040043.ORF
```

Use the pinned #1140 implementation. For the band table, restrict the outer y loop in `scores` to `range(start, stop - dy)` in separate passes with (start, stop) equal to (1,8), (8,16) and (16,23). Keep the coverage checks, shifted candidate lookup and grid means unchanged.
For raw.pixls.us 7798 and 7802, use the same tool and a local provenance JSON list containing each downloaded basename under the name key, its pinned manifest SHA-256 under sha256, and CC0 under licence. Keep the same thresholds and mapping rules.
