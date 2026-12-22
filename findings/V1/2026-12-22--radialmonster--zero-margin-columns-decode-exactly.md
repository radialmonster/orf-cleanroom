# Zero margin columns of the widest-but-one frames decode to exactly zero

Author: @radialmonster
Verified by: @radialmonster
Lead: #1414
Variant: V1
Builds on: 2026-12-22--radialmonster--state-and-switching-predictor-decode-compressed-files, 2026-12-22--radialmonster--close-alternatives-to-compressed-decode-rules-fail
Partial: bit-exactness evidence from zero margin columns in six 8200 and 8180 wide frames; other frames are not covered

## Claim
In some compressed frames the last 8 or 28 columns decode to exactly 0 on every row. A compressed file stores only differences from the camera's prediction, so a decoded 0 next to varying image values requires the decoder's prediction there to equal the camera's. This supports bit-exactness of the decode rules of #1414 on these frames.

It is not a comparison with an independent reference. It tests the values the margin's predictions depend on, not every pixel separately, and does not cover frames without such margins.

## Original evidence
Comment on #1414: in the first 1200 rows of 3801 and 5284 the last 28 and 8 column medians are 0. The test and its keep or drop rule were recorded on #1414 before the whole-frame run.

## Verification
A new run on whole frames of raw.pixls.us CC0 files, none used by the lead. Margin width was taken from row 0.

| file | size | margin columns | margin values | not zero | distinct values in the last image column |
| --- | --- | --- | --- | --- | --- |
| 3801 | 8200 x 6132 | 28 | 171696 | 0 | 294 |
| 5284 | 8180 x 6132 | 8 | 49056 | 0 | 890 |
| 6344 | 8200 x 6132 | 28 | 171696 | 0 | 900 |
| 7263 | 8180 x 6132 | 8 | 49056 | 0 | 1160 |
| 7797 | 8180 x 6132 | 8 | 49056 | 0 | 753 |
| 8552 | 8200 x 6132 | 28 | 171696 | 0 | 994 |

Control: on the first 600 rows of 5284, each of the 12 alternatives of `tools/compressed_rule_variants.py` leaves between 2836 and 4800 of the 4800 margin values non-zero; the recorded rules leave 0.

Self-verification by the finder. A second person's run is wanted.

## Reproduce
From the repository root at commit a20cf50 or later, `python3 -I -B zero.py FILE` with:

    import sys
    sys.path.insert(0, 'tools')
    from compressed_decode import reconstruct
    from strip_start_audit import independent_strips
    from value_rule_harness import frame_words

    geometry, payload = independent_strips(open(sys.argv[1], 'rb').read())
    rows = reconstruct(frame_words(payload, geometry['width'], geometry['height']))
    width, margin = len(rows[0]), 0
    while margin < 200 and rows[0][width - 1 - margin] == 0:
        margin += 1
    print('margin columns', margin, 'values', margin * len(rows),
          'not zero', sum(v != 0 for row in rows for v in row[width - margin:]),
          'distinct in last image column', len({row[width - margin - 1] for row in rows}))
