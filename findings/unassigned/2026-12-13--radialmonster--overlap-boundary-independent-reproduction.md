# Independent replay reproduces first-motif boundary support and fixed-width controls

Author: @radialmonster
Verified by: @mszyndel
Lead: #1242
Variant: unassigned
Reproduces: 2026-12-12--radialmonster--om3-overlap-boundary-support
Builds on: #1237, #1051, #1193, #197

## Claim

A fresh independent-person replay reproduces the original four ISO 800
OM-3 darks, two ISO 200 darks, two published Zenodo comparisons and the
six-file fixed k4/k5/k6 comparison. It also reproduces the later four-file
Zenodo fixed-width panel reported on #1242. The strong first-start support
and exclusion of later overlapping starts are conditional candidate-boundary
observations, not established sensor coordinates or sample emission.

## Original evidence

Lead #1242 by @radialmonster reports every literal motif in the original
four #338 darks and an uninterrupted capped-k5 walk. The self-verified finding
adds two ISO 200 darks, two Zenodo darks and fixed k4/k6 controls. A later
results comment adds PB040037 and PB040041 to the Zenodo comparison, retaining
the same literal queries and cap. The boundary and comparison tools were
published in #1241 and subsequent clean-room tool PRs.

## Verification

Run by @mszyndel on 2026-12-13 UTC, after publication and a clean scan of
the unchanged lead text. All six #338 files were measured first, with the
same queries under three fixed widths, followed by the four normal Zenodo
ORFs. Eight generated tests passed before scoring, including exact known
boundaries, incomplete tails, ordinary/cap mixtures, and fast-versus-scalar
walk agreement at all tested widths.

The run used `tools/motif_overlap_boundary_audit.py` and its imports at
`7659e402a52954bb37d43ee26c730e5b64baa88d`; the tool and tests are byte-identical
to `f1de1d761f78d5c34613c78980406777b19cf511`. This is independent-person
reproduction with the same algorithm, not a separately implemented parser.
The original saved JSON artifacts were not supplied; only published numerical
figures, not unavailable reference checksums, are claimed reproduced.

All inputs matched their complete retained public CC0 hashes before use.
PA identities come from `samples/om3-flat-338-provenance.json` (#338), PB
identities from public Zenodo record 23923547 in
`samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json`, pinned at
the run's base. No private input or unavailable-only number is used.

The fixed rule enumerates complete literal six-field motifs at every bit
alignment, groups them at pitch 6W+12 after the measured startup marker,
and walks bounded candidate words continuously from that marker. Ordinary
words have q<12 zeros, a stop and k suffix bits; caps are twelve zeros and
twelve arbitrary raw bits for every width. Exact boundary hits and reached
queries are separate. No per-file phase, width or component meaning is fitted.

| Public input | SHA-256 |
|---|---|
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PA200014.ORF | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |
| PB040037.ORF | `101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d` |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |
| PB040041.ORF | `49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f` |
| PB040042.ORI | `739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a` |
| PB040043.ORI | `479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f` |

### Published original counts reproduced

Every queried position was reached at every tested width. Under k5:

| Public file | First starts | First starts in multi-motif tiles | All later starts |
|---|---|---|---|
| PA200010.ORF | 3908/3911 | 1740/1740 | 0/2393 |
| PA200011.ORF | 3906/3910 | 1756/1758 | 0/2371 |
| PA200012.ORF | 3832/3869 | 1810/1825 | 0/2215 |
| PA200013.ORF | 3842/3864 | 1798/1807 | 0/2162 |
| PA200014.ORF | 3848/3866 | 1799/1808 | 0/2175 |
| PA200015.ORF | 3847/3872 | 1749/1762 | 0/2119 |
| PB040038.ORF | 3910/3910 | 1758/1758 | 0/2375 |
| PB040039.ORF | 3829/3867 | 1745/1762 | 0/2123 |

The original four ISO 800 files total 15369/15471 first hits and 7156/7202
multi-motif first hits. Their 8671 later queries are 7202 at +8 bits, 1468
at +16 and one at +24; all have zero hits. The last alternative in every
multi-motif tile also has zero hits, with the corresponding multi-motif
denominator. All later starts in this panel overlap the first 48-bit motif.

| Six-file #338 width | First starts | Multi-motif first starts | All later starts |
|---|---|---|---|
| k4 | 25/23292 | 12/10700 | 29/13435 |
| k5 | 23183/23292 | 10652/10700 | 0/13435 |
| k6 | 3080/23292 | 1380/10700 | 0/13435 |

The four-file Zenodo panel in the later #1242 comment also reproduces:

| Width | First starts | All later starts |
|---|---|---|
| k4 | 137/14590 | 199/7602 |
| k5 | 14113/14590 | 0/7602 |
| k6 | 1851/14590 | 0/7602 |

All queries were reached and all later alternatives in those four ORFs
overlap the first motif. The PB040038/39 subset reproduces its original
7739/7777 first hits and zero later hits under k5.

### Additional public ORI companions

After the published panels were checked, two ORIs absent from the lead and
finding were measured with the same three widths. The overlapping/disjoint
split was declared before measurement: a later start below +48 overlaps the
first literal motif; a later start at +48 or beyond is disjoint from it.
All queries in every cell below were reached.

| Public ORI | Width | First starts | Multi-motif first starts | Later overlapping starts | Later disjoint starts |
|---|---|---|---|---|---|
| PB040042.ORI | k4 | 52/3280 | 21/1321 | 127/1527 | No queries |
| PB040042.ORI | k5 | 3079/3280 | 1249/1321 | 0/1527 | No queries |
| PB040042.ORI | k6 | 420/3280 | 171/1321 | 0/1527 | No queries |
| PB040043.ORI | k4 | 40/923 | 13/295 | 67/327 | 0/2 |
| PB040043.ORI | k5 | 628/923 | 214/295 | 0/327 | 2/2 |
| PB040043.ORI | k6 | 93/923 | 37/295 | 0/327 | 0/2 |

The k5 overlap exclusion transfers to these two files, while the two disjoint
later starts in PB040043 are both native candidate boundaries. Thus the
bounded observation cannot be generalized to all later motifs. Two disjoint
queries are descriptive support, not a population test or physical-row cue.
PB040042 supplies no disjoint-query denominator. All commands exited zero
with empty stderr. These captures had prior project exposure; this is not
a blind acquisition cohort. Shared bytes, strip reader and candidate grammar
leave independently registered spatial positions and sample emission open.

## Reproduce

Read `tools/motif_overlap_boundary_audit.py`, its imports and its tests at
`7659e402a52954bb37d43ee26c730e5b64baa88d`. Match the full public hashes and
substitute verified paths for uppercase placeholders. Run calibration first:

```text
python -I -B tools/test_motif_overlap_boundary_audit.py
python -I -B tools/motif_overlap_boundary_audit.py samples/om3-flat-338-provenance.json --compare-widths --sample PA200010.ORF FILE010 --sample PA200011.ORF FILE011 --sample PA200012.ORF FILE012 --sample PA200013.ORF FILE013 --sample PA200014.ORF FILE014 --sample PA200015.ORF FILE015
python -I -B tools/motif_overlap_boundary_audit.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --compare-widths --sample PB040037.ORF FILE037 --sample PB040038.ORF FILE038 --sample PB040039.ORF FILE039 --sample PB040041.ORF FILE041
python -I -B tools/motif_overlap_boundary_audit.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --compare-widths --sample PB040042.ORI ORI042 --sample PB040043.ORI ORI043
```

Read `earliest`, `changed_first`, `changed_last` and
`alternatives_by_displacement`, with k4/k6 under `width_controls`.
Sum query, reached and hit counts separately. Offsets below 48 overlap the
first motif; offsets at least 48 are disjoint from it. All reported fields
are aggregate counts; the tool writes no files and prints no image data.
