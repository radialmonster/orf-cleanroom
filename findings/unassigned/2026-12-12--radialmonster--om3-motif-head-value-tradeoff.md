# OM-3 literal head readings differ in magnitude and signed bias

Author: @radialmonster
Verified by: @radialmonster
Lead: #1209
Variant: unassigned
Builds on: #1205, #1201, #961, #951, #197

## Claim

In a frozen adjacent-suffix candidate diagnostic, the forced reading yields fewer values with absolute magnitude at least 8 around the literal head than the ordinary k5 reading on the three tested OM-3 ORFs. The ordinary reading has a signed mean closer to the fixed ordinal-64 control on each file. Both directions repeat on four additional public captures.

## Original evidence

Use only literal motifs with a shared exact next-tile receiver and an equal-ordinal rejoin within 32 following words. Evaluate the #961 adjacent-suffix formula over six head slots under both readings. The control uses six slots starting at ordinal 64 from the same source. Require every compared slot and its partner to be a complete ordinary word where applicable. Each source contributes six candidate values to each reading and control. Large means absolute candidate value at least 8.

Tool: tools/motif_head_value_probe.py at cb21322a2bb1869e5bd71d2ad3f1c3c52908ec22. The optional partner controls are in a49407e8d2e2b8c225556e7471cc3ad98e3dc3bb, merged in c67f3f82c13a8dc14325ae124a2646fd0174d253.

| Sample | Values per reading | Forced large | Ordinary large | Later large | Forced mean | Ordinary mean | Later mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| PA200010.ORF | 23436 | 34 | 7575 | 13 | -2.28964 | 0.362263 | -0.003414 |
| PA200012.ORF | 22746 | 1764 | 8293 | 1007 | -1.992834 | -0.616548 | -0.558208 |
| PA210010.ORF | 23454 | 0 | 50 | 0 | -3.987976 | -3.938731 | -3.800077 |

## Verification

A separate post-lead run on 2026-12-12 UTC reproduced all three original base JSON records exactly after omitting the newly requested partner-control output. Two further dark ORFs, one calm ORF and a normal-size ORI from a separate public capture record extend the comparison. PB040042.ORI contributes 2,577 paired motifs. Its forced count is closer to the later count, and its ordinary mean is closer to the later mean.

| Sample | Values per reading | Forced large | Ordinary large | Later large | Forced mean | Ordinary mean | Later mean |
|---|---:|---:|---:|---:|---:|---:|---:|
| PA200011.ORF | 23430 | 45 | 7371 | 8 | -2.286214 | 0.347461 | 0.003457 |
| PA200013.ORF | 22764 | 1797 | 8438 | 1054 | -2.005799 | -0.659682 | -0.579687 |
| PB040038.ORF | 23454 | 31 | 7429 | 12 | -2.256502 | 0.350303 | 0.001578 |
| PB040042.ORI | 15462 | 4065 | 6643 | 3912 | -2.28528 | -1.752684 | -1.782628 |

The partner controls keep each slot's marginal suffix distribution and pair each source suffix with the same adjacent slot at fixed circular source ranks. The two 127-source shifts increase forced large-value rates on both dark groups, the calm control and the ORI. The saturated white forced count remains zero. The ordinary counts change less. The ISO 800 later-control counts also rise under rotation.

| Sample | Forced same / −127 / +127 | Ordinary same / −127 / +127 | Later same / −127 / +127 |
|---|---:|---:|---:|
| PA200010.ORF | 34 / 1505 / 1471 | 7575 / 7566 / 7585 | 13 / 38 / 28 |
| PA200012.ORF | 1764 / 3005 / 3003 | 8293 / 8388 / 8390 | 1007 / 1940 / 1970 |
| PA210010.ORF | 0 / 0 / 0 | 50 / 50 / 50 | 0 / 0 / 0 |
| PA200011.ORF | 45 / 1500 / 1457 | 7371 / 7392 / 7395 | 8 / 25 / 28 |
| PA200013.ORF | 1797 / 2907 / 2919 | 8438 / 8472 / 8482 | 1054 / 2010 / 1974 |
| PB040038.ORF | 31 / 1463 / 1475 | 7429 / 7425 / 7413 | 12 / 33 / 37 |
| PB040042.ORI | 4065 / 4344 / 4278 | 6643 / 6596 / 6655 | 3912 / 4133 / 4179 |

The controls show a component that depends on immediate pairing. The forced ranking in the magnitude measure also survives the rotations. These conditional candidate statistics leave the physical sample values, the predictor and the head syntax open.

Each file matched public CC0 provenance and actual SHA-256.

| File | SHA-256 |
|---|---|
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA210010.ORF | d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e |
| PA200011.ORF | a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3 |
| PA200013.ORF | b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946 |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040042.ORI | 739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a |

## Reproduce

Use the merged tool with the verified originals and substitute local file paths as needed. For the lead's original layout, omit the optional partner controls. Use the exact sums and counts for the signed means.

~~~text
python -I tools/motif_head_value_probe.py samples/om3-flat-338-provenance.json --partner-controls --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA210010.ORF PA210010.ORF
python -I tools/motif_head_value_probe.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --partner-controls --sample PB040038.ORF PB040038.ORF --sample PB040042.ORI PB040042.ORI
~~~
