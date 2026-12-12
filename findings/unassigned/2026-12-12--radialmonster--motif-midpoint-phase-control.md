# Half-pitch phase restores common support for exact OM-3 receiver chains

Author: @radialmonster
Verified by: @radialmonster
Lead: #1197
Variant: unassigned
Builds on: #1193, #1183, #197

## Claim

A fixed half-pitch translation restores common support for the phase-preserving shifted receiver comparison on two public Zenodo OM-3 ORFs where the original grid has no eligible sources. The restored sets contain exact chains of 3,909 and 6,129 transitions and zero edges at all 32 nonzero shifts. The result repeats on two separately sourced OM-3 flat-cohort files.

## Original evidence

From each complete literal source motif, predict a receiver with the fixed W-6 capped k5 walk before consulting the literal receiver roster. Keep the unshifted prediction in the original next nominal tile. In each of the two frozen grids, the original and translated by half the pitch, every offset in -1,024 through +1,024 bits at a step of 64 must permit a complete 48-bit receiver in the next tile. Score the original, midpoint, intersection and union cohorts separately. The longest chain column counts transitions.

Tool tools/motif_receiver_chains.py at a469fee66074a569b163ed5d461ca525bb330c2f, merged in 35633a0a7fc0bebb82190365758325191029f31d. All six originals are public CC0 Zenodo record 23923547.

| Sample | All predictions | Original support | Midpoint support | Intersection | Union | Midpoint exact edges | Midpoint exact chain | Largest midpoint shift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PB040042.ORF | 10206 | 0 | 10206 | 0 | 10206 | 6129 | 6129 | 0 |
| PB040043.ORF | 7454 | 7199 | 7216 | 6976 | 7439 | 3611 | 77 | 0 |
| PB040042.ORI | 4892 | 4599 | 4472 | 4263 | 4808 | 2414 | 22 | 0 |
| PB040043.ORI | 1367 | 1253 | 1188 | 1141 | 1300 | 71 | 3 | 0 |
| PB040038.ORF | 6283 | 0 | 6283 | 0 | 6283 | 3909 | 3909 | 0 |
| PB040039.ORF | 5991 | 5653 | 5479 | 5144 | 5988 | 3457 | 195 | 0 |

The extreme negative offset crosses the lower nominal tile edge for all 6,283 fixed-count predictions in PB040038.ORF and all 10,206 in PB040042.ORF. The midpoint restores all of those sources. On PB040042.ORI the midpoint selection shortens the exact chain from 33 to 22, and the union retains 33. This shows why common-support choices must accompany reported chain lengths.

## Verification

All six JSON records from a new 2026-12-12 UTC post-lead run matched exactly. An additional public CC0 OM-3 capture cohort from #338 supplies one ISO 200 dark, one ISO 800 dark and one white frame. All three files are newly measured for this lead and retain the same frozen offsets and grids.

| Sample | All predictions | Original support | Midpoint support | Intersection | Union | Midpoint exact edges | Midpoint exact chain | Largest midpoint shift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PA200010.ORF | 6304 | 0 | 6303 | 0 | 6303 | 3906 | 3308 | 0 |
| PA200012.ORF | 6085 | 5649 | 5751 | 5319 | 6081 | 3577 | 324 | 0 |
| PA210010.ORF | 7825 | 0 | 7825 | 0 | 7825 | 3909 | 3909 | 0 |

The ISO 200 dark and white controls both reproduce the zero-original-support and midpoint-restoration pattern. The ISO 800 dark has support on both grids. The white frame's raw fixed pitch also reaches 3,909 transitions. A long chain under these controls describes repeatable bit positions. It does not settle the origin of physical rows or the encoding of sample values.

| Public input | SHA-256 |
|---|---|
| PB040042.ORF | 3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993 |
| PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |
| PB040042.ORI | 739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a |
| PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040039.ORF | 48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3 |
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA210010.ORF | d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e |

## Reproduce

Use the merged tool and the listed verified originals. Compare midpoint_control across the original and midpoint grids and their intersection and union.

~~~text
python -I tools/motif_receiver_chains.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --shifted-control --midpoint-control --sample PB040038.ORF PB040038.ORF --sample PB040039.ORF PB040039.ORF --sample PB040042.ORF PB040042.ORF --sample PB040042.ORI PB040042.ORI --sample PB040043.ORF PB040043.ORF --sample PB040043.ORI PB040043.ORI
python -I tools/motif_receiver_chains.py samples/om3-flat-338-provenance.json --shifted-control --midpoint-control --sample PA200010.ORF PA200010.ORF --sample PA200012.ORF PA200012.ORF --sample PA210010.ORF PA210010.ORF
~~~
