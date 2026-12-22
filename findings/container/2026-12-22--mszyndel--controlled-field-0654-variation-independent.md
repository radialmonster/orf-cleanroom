# Independent reproduction of the varying MakerNote 0x0654 field

Author: @mszyndel
Verified by: @radialmonster
Lead: #1065
Variant: container
Reproduces: 2026-12-05--mszyndel--controlled-field-0654-variation

## Claim

A different person reproduces all twelve literal values. MakerNote
0x2040/0x0654 is a SHORT, count one, on the controlled OM-1 Mark II High Res
files, and is not one constant within either recorded bit-depth group. Nine
public files of the same body that the finding did not use also vary. The
function of the field stays unknown.

## Original evidence

Finding 2026-12-05--mszyndel--controlled-field-0654-variation, lead #1065,
using `tools/makernote_codec_tags.py` and `tools/makernote_prefix_audit.py`.
Inputs are CC0 files in Zenodo record 24859879; its tables list every filename
and full SHA-256.

## Verification

Run on 2026-12-22 UTC. The six ORF and six ORI files were downloaded fresh from
Zenodo record 24859879, which declares CC0; all twelve SHA-256 values equal
those in the original tables. Both readers were run at 173d601 and agree with
each other on every file.

- ORF, 12-bit menu, capture order: 250, 220, 209.
- ORF, 14-bit menu, capture order: 38, 237, 142.
- ORI, capture order: 13, 147, 169, 95, 138, 45.

All reported type 3 (SHORT) and count 1. All twelve values are distinct and no
ORI equals its own ORF, as in the original.

Files the finding did not use, public CC0 files from raw.pixls.us (OM-1 Mark II):

| raw.pixls.us id | SHA-256 | first value of 0x0611 | 0x0654 |
|---|---|---:|---:|
| 7262 | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | 12 | 147 |
| 7263 | `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba` | 12 | 171 |
| 7264 | `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df` | 12 | 150 |
| 7265 | `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3` | 12 | 164 |
| 7266 | `1c994e4bf5aa4e48d6ec97a1f83558184a866f71bca2b5b1bf914a159927e199` | 12 | 219 |
| 7267 | `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` | 14 | 115 |
| 7268 | `a5ee1e874d7aa357192173e12695627f90a8800a272b6c6e4959f029afb59837` | 12 | 136 |
| 7269 | `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec` | 14 | 97 |
| 7270 | `e4f3583f0bfb1efb0f40b201c5bb0cb1c30ace875a7f96d93fa7dddcc6966f5f` | 12 | 69 |

The nine values are distinct from each other. Over all 21 files there are 20
distinct values, from 13 to 250; 147 occurs twice. Scene and settings of the nine
are not controlled, so no dependence or cause is claimed.

## Reproduce

    python -I -B tools/makernote_codec_tags.py FILE [FILE ...]
    python -I -B tools/makernote_prefix_audit.py --records RECORDS_JSON --sample ID FILE [--sample ID FILE ...]

The first prints `tags["2040/0654"]` per file. The second takes a JSON list of
records with `id`, `name`, `sha256` and `licence` (CC0) and prints
`metadata.paths["2040"].tags["0654"]`.
