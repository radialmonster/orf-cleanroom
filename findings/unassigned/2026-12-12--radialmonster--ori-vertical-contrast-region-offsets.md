# OM-3 ORI motif contrast favors different vertical offsets by band

Author: @radialmonster
Verified by: @radialmonster
Lead: #1143
Variant: unassigned
Builds on: #155, #197, #1133, #1136, #1139

## Claim

In PB040043.ORI and PB040042.ORI, the best tested constant vertical translations of the piecewise candidate projection differ between the middle and lower bands. The best middle-band offsets are +3 and +2 raw rows; the corresponding lower-band offsets are +36 and +34. With a vertical crop of the declared 3,888-row active height, the best tops are 9 and 7 in the middle band and 0 in each lower band. Raw.pixls.us controls 7804 and 7798 do not reproduce that pattern. These are descriptive comparisons against embedded camera JPEG contrast. They leave actual crop origins and physical row registration unresolved.

## Original evidence

Lead #1143 used the piecewise, nominal and same-endpoint linear maps from #1139, the [vertical-profile tool](https://github.com/radialmonster/orf-cleanroom/blob/ff586cc/tools/motif_quotient_preview.py), and three verified public ORIs. The candidate vertical offsets were every integer from −48 to +48, plus ±64 and ±128. Positive offsets move candidate rows down. The crop family uses an interval with height equal to literal MakerNote ImageProcessing 0x0615 and tries all contained top positions. Horizontal limits stay unchanged. Each family has one shared eligible vertical edge mask across all tested positions and maps.

## Verification

A new byte cursor and direct per-word projection after the lead was posted reproduced the two Zenodo ORI profiles. Each eligible token was mapped by integer floor arithmetic, binned by its projected row and column, and aggregated into the same 24×24 quotient grid. Camera DC came from the pinned clean-room JPEG reader. The direct run reproduced the positions, scores and edge counts below and added CC0 raw.pixls.us 7798. The merged tool separately reproduced 7804. Sample identities and digests are in the [pinned Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/ff586cc/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json) and [public manifest](https://github.com/radialmonster/orf-cleanroom/blob/ff586cc/samples/manifest.csv).

| CC0 input | Band | Best piecewise row translation, r | Translation edges | Best piecewise crop top, r | Crop edges |
| --- | --- | ---: | ---: | ---: | ---: |
| PB040043.ORI | Middle | +3, +0.6083 | 154 | 9, +0.6212 | 154 |
| PB040043.ORI | Lower | +36, +0.4342 | 132 | 0, +0.3739 | 132 |
| PB040042.ORI | Middle | +2, +0.7396 | 154 | 7, +0.7347 | 154 |
| PB040042.ORI | Lower | +34, +0.8421 | 132 | 0, +0.7907 | 132 |
| raw.pixls.us 7804 | Middle | −64, +0.4755 | 56 | 20, +0.2772 | 110 |
| raw.pixls.us 7804 | Lower | −16, +0.2663 | 42 | 22, +0.0501 | 81 |
| raw.pixls.us 7798 | Middle | 0, +0.2368 | 23 | 14, +0.2417 | 66 |
| raw.pixls.us 7798 | Lower | 0, −0.0122 | 88 | 19, −0.0131 | 88 |

The paired High Res ORF controls have a literal active height of 6,120 rows. PB040043.ORF gives a best piecewise crop score of +0.0169 at top 4 in the middle band and −0.1614 at top 12 in the lower band. PB040042.ORF peaks at −0.0434 at top 0 in the middle band, and its lower-band correlation is undefined at all tested crop tops despite 132 eligible edges.

As a fixed transfer check on raw.pixls.us 7800, the middle-band crop top selected on PB040043.ORI (top 9) gives piecewise r=−0.1111 versus nominal +0.1429 and linear +0.0736, on 44 edges. Lower-band top 0 gives piecewise −0.1173 versus nominal +0.1281 and linear +0.0483, also on 44 edges.

This test does not select a per-row decoder or validate the projected ordinal. The two Zenodo ORIs share a regional pattern. The raw.pixls.us controls have different common support, which limits comparisons of absolute score magnitudes.

## Reproduce

Use the read-only tool at the pinned merge commit above with the hash-verified CC0 files.

```text
python -I -B tools/motif_quotient_preview.py --vertical-crop samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json PB040043.ORI PB040042.ORI PB040043.ORF PB040042.ORF
```

For raw.pixls.us 7798, 7800 and 7804 use a local JSON list recording each original downloaded basename, pinned SHA-256, and CC0 licence. In the resulting aggregate JSON, the row and crop profiles are in translation and vertical_crop. Compare only within the same mask. For a direct projection, assign source token offset i in a retained interval of length L to target offset floor(i × projected length / L). Use quotient zero for capped words and the existing control for ordinary width. The independent score uses the same integer grid boundaries, common masks and absolute vertical edge statistic.
