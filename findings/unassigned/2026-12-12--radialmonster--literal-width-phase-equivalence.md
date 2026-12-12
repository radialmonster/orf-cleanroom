# Shifted k4 and literal k5 close the white motif intervals but differ on dark controls

Author: @radialmonster
Verified by: @radialmonster
Lead: #1127
Variant: unassigned
Builds on: #197, #868, #1031, #1035, #1124

## Claim

Two fixed candidate width-and-phase interpretations close the measured intervals on saturated-white PA210010.ORF: k=5 at the literal motif endpoints and k=4 one bit before both endpoints. On the two measured ISO 200 darks, literal k=5 closes the reserved intervals, while shifted k=4 fails many. Both interpretations use the same permissive 24-bit cap. Exact closure means W complete candidate words and zero residual within the nominated interval.

## Original evidence

The original #1127 run used the public #338 captures, with the following fixed phases and reserved source indices. It selected intervals only when both independently prescribed literal anchor positions matched.

| Public file | Phase | Reserved indices | Eligible | Literal k5 exact | Shifted k4 exact |
|---|---:|---|---:|---:|---:|
| PA200010.ORF | 41 | 44–800 | 757 | 757 | 304 |
| PA200011.ORF | 43 | 182–540 | 359 | 359 | 150 |
| PA210010.ORF | 147 | 44–3910 | 3867 | 3867 | 3867 |

## Verification

After #1127 was posted on 2026-12-12, an independent three-byte MSB-first lookahead reproduced all six exact reserved totals. I verified all three actual files against their exact public CC0 records in `samples/om3-flat-338-provenance.json`. The wider walk included the published run from its first retained anchor, adding 108 earlier intervals to the reserved set. This range includes the earlier pilot windows and 36 additional intervals outside both the pilot and reserved sets. All 108 additional intervals passed the independent literal anchor check.

| Public file | SHA-256 | Additional indices | Literal k5 exact | Shifted k4 exact |
|---|---|---|---:|---:|
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` | 2–43 | 42/42 | 20/42 |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` | 158–181 | 24/24 | 10/24 |
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` | 2–43 | 42/42 | 42/42 |

Thus the full published white recurrence supports both width-and-phase candidates on 3,909/3,909 consecutive intervals. Across the two verified dark runs, literal k=5 is exact on 1,182/1,182 intervals and shifted k=4 on 484/1,182. The word-count and endpoint observations do not identify which vertices correspond to physical rows.

## Reproduce

At `30607fe7e051dc80dbb6ec424410123cda00f56b`, verify the three public files by SHA-256 and read their declared strips with `tools/strip_start_audit.py::independent_strips`. All three have W=5220, H=3912 and a 40-bit startup marker. For each index above evaluate `p(j) = 40 + phase + 31332*j` and require literal `(?:100[01]{5}){6}` support in the MSB-first payload at both p(j) and p(j+1).

Run `tools/capped_prefix_counts.py::word_end(bits, pos, k)` repeatedly with k=5 on [p(j),p(j+1)) and with k=4 on [p(j)-1,p(j+1)-1). Keep the same cap of twelve zeros and twelve literal bits in both cases. Reject any next word whose exclusive endpoint passes the right bound. Count an exact interval only if the complete count equals 5220 and the final endpoint equals the right bound. Record anchor omissions separately.
