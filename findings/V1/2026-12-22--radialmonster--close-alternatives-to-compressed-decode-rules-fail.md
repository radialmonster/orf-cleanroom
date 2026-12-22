# Close alternatives to the compressed state and predictor rules fail on the files

Author: @radialmonster
Verified by: @radialmonster
Lead: #1414
Variant: V1
Builds on: 2026-12-22--radialmonster--state-and-switching-predictor-decode-compressed-files
Partial: the state constants and predictor details of #1414, against the 12 alternatives listed here; bit-exactness is not verified

## Claim
The files themselves reject 12 close alternatives to the recorded rules: state weight 2 or 0 instead of 1; state fractions 11/128 or 25/256 instead of 3/32; a limit of 31 or 33 instead of 32; treating a tie between NW and W, N or both as "in between"; rounding the average up or to even; and averaging outside the in-between case.

This rules out those alternatives only. It does not prove the recorded rules are the camera's.

## Original evidence
Comments on #1414: on the first 500 rows of P1010009, 1993 and 1995, each alternative either puts scene pixels below 245 (black is 254 on that body) or moves the dark mean more than 0.5 from 254, and the recorded rules do neither. A family search over 1224 state rules on 14.4 million words found no other rule giving the same states.

## Verification
`tools/compressed_rule_variants.py`, 500 rows, on raw.pixls.us CC0 files 1997, P1010011 (dark) and 5283 (OM-1, not used by the lead).

| alternative | 1997 values differing / minimum | P1010011 values differing / mean | 5283 values differing / minimum |
| --- | --- | --- | --- |
| recorded | 0 / 263 | 0 / 253.855 | 0 / 269 |
| state weight 2 | 0 / 263 | 0 / 253.855 | 2570915 / 40 |
| state weight 0 | 2616775 / 263 | 2317907 / 5822 | 2605732 / 272 |
| state 11/128 | 1910761 / 250 | 0 / 253.855 | 2572274 / 139 |
| state 25/256 | 633475 / 263 | 2204077 / 257.56 | 2567829 / -39 |
| limit 31 | 0 / 263 | 0 / 253.855 | 2229546 / 160 |
| limit 33 | 23769 / 263 | 0 / 253.855 | 2239324 / 210 |
| ties in between | 2538513 / 184 | 2294432 / 210.242 | 2371546 / 184 |
| tie with W in between | 2492472 / 207 | 2285578 / 217.947 | 2263290 / 150 |
| tie with N in between | 2491333 / 213 | 2273066 / 232.396 | 2290586 / 166 |
| average up | 2580235 / 266 | 2234679 / 268.635 | 2489306 / 247 |
| average to even | 2542178 / 264 | 2111714 / 258.813 | 2413102 / 155 |
| average also outside | 2592279 / 131 | 2300934 / 197.462 | 2543580 / 63 |

Every alternative is rejected by at least one of the three files: it lowers the 5283 minimum, raises its count of low values, or moves the dark mean. State 25/256 gives a negative value. Weight 0 is rejected by its dark mean; average up by its dark mean. A file that shows 0 differing values never meets the case concerned.

Self-verification by the finder. A second person's run is wanted.

## Reproduce
From the repository root at commit a20cf50 or later:

    python -I -B tools/compressed_rule_variants.py FILE [FILE ...]
