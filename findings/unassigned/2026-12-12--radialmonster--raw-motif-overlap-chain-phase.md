# Raw OM-3 motif chains depend on overlap policy

Author: @radialmonster
Verified by: @radialmonster
Lead: #1147
Variant: unassigned
Builds on: #1031, #1051, #1127, #1133, #1136, #1143

## Claim

Earliest-first overlap suppression produces much longer exact-pitch chains than latest-first on three tested public OM-3 ORFs. The difference is visible in declared strip bits independently of candidate word parsing. At ±64 bits both policies can recover the same long chain sizes even though the retained positions differ. The two tested ORIs have much shorter chains at their declared average pitches. These comparisons locate literal structure, while the physical row boundary remains open.

## Original evidence

Lead #1147 used the repository's chunked literal matcher and mutually unique edge calculation. The six-octet motif has upper three bits 100 in each octet. Starts within 48 bits of a retained start are suppressed, either scanning forward or in reverse. The fixed pitch is the declared post-marker strip bit count divided by declared height and rounded to the nearest integer. This experiment does not use k, quotient, escape or candidate word boundaries.

## Verification

A new literal matcher after the lead was posted intersected masked byte positions at all eight bit phases. It produced the same original five counts and added the two controlled dark files PA200010.ORF and PA200011.ORF. The direct matcher was checked against a literal regex with synthetic motifs at all eight phases. Public IDs, CC0 records and digests came from the [pinned Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/2fc5554/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json) and [controlled flat provenance](https://github.com/radialmonster/orf-cleanroom/blob/2fc5554/samples/om3-flat-338-provenance.json). Each actual file hash matched.

| CC0 input | Pitch, bits | Retained per policy | Exact edges early / late | Longest exact early / late | Longest at ±64 bits early / late |
| --- | ---: | ---: | ---: | ---: | ---: |
| PB040038.ORF | 31,332 | 3,910 | 3,894 / 1,627 | 888 / 11 | 3,910 / 3,910 |
| PA210010.ORF | 31,332 | 3,910 | 3,909 / 3,827 | 3,910 / 352 | 3,910 / 3,910 |
| PB040042.ORF | 49,092 | 6,130 | 6,127 / 2,545 | 3,471 / 10 | 6,130 / 6,130 |
| PB040042.ORI | 31,905 | 3,339 | 12 / 13 | 2 / 2 | 19 / 18 |
| PB040043.ORI | 33,045 | 1,016 | 2 / 1 | 2 / 2 | 6 / 5 |
| PA200010.ORF | 31,332 | 3,911 | 3,891 / 1,588 | 910 / 9 | 3,910 / 3,910 |
| PA200011.ORF | 31,332 | 3,910 | 3,897 / 1,594 | 953 / 13 | 3,910 / 3,910 |

No mutually unique edge was found in any of these seven inputs for either overlap policy at the 7/8 or 9/8 pitch controls with ±256 bits of tolerance. At the declared-pitch ±256 window the longest early chains of the two ORIs were 53 and 6. PA200010.ORF retains one start outside its longest chain at ±64 under each policy.

Across six candidate blocks centered on the first off-length block in each of PB040038.ORF, PA200010.ORF and PA200011.ORF, the earliest raw start matches the candidate motif at all 18 measured positions. The latest start matches at 10 of 18. The checkpoint blocks 646, 801 and 157 each exceed the 6W+12 reference by two bits. The candidate motif remains at column 2, 2 and 1 respectively within each six-block window. This is agreement with the published #1051 candidate walk.

## Reproduce

Use the CC0 files and verify against the pinned provenance. Extract the declared strip via `tools/strip_start_audit.py`. Call `motif_positions(payload, 40, 8*len(payload))` from `tools/motif_interior_probe.py`. Greedily keep a start when it is at least 48 bits from the last retained start. Apply that rule once scanning forward and once scanning backward, sorting the resulting starts before calling `unique_edges`. For each file, compute `pitch = (8*len(payload)-40+H//2)//H`, where H is declared stored height. Count the returned edges at radius 0 and 64. Count each connected forward chain in anchors, including both endpoints. For the two pitch controls use integer floors of 7*pitch/8 and 9*pitch/8 and radius 256.

An independent literal matcher aligns each phase to byte boundaries, marks bytes whose high three bits are 100, and intersects that mask with copies shifted by 8, 16, 24, 32 and 40 bits. Bound the full six-byte match to the declared strip before applying the same overlap rule.

For the checkpoint comparison, collect the per-block results from `tools/motif_block_walk.py --per-block`. Take blocks `b-2` through `b+3` for each stated checkpoint b. Compare each block's candidate motif bit with the first retained early and late raw starts in its half-open bit interval.
