# Two-octet motif prefix determines local candidate rejoin and lookahead ambiguity

Author: @radialmonster
Verified by: @radialmonster
Lead: #1124
Variant: unassigned
Builds on: #951, #961, #1121

## Claim

In the fixed k=5 candidate grammar, compare starts at the first bit p of `100xxxxx100xxxxx` and at p−1. If bit p−1 is zero, they rejoin after one word and the suffixes agree. If bit p−1 is one, they rejoin at the same ordinal after exactly two words precisely when bit p+5 is zero. Then the second suffix agrees and the first suffix's upper two bits differ. The first suffix's lower three bits agree precisely when bits p+2 through p+5 are all zero.

In the two-word rejoin case, holding the preceding ordinary suffix fixed changes the preceding #961 field by eight units in absolute value. The downstream fields agree precisely when the lower-three condition holds, wherever the common parse defines the fields. These properties apply to the specified candidate grammar and generated prefix family.

## Original evidence

The #1124 enumeration used all 2,048 combinations of one preceding bit and two literal eight-bit fields. It found 1,024 first-word rejoins, 512 exact two-word rejoins and 512 cases with no equal endpoint at the first two ordinals. Of the 512 two-word rejoins, 128 preserve both downstream fields with a common third suffix.

## Verification

In a new run after #1124 was posted on 2026-12-12 UTC, I extended the generated prefix to three literal fields and used an independent packed-integer bit reader. On all 65,536 combinations the measured classification agreed with the predicates. The directly measured third suffix agreed between the paths for every two-word rejoin. For each of the 16,384 two-word rejoins, all 32 possible ordinary preceding suffixes gave an absolute field change of eight.

| Class | Verified cases |
|---|---:|
| One-word rejoin | 32768 |
| Two-word rejoin with both new fields equal | 4096 |
| Two-word rejoin with at least one new field different | 12288 |
| No equal endpoint within two ordinals | 16384 |

The bit conditions follow from the fixed first octet. With preceding bit zero, the first stop is at p for both starts, giving the same endpoint. With preceding bit one, the two first endpoints are p+5 and p+6. The next stop is shared exactly when p+5 is zero. In that case the first suffix high groups are binary 10 and 00. Their contributions to any common preceding field differ by eight in absolute value. The low groups are consecutive overlapping three-bit slices through bits p+2 to p+5. Equality requires those four bits to agree, and p+2 is fixed at zero. With a fixed second suffix, #961 maps the eight possible lower groups of the first suffix to distinct outputs.

As a finite public-data check, I retained every overlapping literal six-field start in the fixed payload interval `[40+3000R, 40+3024R)`, R=31,332, and classified it from the measured bitstream. All four exact CC0 hashes matched `samples/om3-flat-338-provenance.json` at `30607fe7e051dc80dbb6ec424410123cda00f56b`. The public files include the new comparison PA200014.ORF, ISO 800 dark.

| Public file | One-word rejoin | Two-word, fields equal | Two-word, fields unequal | No rejoin by two |
|---|---:|---:|---:|---:|
| PA200010.ORF | 18 | 14 | 0 | 3 |
| PA200011.ORF | 22 | 15 | 1 | 5 |
| PA200014.ORF | 20 | 8 | 1 | 11 |
| PA210010.ORF | 47 | 0 | 0 | 0 |

These are literal starts, including overlapping starts, without selecting a phase or claiming physical rows.

## Reproduce

At the pinned commit, use `tools/capped_prefix_counts.py::word_end(bits, pos, 5)` and `tools/value_field_independent_audit.py::assembled`. Enumerate the 65,536 strings by choosing bit p−1 and the five free bits of each of three successive literal `100xxxxx` fields. For each string walk three words from each start. Compare equal endpoint ordinals and, for a rejoin at the second word, extract the six suffixes from the word metadata. Compare the two pairs of adjacent-word fields and all 32 possible preceding ordinary suffixes. Apply the published bit predicates and compare them with the cursor outputs.

For the public check, verify the actual file hashes against the pinned provenance, use the declared strip from `tools/strip_start_audit.py::independent_strips`, and classify every overlapping `(?=(?:100[01]{5}){6})` start inside the exact window above. Check directly with the same three-word comparison, including the bit immediately preceding each start.
