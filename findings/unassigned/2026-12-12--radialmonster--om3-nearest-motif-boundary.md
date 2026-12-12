# Nearest candidate boundaries recover most affected OM-3 motif intervals

Author: @radialmonster
Verified by: @radialmonster
Lead: #1247
Variant: unassigned
Builds on: #1242, #1237, #1051, #197

## Claim

On four public Zenodo OM-3 captures, every earliest literal motif missed by the fixed k5 walk lies within three bits of a continuous candidate boundary. Projecting to the nearest boundary preserves one stored-width step on most adjacent affected intervals. A separate #338 dark cohort shows the same concentration with two misses further than three bits.

## Original evidence

Take the first literal motif per fixed nominal 31,332-bit tile and compare its start with the complete bounded capped-k5 walk from bit 40. Select the closer bracketing boundary, earlier in a tie. For pairs in consecutive occupied tiles, compare projected boundary ordinals with the stored width of 5,220.

| Public Zenodo CC0 file | Earliest misses | Nearest boundary one bit earlier | Any later literal hit in missed tile |
|---|---:|---:|---:|
| PB040037.ORF | 253 | 233 | 0 |
| PB040038.ORF | 0 | 0 | 0 |
| PB040039.ORF | 38 | 30 | 0 |
| PB040041.ORF | 186 | 159 | 0 |

Nearest-minus-literal offsets for all 477 misses are −1 for 422, −2 for 48, −3 for four, +2 for one, and +3 for two. One −3 case is a three-bit tie. Nearest projection yields an exact 5,220-word step on 746/821 adjacent intervals with one or more missed endpoints.

## Verification

The post-lead replay reproduces all four original JSON records exactly. A fixed comparator selects the opposite bracketing boundary at one missed endpoint, moving the source when both miss. This keeps the same intervals, other endpoint and stored-width target.

| Zenodo adjacent interval type | Nearest boundary | Opposite bracket at one missed endpoint |
|---|---:|---:|
| Source off boundary | 352/388 | 8/388 |
| Destination off boundary | 363/393 | 0/393 |
| Both off boundary | 31/40 | 5/40 |
| Combined | 746/821 | 13/821 |

Among 12,865 intervals with both literal endpoints already on continuous boundaries, 12,756 have an exact stored-width step.

Six public #338 OM-3 darks provide the expanded cohort. Nearest offsets for 109 misses are −1 for 84, −2 for 18, +2 for five, −5 for one and +4 for one. All detected misses in both cohorts occur inside ordinary candidate words. From the containing word's candidate length, 43 start at an ordinary unary terminator and 66 inside the suffix. The analogous counts in the Zenodo cohort are 223 and 254. Nearest projections give an exact-width step on 87/106 source-off intervals and 88/106 destination-off intervals across the controlled darks. No adjacent dark interval has two missed endpoints.

The ordinal steps and positions concern a single candidate grammar. They leave unresolved whether a projected boundary is a physical sensor position or whether the enclosed material encodes one row of sample values.

| Public CC0 input | SHA-256 |
|---|---|
| PB040037.ORF | `101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d` |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |
| PB040041.ORF | `49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f` |
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PA200014.ORF | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |

## Reproduce

Use `tools/motif_overlap_boundary_audit.py` at `c05683556c6635a684ef5f1177c345a1d5d67804` for the original and dark runs. Use `75df99debef5e762a24cab70f55b39f0a5549ed6` for the opposite-bracket counts. Replace each second filename with the verified local path. Read `gap_audit.signed_nearest_offset` and the aggregated `gap_audit.adjacent_interval_groups`. In `backward_forward_distances` add the two distances to get the containing word length. An ordinary word has q equal to length minus six. The motif starts at its unary terminator when backward distance equals q.

~~~text
python -I tools/motif_overlap_boundary_audit.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --audit-gaps --sample PB040037.ORF PB040037.ORF --sample PB040038.ORF PB040038.ORF --sample PB040039.ORF PB040039.ORF --sample PB040041.ORF PB040041.ORF
python -I tools/motif_overlap_boundary_audit.py samples/om3-flat-338-provenance.json --audit-gaps --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
~~~
