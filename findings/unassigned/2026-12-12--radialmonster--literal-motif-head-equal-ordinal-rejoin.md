# Ordinary and forced literal motif heads rejoin before shared receivers

Author: @radialmonster
Verified by: @radialmonster
Lead: #1205
Variant: unassigned
Builds on: #1201, #1197, #1183, #951, #197

## Claim

On four public OM-3 ORFs, the six-word ordinary capped k5 head ends two to seven bits before the six forced eight-bit literal fields. Both paths predict the same 17,738 exact next-tile receiver edges, each with an equal-word-ordinal rejoin within 19 following words.

## Original evidence

Use all complete overlapping six-field literal motifs after the marker. For each eligible source, predict a receiver at the end of W-6 further capped k5 words from either the end of six ordinary words or bit offset +48. Test the independently enumerated literal receiver roster and require the receiving bit position to lie in the next nominal tile. Separately, compare the first 32 continuation steps for equality of bit position at the same number of consumed words.

Tool: tools/motif_head_rejoin.py at f8b7a59ca63c4c8dc2c9a1d792fb7bd7ca02cad1, merged in f510cdb870dca4f1d8ca6280d89cb7fd09091e6b.

| Sample | Eligible motifs | Forced hits | Ordinary hits | Shared hits | Shared rejoined within 32 | Latest shared rejoin |
|---|---:|---:|---:|---:|---:|---:|
| PB040038.ORF | 6283 | 3909 | 3909 | 3909 | 3909 | 15 |
| PB040042.ORF | 10206 | 6129 | 6129 | 6129 | 6129 | 18 |
| PA200012.ORF | 6086 | 3791 | 3791 | 3791 | 3791 | 19 |
| PA210010.ORF | 7825 | 3909 | 3909 | 3909 | 3909 | 2 |

## Verification

A separate 2026-12-12 UTC run after the public lead matched all four original JSON records. Four newly tested public OM-3 ORIs also have shared receivers that rejoin within 19 following words. The ORI graphs differ on some receivers.

| Sample | Eligible motifs | Forced hits | Ordinary hits | Shared hits | Shared rejoined within 32 | Latest shared rejoin |
|---|---:|---:|---:|---:|---:|---:|
| PB040042.ORI | 4893 | 2589 | 2588 | 2577 | 2577 | 19 |
| PB040043.ORI | 1367 | 77 | 89 | 64 | 64 | 13 |
| 7800 | 11607 | 2 | 2 | 2 | 2 | 4 |
| 7804 | 11788 | 2 | 1 | 0 | 0 | — |

PB040042.ORI has 12 forced-only and 11 ordinary-only hits. PB040043.ORI has 13 forced-only and 25 ordinary-only hits. There are no cases in these holdouts where both paths hit distinct receiver positions for the same source. raw.pixls.us 7804 has three one-sided receiver hits and no shared hit. These ORI differences limit the graph equivalence to the original ORF cohort. Early rejoin accounts for why downstream receiver agreement cannot resolve the construction of the head on shared cases. Physical coordinates, field values and predictive state still require independent tests.

Under the literal pattern (100xxxxx repeated six times) the unequal head endpoints also follow from the fixed bits. Starting at zero, advance an ordinary prefix only if no forced one is crossed by its zeros and its stop bit can be one. Add one stop bit and five suffix bits. A 12-zero escape prefix is impossible at the reachable positions during these six steps. The successive reachable end sets are {6}, {12,13,14}, {18,19,20,21,22}, {25,26,27,28,29,30}, {33,34,35,36,37,38}, and {41,42,43,44,45,46}. Each step uses only constraints on its own disjoint word, so the unrestricted bits in the consumed suffix do not constrain the next step.

All inputs below matched actual SHA-256 and the public CC0 provenance.

| Input | Public name | SHA-256 |
|---|---|---|
| PB040038.ORF | PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040042.ORF | PB040042.ORF | 3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993 |
| PA200012.ORF | PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA210010.ORF | PA210010.ORF | d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e |
| PB040042.ORI | PB040042.ORI | 739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a |
| PB040043.ORI | PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |
| 7800 | OM System - OM-3 - 16bit (4:3).ORI | 5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58 |
| 7804 | OM System - OM-3 - 16bit (4:3).ORI | bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0 |

## Reproduce

Use the merged tool and the original files. The two raw.pixls.us samples have the same catalog name. Give each a separate provenance JSON array with one record containing its name, sha256 and licence set to CC0.

~~~text
python -I tools/motif_head_rejoin.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF PB040038.ORF --sample PB040042.ORF PB040042.ORF --sample PB040042.ORI PB040042.ORI --sample PB040043.ORI PB040043.ORI
python -I tools/motif_head_rejoin.py samples/om3-flat-338-provenance.json --sample PA200012.ORF PA200012.ORF --sample PA210010.ORF PA210010.ORF
python -I tools/motif_head_rejoin.py receiver-provenance.json --sample "PUBLIC NAME" "LOCAL FILE"
~~~

Compare ordinary_head_minus_48, both chain summaries and shared_receiver_equal_ordinal_rejoin.
