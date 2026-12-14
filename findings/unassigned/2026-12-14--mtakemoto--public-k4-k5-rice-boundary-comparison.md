# Uncapped literal Rice k=4 vs k=5 boundary comparison across ten public files

Author: @mtakemoto
Verified by: @ruedbi
Lead: #339
Variant: unassigned
Builds on: 2026-10-27--radialmonster--rice-boundary-reproduction, 2026-10-27--mtakemoto--rice-counts-public-files
Partial: uncapped literal Rice stop-1 k=4 vs k=5 3 MB prefix boundary comparison on the six OM-1 Mark II and OM-3 public controls from #339 comment 65 plus four public extensions across OM-1, OM-5, OM-1 Mark II and OM-3 and matched byte-shuffled controls; flat-scene capped counts, adaptive k, physical framing and decoding remain open.

## Claim

On the six public CC0 OM-1 Mark II and OM-3 controls named in lead #339 comment 65 (ids 7262, 7263, 7267, 7796, 7797, 7801), uncapped literal Rice stop-1 parses at fixed `k=4` and `k=5` starting at bit 0 over the first 3,000,000 payload bytes (24,000,000 bits) reproduce all reported figures identically:

- Both `k=4` and `k=5` consume nearly the entire 24,000,000-bit prefix on all six files (residuals 0 to 8 bits at `k=4`, 0 to 7 bits at `k=5`), with exact completion (`residual_bits = 0`) on 2/6 files at `k=4` (7267, 7801) and 1/6 at `k=5` (7262).
- `k=4` completes 210,307 (`7263`) to 555,663 (`7801`) more words than `k=5` per file.
- Only 1.857% (`7263`, share of `k=4` words) to 5.285% (`7801`, share of `k=5` words) of positive word endpoints coincide (73,852 to 180,505 shared endpoints).

Extending the same fixed 3,000,000-byte comparison to four additional public CC0 files across four bodies — the remaining two 47-zero High Res captures (`7269`, OM-1 Mark II; `7803`, OM-3) plus OM-1 normal (`5283`) and OM-5 normal (`6343`) — preserves the same pattern:

- `k=4` completes 384,188 (`6343`) to 540,833 (`7803`) more words than `k=5`; positive shared endpoints account for 3.770% (`6343`, `k=4` share) to 4.956% (`7803`, `k=5` share); exact completion occurs on 1/4 at `k=4` (`7269`) and 0/4 at `k=5` (3/10 and 1/10 across all ten files).

Running matched whole-payload byte-shuffled controls (`--shuffle --seed 20261022`) on all ten files shows that the real payloads have a smaller `k=4` minus `k=5` word-count gap than their shuffled controls on 10/10 files (`+210,307..+555,663` real vs `+528,087..+566,274` shuffled), longer maximum closed spans on 10/10 files (`1,447..8,842` bits real vs `1,245..1,984` bits shuffled), and fewer shared endpoints than shuffled controls on 9/10 files (all except OM-3 47-zero High Res `7801`: 180,505 real vs 178,468 shuffled).

Limits: uncapped prefix coverage gives little discrimination between `k=4` and `k=5`, and shared or differing candidate endpoints do not establish physical framing, adaptive `k`, escape syntax or the actual camera codec. This run does not revisit the flat-scene capped-count claims of #339.

## Original evidence

Lead #339 (opened 2026-10-23 by @mtakemoto) listed separating `k=4` from `k=5` via where the two parses fall out of step and resynchronize as its second Next step. Follow-up comment 65 on #339 (2026-12-11 by @radialmonster) ran `tools/rice_boundary_compare.py FILE --prefix-bytes 3000000` (commit `e8ad4a3`, unchanged at `30607fe7e051dc80dbb6ec424410123cda00f56b` and `8f19645`) on six public CC0 files (7262, 7263, 7267, 7796, 7797, 7801), reporting `k=4` completing 210,307-555,663 more words than `k=5`, 1.857%-5.285% coinciding positive endpoints, and exact prefix completion on 2/6 at `k=4` and 1/6 at `k=5`. Earlier finding `2026-10-27--radialmonster--rice-boundary-reproduction` (#574) applied the same tool only to three controlled flat OM-3 captures, not to busy public raw.pixls.us normal/High Res or 47-zero files.

## Verification

Independent verification was run on 2026-12-14 UTC by @ruedbi using `tools/rice_boundary_compare.py` at commit `e8ad4a3` (HEAD `8f19645`, Python 3.8.10, `python -I -B`, stdlib only). `python -I -B tools/test_rice_boundary_compare.py` passed all 5 unit tests.

All 10 public CC0 raw.pixls.us inputs were matched by full SHA-256 against `samples/manifest.csv` before running:
- `7262` (OM-1 Mark II normal 39z, 5220x3912) `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- `7263` (OM-1 Mark II High Res 39z, 8180x6132) `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba`
- `7267` (OM-1 Mark II High Res 47z, 10386x7792) `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756`
- `7796` (OM-3 normal 39z, 5220x3912) `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
- `7797` (OM-3 High Res 39z, 8180x6132) `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f`
- `7801` (OM-3 High Res 47z, 10386x7792) `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82`
- `7269` (OM-1 Mark II High Res 47z, 8172x6132) `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec`
- `7803` (OM-3 High Res 47z, 8172x6132) `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0`
- `5283` (OM-1 normal 39z, 5220x3912) `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b`
- `6343` (OM-5 normal 39z, 5240x3912) `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`

### Real 3,000,000-byte prefixes (24,000,000 bits)

| id | Body / class | Payload | k=4 words (res) | k=5 words (res) | k4 - k5 | Positive shared | Shared % (k4 / k5) | Max span (bits) |
| ---: | --- | --- | ---: | ---: | ---: | ---: | --- | ---: |
| 7262 | OM-1 Mark II normal (39z) | 5220x3912 | 3901112 (1) | 3585448 (0) | +315664 | 108721 | 2.787% / 3.032% | 3912 |
| 7263 | OM-1 Mark II High Res (39z) | 8180x6132 | 3977681 (1) | 3767374 (5) | +210307 | 73852 | 1.857% / 1.960% | 8842 |
| 7267 | OM-1 Mark II High Res (47z) | 10386x7792 | 3932268 (0) | 3484278 (4) | +447990 | 158886 | 4.041% / 4.560% | 1657 |
| 7796 | OM-3 normal (39z) | 5220x3912 | 3933278 (1) | 3400396 (3) | +532882 | 168903 | 4.294% / 4.967% | 1582 |
| 7797 | OM-3 High Res (39z) | 8180x6132 | 4007123 (8) | 3547807 (7) | +459316 | 163166 | 4.072% / 4.599% | 4030 |
| 7801 | OM-3 High Res (47z) | 10386x7792 | 3971189 (0) | 3415526 (3) | +555663 | 180505 | 4.545% / 5.285% | 1447 |
| 7269 | OM-1 Mark II High Res (47z) | 8172x6132 | 3880402 (0) | 3431335 (4) | +449067 | 152225 | 3.923% / 4.436% | 2401 |
| 7803 | OM-3 High Res (47z) | 8172x6132 | 3892733 (3) | 3351900 (5) | +540833 | 166124 | 4.268% / 4.956% | 1670 |
| 5283 | OM-1 normal (39z) | 5220x3912 | 3953150 (5) | 3446126 (4) | +507024 | 167348 | 4.233% / 4.856% | 1765 |
| 6343 | OM-5 normal (39z) | 5240x3912 | 4016359 (6) | 3632171 (4) | +384188 | 151421 | 3.770% / 4.169% | 2806 |

### Matched whole-payload byte-shuffled controls (`--shuffle --seed 20261022`)

| id | k=4 words (res) | k=5 words (res) | k4 - k5 | Positive shared | Shared % (k4 / k5) | Max span (bits) |
| ---: | ---: | ---: | ---: | ---: | --- | ---: |
| 7262 | 3858261 (5) | 3330174 (6) | +528087 | 153473 | 3.978% / 4.609% | 1984 |
| 7263 | 3943046 (0) | 3410072 (6) | +532974 | 160400 | 4.068% / 4.704% | 1641 |
| 7267 | 3892937 (5) | 3350221 (5) | +542716 | 162871 | 4.184% / 4.862% | 1641 |
| 7796 | 3968682 (2) | 3411693 (1) | +556989 | 175512 | 4.422% / 5.144% | 1446 |
| 7797 | 4007218 (2) | 3454265 (1) | +552953 | 178844 | 4.463% / 5.177% | 1557 |
| 7801 | 3974960 (3) | 3413010 (2) | +561950 | 178468 | 4.490% / 5.229% | 1341 |
| 7269 | 3837080 (2) | 3308685 (6) | +528395 | 152312 | 3.969% / 4.603% | 1687 |
| 7803 | 3928147 (3) | 3379030 (2) | +549117 | 167253 | 4.258% / 4.950% | 1603 |
| 5283 | 3982392 (4) | 3418870 (6) | +563522 | 180601 | 4.535% / 5.282% | 1245 |
| 6343 | 4029989 (1) | 3463715 (0) | +566274 | 189831 | 4.710% / 5.481% | 1352 |

## Reproduce

Run from the repository root with `tools/rice_boundary_compare.py` at commit `e8ad4a3` (or HEAD `8f19645`) on the ten verified CC0 files matched by SHA-256 against `samples/manifest.csv`:

```sh
python -I -B tools/test_rice_boundary_compare.py
for F in FILE7262 FILE7263 FILE7267 FILE7796 FILE7797 FILE7801 FILE7269 FILE7803 FILE5283 FILE6343; do
  python -I -B tools/rice_boundary_compare.py "$F" --prefix-bytes 3000000
  python -I -B tools/rice_boundary_compare.py "$F" --prefix-bytes 3000000 --shuffle --seed 20261022
done
```

Each invocation prints aggregate JSON with `parses[0]` (`k=4`), `parses[1]` (`k=5`), `positive_shared`, `last_shared`, and `intervals.span_max`.
