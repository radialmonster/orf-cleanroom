# Continuous capped k5 walks reach exact OM-3 motifs and exceed declared sample counts

Author: @radialmonster
Verified by: @radialmonster
Lead: #1201
Variant: unassigned
Builds on: #1197, #1193, #951, #197

## Claim

On seven public OM-3 ORFs, adjacent motifs reached on the earliest longest exact receiver chain are exactly one declared width apart in the uninterrupted marker-start capped k5 walk. The walk leaves excess complete six-bit words and an incomplete residual containing one or more set bits beyond the declared W×H count on each of these ORFs.

## Original evidence

The fixed-cap receiver graph selects the earliest longest exact chain by bit position. A separate uninterrupted capped k5 walk starts immediately after the literal marker and runs to the strip end. For each chain start, record whether the walk reaches its bit position exactly. The ordinal differences below use only pairs adjacent in the chain with both ends reached. The first reached chain index is zero-based.

Tool: tools/motif_receiver_chains.py at 5f56c594a180588c94c5f9fa32385430ebb43007 and merged commit 0eaa733d108b25519d7fa4e172d6c78c5b809cd3.

| Sample | Reached chain motifs | First index | Compared adjacent pairs | Word distance | Excess words | Excess word lengths | Bits at W×H / ones | Incomplete bits / ones |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| PB040042.ORF | 6129/6130 | 1 | 6128 | 8180 | 8 | 6 | 51/18 | 3/2 |
| PB040043.ORF | 78/78 | 0 | 77 | 8180 | 326 | 6 | 1960/847 | 4/3 |
| PB040038.ORF | 3910/3910 | 0 | 3909 | 5220 | 1 | 6 | 11/5 | 5/4 |
| PB040039.ORF | 202/202 | 0 | 201 | 5220 | 11 | 6 | 67/35 | 1/1 |
| PA200010.ORF | 3309/3309 | 0 | 3308 | 5220 | 4 | 6 | 25/13 | 1/1 |
| PA200012.ORF | 326/327 | 1 | 325 | 5220 | 10 | 6 | 63/28 | 3/2 |
| PA210010.ORF | 3910/3910 | 0 | 3909 | 5220 | 7 | 6 | 45/12 | 3/2 |

PB040042.ORF and PA200012.ORF each miss the first motif and then reach every remaining motif. The PB040042.ORF reached motifs are at candidate word-ordinal remainder 9 modulo W. This remainder is a candidate column and does not identify a physical pixel coordinate.

## Verification

A separate run after publication on 2026-12-12 UTC reproduced all seven original JSON records exactly. A public ISO 200 dark ORF from #338 and two public Zenodo OM-3 ORIs were added on the same fixed configuration.

| Sample | Reached chain motifs | First index | Compared adjacent pairs | Word distance | Excess words | Excess word lengths | Bits at W×H / ones | Incomplete bits / ones |
|---|---:|---:|---:|---:|---:|---|---:|---:|
| PA200011.ORF | 3307/3307 | 0 | 3306 | 5220 | 3 | 6 | 22/13 | 4/4 |
| PB040042.ORI | 33/34 | 1 | 32 | 5220 | 222 | 6, 7 | 1345/654 | 1/1 |
| PB040043.ORI | 3/4 | 1 | 2 | 5220 | 16958 | 6, 7, 8, 9, 10, 11, 12 | 105590/53391 | 0/0 |

The added ORF retains the same tail pattern. Both ORIs retain declared-width spacing on the reached adjacent pairs but have wider complete excess words. PB040043.ORI exhausts all bits at its last complete word, with no incomplete residual. The tail pattern is scoped to the tested ORFs. Whether the excess words are part of the actual code stream, framing, or a consequence of this candidate grammar remains open.

All input identities and actual SHA-256 matched the public CC0 records.

| File | SHA-256 |
|---|---|
| PB040042.ORF | 3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993 |
| PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040039.ORF | 48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3 |
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA210010.ORF | d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e |
| PA200011.ORF | a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3 |
| PB040042.ORI | 739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a |
| PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |

## Reproduce

Use the merged tool, the checked-in CC0 provenance and the originals below. Read strip_accounting. Substitute local paths as needed.

~~~text
python -I tools/motif_receiver_chains.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --strip-accounting --sample PB040038.ORF PB040038.ORF --sample PB040039.ORF PB040039.ORF --sample PB040042.ORF PB040042.ORF --sample PB040042.ORI PB040042.ORI --sample PB040043.ORF PB040043.ORF --sample PB040043.ORI PB040043.ORI
python -I tools/motif_receiver_chains.py samples/om3-flat-338-provenance.json --strip-accounting --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF --sample PA200012.ORF PA200012.ORF --sample PA210010.ORF PA210010.ORF
~~~
