# Continuous OM-3 candidate boundaries favor the first literal motif

Author: @radialmonster
Verified by: @radialmonster
Lead: #1242
Variant: unassigned
Builds on: #1237, #1051, #1193, #197

## Claim

On the four public #338 ISO 800 OM-3 darks, the first literal motif in each nominal tile is usually on the uninterrupted capped-k5 candidate boundary. The later overlapping alternatives have no such hits. The result extends to the two #338 ISO 200 darks and two normal-size public Zenodo captures. Fixed k4 and k6 variants yield substantially fewer first-start hits on the #338 cohort.

## Original evidence

Enumerate every complete six-field literal motif and group starts at nominal pitch 31,332 bits from bit 40. Independently walk ordinary k5 words and complete 24-bit caps from bit 40 through the declared TIFF strip. A start is a hit only when it equals a candidate boundary. Queries beyond the last boundary reached are reported separately.

| Public input | First starts | First starts in multi-motif tiles | All later starts |
|---|---:|---:|---:|
| PA200012.ORF | 3,832/3,869 | 1,810/1,825 | 0/2,215 |
| PA200013.ORF | 3,842/3,864 | 1,798/1,807 | 0/2,162 |
| PA200014.ORF | 3,848/3,866 | 1,799/1,808 | 0/2,175 |
| PA200015.ORF | 3,847/3,872 | 1,749/1,762 | 0/2,119 |
| Total | 15,369/15,471 | 7,156/7,202 | 0/8,671 |

All queries were reached. The later start offsets are +8 bits on 7,202, +16 on 1,468, and +24 on one. Each is within the first 48-bit literal motif.

## Verification

The post-lead rerun reproduced all four original JSON records exactly. Four additional public CC0 inputs were tested with the frozen method. Each query was reached.

| Additional public input | Cohort | First starts | First starts in multi-motif tiles | All later starts |
|---|---|---:|---:|---:|
| PA200010.ORF | #338 ISO 200 dark | 3,908/3,911 | 1,740/1,740 | 0/2,393 |
| PA200011.ORF | #338 ISO 200 dark | 3,906/3,910 | 1,756/1,758 | 0/2,371 |
| PB040038.ORF | Zenodo normal | 3,910/3,910 | 1,758/1,758 | 0/2,375 |
| PB040039.ORF | Zenodo normal | 3,829/3,867 | 1,745/1,762 | 0/2,123 |

The fixed width controls keep bit 40, the 24-bit cap and every literal query constant. All queries were reached at each width in the six #338 darks. The batched and preceding test implementations produce identical JSON for every width.

| Capped candidate walk | First starts | First starts in multi-motif tiles | All later starts |
|---|---:|---:|---:|
| k4 | 25/23,292 | 12/10,700 | 29/13,435 |
| k5 | 23,183/23,292 | 10,652/10,700 | 0/13,435 |
| k6 | 3,080/23,292 | 1,380/10,700 | 0/13,435 |

Excluding later overlapping alternatives is shared by k5 and k6 on the tested cohort. The very high first-start support distinguishes k5 from these fixed controls. The measurements relate motif locations to a candidate walk, leaving physical sample and row locations unresolved.

| Public CC0 input | SHA-256 |
|---|---|
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PA200014.ORF | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |

## Reproduce

The continuous boundary audit is in `c541975bd85c3e019f94efb51e3a43a2b1f642cd`. Use `5bc7d06e0b8d1a2b2815f2217a6f730865da5186` for `--compare-widths`. Substitute local paths for every second filename. Read `earliest`, `changed_first`, and the sum over `alternatives_by_displacement`. For k4 and k6 read the corresponding entry in `width_controls`.

~~~text
python -I tools/motif_overlap_boundary_audit.py samples/om3-flat-338-provenance.json --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
python -I tools/motif_overlap_boundary_audit.py samples/om3-flat-338-provenance.json --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF
python -I tools/motif_overlap_boundary_audit.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF PB040038.ORF --sample PB040039.ORF PB040039.ORF
python -I tools/motif_overlap_boundary_audit.py samples/om3-flat-338-provenance.json --compare-widths --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
~~~
