# A per-lane state and a switching predictor decode compressed files to values in range

Author: @radialmonster
Verified by: @radialmonster
Lead: #1414
Variant: V1
Builds on: #1378, #1411
Partial: the three rules decode every measured compressed file with no negative value; bit-exactness and the state constants are not verified

## Claim
With the words of the two-lane framing (top side bit, `m`, two low side bits), the following rules decode compressed ORF payloads of many Olympus and OM System bodies to values that stay in range over whole frames.

1. `t = m`, or `~m` if the top side bit is set; `h = state + t`; difference `= 4 h + (low side bits)`.
2. One state per lane, 0 at the start of each row: `state = (3 h + state) >> 5`.
3. Predictor on same-colour neighbours W (two columns left), N (two rows up) and NW: if NW is at or beyond both W and N, the one of W and N farther from NW; else if |W - NW| and |N - NW| are both at most 32, `(W + N) >> 1`; else `W + N - NW`. First two rows: W; first two columns: N; first pixel: 0.

This is not a statement that the output is bit-exact: no independent reference exists here, and none from another decoder will be used.

## Original evidence
Lead #1414: three dark frames and six scenes from E-M1 Mark II. The darks decode to a median of 254, that body's black level; previews of the scenes show their subjects with legible lettering; moving the threshold 32 by one in either direction breaks a scene.

## Verification
A new run after the lead, with `tools/compressed_decode.py`, on raw.pixls.us CC0 files identified by the number that starts their file name (hashes in samples/manifest.csv). 81 compressed files that the lead did not use: 241, 1051, 1079, 1084, 1090, 1135, 1173, 1233, 1330, 1331, 1430, 1431, 1723, 1752, 1754, 1759, 1776, 1787, 1788, 1803, 1805, 2150, 2152, 2430, 2533, 2602, 2857, 2978, 3041, 3210, 3331, 3573, 3588, 3800, 3801, 3802, 3803, 3804, 3970, 4126, 4132, 4927, 5099, 5283, 5284, 5285, 5286, 5287, 5449, 5782, 5915, 5980, 6343, 6344, 6345, 6346, 6347, 6946, 7262, 7263, 7264, 7265, 7266, 7267, 7268, 7269, 7270, 7796, 7797, 7798, 7799, 7800, 7801, 7802, 7803, 7804, 8549, 8550, 8552, 8553, 8554.

- No decoded value is negative in any of the 81.
- 77 have a maximum of 4095 or less.
- The other 4 (7267, 7269, 7801, 7803) have a maximum of 16383, the 14-bit limit; their 1st percentiles are near 1050 to 1075.

Self-verification by the finder. A second person's run is wanted.

## Reproduce
From the repository root at commit 626481b or later:

    python -I -B tools/compressed_decode.py FILE [FILE ...]

Each line reports size, minimum, percentiles, maximum, and the count of negative values. Large frames take several minutes and several gigabytes each.
