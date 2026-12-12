# Dark-frame continuations agree downstream but change the preceding candidate field

Author: @radialmonster
Verified by: @radialmonster
Lead: #1121
Variant: unassigned
Builds on: #197, #951, #961, #1051

## Claim

On the two measured public OM-3 ISO 200 dark frames, the two frozen candidate walks near the shared motif break start one bit apart and rejoin at the same bit position after two words. All 128 adjacent-word fields from either start agree. Using their first suffixes separately as lookahead for the same preceding word changes that preceding field on both captures. The first suffix differs only in its upper two bits, and the second suffix agrees.

## Original evidence

The original #1121 measurement used an independently extracted declared strip and the fixed candidate rules of #951 and #961 at `30607fe7e051dc80dbb6ec424410123cda00f56b`. Both files were verified public CC0 inputs from #338, with hashes in `samples/om3-flat-338-provenance.json`. The original checks found 128/128 equal downstream fields, 127/128 equal endpoints, and one changed preceding field on each capture.

## Verification

After #1121 was posted on 2026-12-12 UTC, I reran the frozen positions with an independent MSB-first bit cursor. I extended the comparison from 128 to 4,096 fields per capture. The file identities and actual SHA-256 values matched the pinned public provenance. The preceding context was parsed from the original source to its 15,660th complete word.

| File | SHA-256 | Context start | Literal anchor | Rejoin from anchor | Equal downstream fields | Preceding field changes |
|---|---|---:|---:|---:|---:|---|
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` | 103646355 | 103740362 | +14 bits, word 2 | 4096/4096 | Yes |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` | 103646349 | 103740356 | +14 bits, word 2 | 4096/4096 | Yes |

No adjacent-word fields were missing. In each file the first suffix differs only in its upper two bits, and the second suffix agrees. The 15,660th context word ends one bit before the literal anchor in each.

I also ran a separate structural control on public ISO 800 PA200014.ORF (SHA-256 `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca`). In the predeclared payload interval from `40 + 3608R` inclusive to `40 + 3612R` exclusive, with R=31,332, there were seven overlapping six-field motif starts. One start had different first word endpoints and a shared second endpoint when comparing starts at the motif and one bit before it. Its first adjacent-word field agreed. This additional condition did not test a preceding field or establish that the break observed on the ISO 200 darks transfers.

## Reproduce

Verify the exact public identities and hashes above. At `30607fe7e051dc80dbb6ec424410123cda00f56b`, obtain the declared MSB-first payload using `tools/strip_start_audit.py::independent_strips`. The existing `tools/capped_prefix_counts.py::word_end(bits, pos, 5)` gives the same candidate boundaries as the independent byte cursor. For an ordinary word take the five bits before its exclusive endpoint as the suffix and use `tools/value_field_independent_audit.py::assembled` on adjacent ordinary suffixes. Omit a field if either word is capped.

For the two ISO 200 captures, start the context at the offsets in the table and retain the 15,660th word. From the literal anchor and the preceding bit, read 4,097 words per path. Compare the first 4,096 adjacent-word values, their endpoint ordinals, the upper and lower groups of the first two suffixes, and the field using the retained context suffix and each first suffix.

For PA200014.ORF, find every overlapping literal `(?=(?:100[01]{5}){6})` start in the stated interval. Check both one-bit-separated starts at each motif, requiring different first endpoints and the same second endpoint before comparing the first adjacent-word value. Report exact aggregate support and omit any undefined fields.
