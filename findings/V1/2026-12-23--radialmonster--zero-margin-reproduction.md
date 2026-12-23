# Six full frames reproduce the zero margins and two longer controls separate all 12 alternatives

Author: @radialmonster
Verified by: @mszyndel
Lead: #1414
Variant: V1
Builds on: #1414, 2026-12-22--radialmonster--close-alternatives-to-compressed-decode-rules-fail
Reproduces: 2026-12-22--radialmonster--zero-margin-columns-decode-exactly
Partial: Zero margins on six frames and the published set of controls on two files only.

## Claim

The six files contain 662,256 values in the zero margins identified from row 0. All are zero under the recorded rules. On the first 600 and 900 rows of 5284 and 7263 each published alternative produces nonzero values in the final eight columns.

## Original evidence

The [finding from #1423](2026-12-22--radialmonster--zero-margin-columns-decode-exactly.md) measured the full six frames and a 600-row control on 5284. It reported 2,836 to 4,800 nonzero values out of 4,800 for the alternatives.

## Verification

I repeated the counts on 2026-12-23 with the project tools at `9e044d1`. I used the streaming interface to the same row reconstruction to bound memory. As in the original, the length of the trailing zero run in the first row sets a single width for the entire frame. Every count below matches the original.

| ID | Width | Rows | Margin columns | Margin values | Nonzero | Distinct values immediately to the left |
|---|---:|---:|---:|---:|---:|---:|
| 3801 | 8200 | 6132 | 28 | 171696 | 0 | 294 |
| 5284 | 8180 | 6132 | 8 | 49056 | 0 | 890 |
| 6344 | 8200 | 6132 | 28 | 171696 | 0 | 900 |
| 7263 | 8180 | 6132 | 8 | 49056 | 0 | 1160 |
| 7797 | 8180 | 6132 | 8 | 49056 | 0 | 753 |
| 8552 | 8200 | 6132 | 28 | 171696 | 0 | 994 |

I widened the original control to 900 rows and ran both lengths on 7263, which was in the frame table but outside the original control. Both lengths use the same fixed eight columns. The 600 rows are a prefix of the 900. Each cell below counts nonzero values out of 4,800 or 7,200 respectively.

| Rule | 5284, 600 | 5284, 900 | 7263, 600 | 7263, 900 |
|---|---:|---:|---:|---:|
| recorded | 0 | 0 | 0 | 0 |
| state weight 2 | 4800 | 7200 | 4796 | 7114 |
| state weight 0 | 4800 | 7200 | 4800 | 7200 |
| state 11/128 | 4183 | 6575 | 4791 | 7186 |
| state 25/256 | 4800 | 7200 | 4785 | 7181 |
| limit 31 | 2836 | 5232 | 4360 | 6760 |
| limit 33 | 3016 | 5400 | 4256 | 6656 |
| ties in between | 4523 | 6808 | 4525 | 6900 |
| tie with W in between | 4640 | 7040 | 4628 | 7028 |
| tie with N in between | 4563 | 6937 | 4529 | 6906 |
| average up | 4672 | 7072 | 4784 | 7184 |
| average to even | 4640 | 7040 | 4752 | 7148 |
| average also outside | 4667 | 7067 | 4696 | 7087 |

These counts support exact agreement at the measured margins. They do not verify every picture value, identify the contents of other layouts or establish [provenance](../../PROVENANCE.md). No new compressed rules were tested.

| raw.pixls.us ID | Public CC0 name | SHA-256 |
|---|---|---|
| 3801 | Olympus - E-M1MarkIII - 16bit (4:3).ORF | `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c` |
| 5284 | OM System - OM-1 - 16bit (4:3).ORF | `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf` |
| 6344 | OM System - OM-5 - 16bit (4:3).ORF | `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512` |
| 7263 | OM System - OM-1 Mark II - 16bit (4:3).orf | `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba` |
| 7797 | OM System - OM-3 - 16bit (4:3).ORF | `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f` |
| 8552 | OM System - OM-5 Mark II - 16bit (4:3).ORF | `4d79adadf1f736cdbd666bc5f750ee75235b365ecb5fa8dcbc6cd7ca461343ed` |

## Reproduce

From the repository root at `9e044d1`, save the first count as `margin.py` in a scratch directory. Run `python -I -B /path/to/margin.py FILE` for each of the six files.

```python
import sys
sys.path.insert(0, 'tools')
from compressed_decode import decode_rows
from strip_start_audit import independent_strips
g, p = independent_strips(open(sys.argv[1], 'rb').read())
w, h = g['width'], g['height']
stats = []
def count(row):
    if not stats:
        m = 0
        while m < 200 and row[w - 1 - m] == 0:
            m += 1
        stats.extend([m, 0, 0, set()])
    m = stats[0]
    stats[1] += 1
    stats[2] += sum(v != 0 for v in row[w-m:])
    stats[3].add(row[w-m-1])
decode_rows(p, w, h, count)
m, n, nonzero, adjacent = stats
assert n == h
print(w, h, m, n*m, nonzero, len(adjacent))
```

Save the second count as `control.py` and run `python -I -B /path/to/control.py FILE` on 5284 and 7263. The first 600 rows have no dependency on later rows. The last two numbers are the two prefix counts.

```python
import sys
sys.path.insert(0, 'tools')
from compressed_rule_variants import VARIANTS, reconstruct
from strip_start_audit import independent_strips
from value_rule_harness import frame_words
g, p = independent_strips(open(sys.argv[1], 'rb').read())
assert g['width'] == 8180
words = frame_words(p, g['width'], g['height'], 900)
for name, args in VARIANTS.items():
    rows = reconstruct(words, *args)
    assert len(rows) == 900
    print(name, *(sum(v != 0 for row in rows[:n] for v in row[-8:])
                  for n in (600, 900)), flush=True)
```
