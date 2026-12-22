# A constant edge in a 10400 wide frame decodes only with the recorded rules

Author: @radialmonster
Verified by: @radialmonster
Lead: #1414
Variant: V1
Builds on: 2026-12-22--radialmonster--state-and-switching-predictor-decode-compressed-files, 2026-12-22--radialmonster--zero-margin-columns-decode-exactly
Partial: bit-exactness evidence from the last 10 columns of one 10400 wide frame without a zero margin; other layouts and files are not covered

## Claim
On raw.pixls.us sample 3573 (E-M5 Mark III, 10400 x 7792, no zero margin) the last 10 columns decode to 4095 on 77870 of 77920 values (99.94%) with the recorded rules. With the difference limit 33 instead of 32 this is 685 values (0.88%). On the first 400 rows, none of the twelve alternative rules in `tools/compressed_rule_variants.py` exceeds 16.75%.

## Original evidence
The lead comment on #1414 (https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7953212886) reports, for the first 400 rows of sample 3573, 99.92% of the last 10 columns equal to 4095 with the recorded rules and at most 16.75% with any of the twelve alternatives.

## Method
Frame the payload with `value_rule_harness.frame_words`, reconstruct with each rule in `compressed_rule_variants.VARIANTS`, and count values equal to 4095 in the last 10 columns. A constant at the far right of a row depends on every earlier word of that row.

## Files
- `391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e` (CC0, raw.pixls.us 3573)

## Reproduce
Save as a file outside the repository and run from the repository root with `python -I -B script.py FILE`:

```python
import sys
sys.path.insert(0, 'tools')
from compressed_rule_variants import VARIANTS, reconstruct
from strip_start_audit import independent_strips
from value_rule_harness import frame_words
g, p = independent_strips(open(sys.argv[1], 'rb').read())
W = g['width']
words = frame_words(p, W, g['height'])
for name in ('recorded', 'limit 33'):
    predict, state = VARIANTS[name]
    edge = [v for row in reconstruct(words, predict, state) for v in row[W - 10:]]
    print(name, len(edge), edge.count(4095), round(edge.count(4095) / len(edge), 4), flush=True)
```

For the twelve alternatives, pass `400` as a fourth argument to `frame_words` and loop over all of `VARIANTS`.

## Verification
Self-verified. The lead comment posted the first 400 rows; this run covers the whole frame, a wider run on the same file. No other sample of this kind was measured.

## Limits
What the camera intends by these columns is unknown, and there is no independent reference. The 50 other values are not explained. The E-M1 Mark II 10400 wide files do not show a constant edge. Training influence on the choice of rules cannot be ruled out, since the author worked with an AI model.
