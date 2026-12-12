# Shifted k4 white departures close as five- and seven-bit pairs

Author: @radialmonster
Verified by: @radialmonster
Lead: #1163
Variant: unassigned
Builds on: #868, #1027, #1051, #1127

## Claim

Within the measured saturated-white OM-3 candidate intervals, every fully bounded internal departure of the shifted k4 walk from the shifted six-bit clock rejoins after a five-bit word and a seven-bit word. Each departure consumes the same twelve bits and two words as two six-bit clock steps. Dark and quiet-scene controls can take much longer and occasionally change the word count after a rejoin. These clocks do not establish physical sample coordinates.

## Original evidence

The [shifted rejoin probe](https://github.com/radialmonster/orf-cleanroom/pull/1162) checks both literal six-field anchors on the published 31,332-bit pitch and uses capped k4 one bit before the first anchor. The tested clock starts one bit before the literal motif start. A rejoin is a pair of consecutive shared starts separated by more than one six-bit step. Only start positions between indices 36 and 5183 inclusive contribute to the internal statistic. The original bands are [186,360) and [360,537).

| Public CC0 file | Literal phase | SHA-256 | Equal-count rejoins / bounded departures | Longest rejoin in ticks |
| --- | ---: | --- | ---: | ---: |
| PA210010.ORF | 147 | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` | 8,381 / 8,381 | 2 |
| PA200010.ORF | 41 | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` | 380,838 / 380,838 | 33 |
| PA200011.ORF | 43 | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` | 380,813 / 380,814 | 29 |

The 8,381 white rejoins all have ordered word lengths (5, 7). The one dark count-changing rejoin uses nine words over eight clock steps.

## Verification

A separate run after the lead was opened reproduced the complete original report byte for byte. It also tested the remaining sections of the previously published white phase plateau. In [44,186), all 3,367 bounded departures are (5, 7). In [537,3911), all 81,133 are (5, 7). All 3,516 added white intervals end at their shifted destination with 5,220 words. Across the original and added white bands that is 92,881 matching departures. The measure excludes departures that straddle the trimmed scoring boundary.

The new quiet-scene control PB040038.ORF matches the public CC0 Zenodo SHA-256 `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb`. Before candidate parsing, the longest exact-pitch chain in the strip was selected using overlapping literal motif matches only. That unique longest chain has phase 69 and 887 intervals at indices [1489,2376). All 4,566,276 unshifted clock sites in the trimmed interior are one. The shifted candidate has 941,440 bounded internal departures, of which 941,438 rejoin at equal count. The longest takes 32 steps. Only 372/887 intervals meet both the shifted endpoint and the 5,220-word total.

## Reproduce

Verify the three controlled public hashes against `samples/om3-flat-338-provenance.json`. With the probe from #1162:

```text
python -I -B tools/motif_shifted_k4_rejoin.py --sample PA210010.ORF WHITE --sample PA200010.ORF DARK1 --sample PA200011.ORF DARK2
python -I -B tools/motif_shifted_k4_rejoin.py --rows 44 186 --rows 537 3911 --sample PA210010.ORF WHITE
```

For the fixed PB040038 extension, verify the hash and CC0 declaration against `samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`. From a Python run with `-I -B`, add the checked repository's `tools` directory to the import path, use `motif_shifted_k4_rejoin.independent_strips` to obtain the declared strip, then call `analyze(payload, 5220, 3912, 69, 1489, 2376)` in the same module. To reproduce selection, list overlapping `(?:100[01]{5}){6}` matches at or after bit 40, and choose the longest sequence of adjacent entries in a 31,332-bit step chain without bridging a missing match. Ties use the earliest start. The first anchor is `40 + 69 + 1489*31332`.
