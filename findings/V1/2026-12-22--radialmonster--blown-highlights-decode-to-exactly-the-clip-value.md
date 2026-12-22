# Blown highlights decode to exactly 4095 only with the recorded rules

Author: @radialmonster
Verified by: @radialmonster
Lead: #1414
Variant: V1
Builds on: 2026-12-22--radialmonster--state-and-switching-predictor-decode-compressed-files, 2026-12-22--radialmonster--constant-edge-columns-decode-in-a-10400-wide-frame
Partial: bit-exactness evidence from clipped highlights in seven 12-bit files of widths 4040, 4080, 5220, 5240 and 10400; other widths and 14-bit files are not covered

## Claim
On seven compressed files with blown highlights the recorded rules give a sharp pile-up at exactly 4095 and no value above it. Each of the twelve alternative rules in `tools/compressed_rule_variants.py` loses most of the pile-up on the same rows.

| sample | width | rows | at 4095, recorded | at 4095, best alternative |
|---|---|---|---:|---:|
| 1723 | 4040 | 600 | 160151 | 18095 |
| 6946 | 4040 | 600 | 33425 | 20600 |
| 241 | 4080 | 1800 | 2343 | 54 |
| 7262 | 5220 | 600 | 1627 | 113 |
| 7270 | 5220 | 600 | 2498 | 222 |
| 3041 | 5240 | 1800 | 4349 | 236 |
| 7265 | 10400 | 250 | 2565 | 817 |

## Original evidence
The rule was recorded on #1414 before looking, and the numbers above were posted there: https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7957249716

## Method
Frame the first rows with `value_rule_harness.frame_words`, reconstruct with every rule in `compressed_rule_variants.VARIANTS`, and count values equal to 4095, to 4094 or 4093, and above 4095. The decoder does no clamping.

## Files
CC0 raw.pixls.us samples, by id and SHA-256:

- 1723 `1fd6d09b8c93a9bb629e1871859c18a6763397301396844c34217330de094453`
- 6946 `4f7344c67bfcfcfec45f754195ba612fc2ad6312f5fab87812bf04b9e9e7d46a`
- 241 `540edabdd9d4e6ef8602f56443730cc3133d714dc4d3d2c607e2f0aa6be5cbcd`
- 7262 `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- 7270 `e4f3583f0bfb1efb0f40b201c5bb0cb1c30ace875a7f96d93fa7dddcc6966f5f`
- 3041 `ab171cedfe3a65438dd47c2df704a7d3001f45f5ab43e67b7f96cfe30b6ebbcf`
- 7265 `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3`

## Reproduce
Save as a file outside the repository and run from the repository root with `python -I -B script.py ROWS FILE`, using the rows in the table:

```python
import sys
sys.path.insert(0, 'tools')
from compressed_rule_variants import VARIANTS, reconstruct
from strip_start_audit import independent_strips
from value_rule_harness import frame_words
g, p = independent_strips(open(sys.argv[2], 'rb').read())
words = frame_words(p, g['width'], g['height'], int(sys.argv[1]))
for name, (predict, state) in VARIANTS.items():
    rows = reconstruct(words, predict, state)
    top = sum(r.count(4095) for r in rows)
    near = sum(r.count(4094) + r.count(4093) for r in rows) / 2
    above = sum(v > 4095 for r in rows for v in r)
    print(name, top, near, above, flush=True)
```

## Verification
Self-verified: a new run of this script, on all seven files, after the numbers were posted on the lead. The lead had already used every CC0 compressed file.

## Limits
No independent reference exists, so this shows agreement with the camera's clip value, not equality at every pixel. Training influence on the choice of rules cannot be ruled out, since the author worked with an AI model.
