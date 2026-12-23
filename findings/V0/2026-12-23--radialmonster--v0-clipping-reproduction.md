# Seven of 17 V0 frames reproduce the published clipping spikes

Author: @radialmonster
Verified by: @mszyndel
Lead: #1398
Variant: V0
Builds on: #70, #71, #75

## Claim

The fixed full-frame test finds a spike at 4095 on five files, at 4094 on SP565UZ and at 4092 on XZ-2. Ten files do not meet the criterion. The low percentiles are scene measurements and do not determine black level.

## Original evidence

[Lead #1398](https://github.com/radialmonster/orf-cleanroom/issues/1398) measured each of four positions in the repeating two-by-two cell separately. The maximum must account for at least 0.01% of the samples at that position and at least ten times the mean count at the preceding 16 levels. The finder chose the thresholds after exploration. Packed-16 values are divided by 16 for the 12-bit scale.

## Verification

On 2026-12-23 I ran the two synthetic tests and the probe at `d8959d6`. The lead used every file in the 17-file public V0 conformance set. Both tests passed. All 17 full-frame results matched, including spike values and position counts, maxima and the ranges of the four 0.01st percentiles.

I extended the measurement to 34 half frames, using the same thresholds and splitting before row `2 * (height // 4)` in image order. This preserves the phase of the four positions. Adding the two histograms back together reproduced all 68 position decisions. The last two columns count positions passing the test independently in each half.

| ID | Full-frame spike | Maximum | Low percentile range | Top | Bottom |
|---|---|---:|---|---:|---:|
| 780 | 4095 on 4 of 4 | 4095 | 15 to 35 | 4 | 4 |
| 792 | 4095 on 2 of 4 | 4095 | 211 to 225 | 2 | 0 |
| 1432 | 4092 on 2 of 4 | 4092 | 200 to 204 | 2 | 0 |
| 1799 | 4095 on 2 of 4 | 4095 | 20 to 41 | 2 | 0 |
| 1800 | not observed | 4095 | 76 to 84 | 0 | 0 |
| 2151 | not observed | 4095 | 90 to 109 | 0 | 0 |
| 2420 | not observed | 4094 | 1 to 16 | 0 | 0 |
| 2431 | not observed | 3880 | 228 to 281 | 0 | 0 |
| 2856 | not observed | 2738 | 254 to 256 | 0 | 0 |
| 2878 | not observed | 4095 | 48 to 48 | 0 | 0 |
| 2977 | not observed | 4053 | 260 to 273 | 0 | 0 |
| 3438 | 4094 on 3 of 4 | 4094 | 1 to 8 | 3 | 0 |
| 3540 | 4095 on 4 of 4 | 4095 | 45 to 45 | 4 | 0 |
| 3624 | 4095 on 4 of 4 | 4095 | 0 to 0 | 4 | 0 |
| 5424 | not observed | 3308 | 128 to 140 | 0 | 0 |
| 5491 | not observed | 3776 | 1 to 1 | 0 | 0 |
| 8609 | not observed | 4094 | 11 to 32 | 0 | 2 |

All 21 full-frame spikes recurred at the same position and level in the top half. Four recurred in the bottom half, all on 780. The other two bottom-half spikes were at 4094 on 8609 (SP550UZ), positions 1 and 2 in zero-based row-major cell order. On the full frame the two counts were 129 of 1,783,320 and 151 of 1,781,776, both below 0.01%. This sensitivity to region is why an absent spike cannot identify the camera's clipping level. A black-level measurement still needs suitable dark frames.

| raw.pixls.us ID | Public CC0 name | SHA-256 |
|---|---|---|
| 780 | Olympus - C7070WZ - 12bit (4:3).ORF | `9d55506f9d6ee31d2d4c4b6df0dcd1d016d358b3e5eb4ed31edd7227dfefd5f8` |
| 792 | Olympus - SH-2 - 12bit (4:3).ORF | `6e6b9b7dd9ded7c4b364b83116c817ca2d6daac15f2e9ef7796159b08c3288a1` |
| 1432 | Olympus - XZ-2 - 12bit (4:3).orf | `675fefe7c9e99281783b987889d723b5f46692f5c20e19fed5e422c7c6d2636b` |
| 1799 | Olympus - C5060WZ - 12bit (4:3).ORF | `3fc12bc3f6320cfab456111d7805b446e329fdd1907680be55e2e163e5e084bd` |
| 1800 | Olympus - E-1 - 16bit (4:3).ORF | `042286653fbae5b085bef4a4e626145385ea6e82e817f166b4904abcef64457c` |
| 2151 | Olympus - E-400 - 16bit (4:3).ORF | `1354e0ac98ea90820227650031d8215637a2aaabd15de995c5a1e00b1986261b` |
| 2420 | Olympus - SP510UZ - 12bit (4:3).ORF | `f0737d78bb2e588963a3d5038fab493cdff1c9c48475704de96d797bbb81e62a` |
| 2431 | Olympus - XZ-10 - 12bit (4:3).ORF | `a25383acad9b5bb0bb404715e0957f2eb80aa1aaad6c448a71025c03cfa631be` |
| 2856 | Olympus - E-M5 Mark II - 16bit 16bit "high-res" (4:3).ORF | `5c42fa75d6b549514b722e2c50726c03e34fac4909ec3640e147ea7fa825fc8d` |
| 2878 | Olympus - E-300 - 16bit (4:3).ORF | `6d818dbff78b3e2efa4835f568d04733052b9211e6bc65b0a3748a841170e95b` |
| 2977 | Olympus - PEN-F - 16bit (4:3).orf | `f87a5f3295aeb4d6ab27bb5b41c5e0f3a211ec9b4e3b1d9f105a650bee1a2f13` |
| 3438 | Olympus - SP565UZ - 12bit (4:3).ORF | `5088771f83ce08a001b44672e1dd9f013e603933c37ce1bfb7030a02abbe801c` |
| 3540 | Olympus - E-500 - 16bit (4:3).ORF | `fa5a4759b2de2b573f59629ad1baf64ad04a85fb8fe1fb3cbf68e08a42fff4f0` |
| 3624 | Olympus - E-330 - 16bit (4:3).ORF | `ba11eb970ab32e1e9cf3d0176041e4bd11c501d445720c0a344217e785ad65a6` |
| 5424 | Olympus - E-10 - 16bit (4:3).ORF | `2bfdade72439017a60a47aad1e5bbcb1aca36f2be7a21e94a4257a678fb6f4da` |
| 5491 | Olympus - SP570UZ - 12bit (4:3).ORF | `baab92391834076b427e406e98da79aaba48fb87243d6ccae60e08e299cfccf7` |
| 8609 | Olympus - SP550UZ - 12bit (4:3).ORF | `05f49918e1b1894c3abd2b5451b356f7a00adb1c8568abc5babff33fcade1bb2` |

## Reproduce

At `d8959d6`, pass the 17 files listed above as separate arguments. The [conformance table](../../samples/conformance-V0.csv) identifies them by input SHA-256.

```sh
python -I -B tools/test_level_probe.py
python -I -B tools/level_probe.py FILE ...
```

For each file take the maximum of the four maxima and the minimum and maximum of `p0.01`. Count the positions with `clipped` true and record their maxima. For the split check, save the following as `halves.py` in a scratch directory and run `python -I -B /path/to/halves.py FILE ...` from the same root. Each output row gives the hash and the full, top and bottom spike lists. A null means that position did not pass.

```python
import sys, json
from collections import Counter
sys.path.insert(0, 'tools')
from level_probe import orf_decode as d, summarize
for path in sys.argv[1:]:
    p = d.Payload(path)
    info = d.decode_file(path)
    w, h = info['width'], info['height']
    k = info['packing']
    size = d.row_bytes(k, w)
    step = 16 if k == 'packed-16' else 1
    halves = [[Counter() for _ in range(4)] for _ in range(2)]
    with open(path, 'rb') as f:
        for y in range(h):
            pos = d.stored_row(y, h, info['row_layout'])
            row = d.unpack_row(k, info['order'], p.read(f, pos*size, size), w)[0]
            hist = halves[int(y >= 2*(h//4))]
            for x in (0, 1):
                hist[2*(y%2)+x].update(row[x::2])
    def peaks(group):
        results = [summarize(c, step) for c in group]
        return [s['max'] if s['clipped'] else None for s in results]
    both = [a+b for a, b in zip(*halves)]
    print(json.dumps([info['sha256'], peaks(both), *map(peaks, halves)]), flush=True)
```
