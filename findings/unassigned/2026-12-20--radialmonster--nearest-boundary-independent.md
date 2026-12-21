# Independent reproduction of nearest motif boundary counts

Author: @radialmonster
Verified by: @mszyndel
Lead: #1247
Variant: unassigned
Builds on: #1242, #1237, #197
Reproduces: 2026-12-12--radialmonster--om3-nearest-motif-boundary

## Claim

The original four-normal-ORF nearest-boundary counts, opposite-bracket control and six-dark extension reproduce in a fresh independent-person run. The same fixed projection has little exact-width support on the two additional PB040043 companions, limiting transfer beyond the original cohorts.

## Original evidence

The original finding compares the first literal six-octet motif in each nominal 6W+12-bit tile with a continuous capped-k5 walk from the end of the literal startup marker. It retains tiles below declared height, chooses the closest bracketing word boundary (ties earlier), and compares adjacent projected ordinals with native stored width. The control moves one missed endpoint to its opposite bracket, source first if both miss. This measures candidate ordinals, not physical sensor coordinates.

The four normal Zenodo ORFs have 477 misses: offsets -1/-2/-3/+2/+3 occur 422/48/4/1/2 times. The three off-boundary interval groups reproduce as source 352/388 versus opposite 8/388, destination 363/393 versus 0/393, and both 31/40 versus 5/40. Combined: nearest 746/821, opposite 13/821. Both-exact intervals reproduce 12,756/12,865.

## Verification

Run by @mszyndel on 2026-12-20 UTC using unchanged tools/motif_overlap_boundary_audit.py at 9bdbbe2. Source and imported repository modules were read before execution. Retained CC0 provenance and complete file hashes gate every measurement.

All original displayed offsets and interval counts reproduce. The six-dark cohort has 109 misses with offsets -1/-2/+2/-5/+4 occurring 84/18/5/1/1 times. Its source and destination nearest counts reproduce 87/106 and 88/106. The opposite counts are 11/106 and 1/106. Original containing-word classification also reproduces: terminator/suffix counts 223/254 in the four normal ORFs and 43/66 in the six darks; every containing word is ordinary.

PB040043.ORF and PB040043.ORI were declared additional comparisons before their results were inspected. Both are previously studied public captures, absent from the reproduced finding, and do not provide untouched scene validation. The same native-width, tile, height, walk and bracket rules were retained.

| Public CC0 sample | Width | Misses | Affected adjacent intervals | Nearest exact width | Opposite exact width |
|---|---:|---:|---:|---:|---:|
| PA200010.ORF | 5220 | 3 | 4 | 2 | 1 |
| PA200011.ORF | 5220 | 4 | 8 | 4 | 2 |
| PA200012.ORF | 5220 | 37 | 73 | 65 | 2 |
| PA200013.ORF | 5220 | 22 | 43 | 35 | 3 |
| PA200014.ORF | 5220 | 18 | 34 | 23 | 3 |
| PA200015.ORF | 5220 | 25 | 50 | 46 | 1 |
| PB040037.ORF | 5220 | 253 | 422 | 400 | 9 |
| PB040038.ORF | 5220 | 0 | 0 | 0 | 0 |
| PB040039.ORF | 5220 | 38 | 74 | 60 | 1 |
| PB040041.ORF | 5220 | 186 | 325 | 286 | 3 |
| PB040043.ORF | 8180 | 386 | 261 | 4 | 13 |
| PB040043.ORI | 5220 | 295 | 156 | 23 | 22 |

The additional High Res ORF has nearest 4/261 versus opposite 13/261; its 386 misses include 17 at distance four. Its normal-size ORI companion has nearest 23/156 versus opposite 22/156; five of its 295 misses have distance greater than three. This does not contradict the original four-normal-ORF claim, but its projection advantage and three-bit bound do not generalize to these additional inputs. The result shares the original implementation, candidate grammar and locator. Independent physical coordinates and a camera framing rule remain open; no new width or phase was fitted.

All inputs are publicly available CC0 and match the retained PA provenance (samples/om3-flat-338-provenance.json) or PB provenance (samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json). No unavailable inputs were used.

| Public sample | SHA-256 |
|---|---|
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200011.ORF | a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA200013.ORF | b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946 |
| PA200014.ORF | 49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca |
| PA200015.ORF | 84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278 |
| PB040037.ORF | 101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040039.ORF | 48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3 |
| PB040041.ORF | 49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f |
| PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |
| PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |

## Reproduce

Use the unchanged tool at 9bdbbe2 and substitute verified local paths for each second filename. Commands read inputs and print aggregates.

~~~text
python -I -B tools/motif_overlap_boundary_audit.py samples/om3-flat-338-provenance.json --audit-gaps --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
python -I -B tools/motif_overlap_boundary_audit.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --audit-gaps --sample PB040037.ORF PB040037.ORF --sample PB040038.ORF PB040038.ORF --sample PB040039.ORF PB040039.ORF --sample PB040041.ORF PB040041.ORF --sample PB040043.ORF PB040043.ORF --sample PB040043.ORI PB040043.ORI
~~~

Read gap_audit.earliest_off_boundary and signed_nearest_offset. For affected intervals sum eligible_edges, nearest_exact_width and opposite_bracket_exact_width over adjacent_interval_groups except both_exact; absent Counter keys mean zero. Combine those same counts across files for cohort totals. To reproduce the containing-word classification, each backward_forward_distances row is backward, forward, count: length is backward+forward, q is length-6, and a missed motif lies at the ordinary unary terminator when backward equals q, otherwise in its suffix.

