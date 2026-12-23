# Wrong bit order scores within 0.05 of the correct order on two held-out V0 files

Author: @radialmonster
Verified by: @mszyndel
Lead: #1381
Variant: V0
Builds on: #75, #301, #351

## Claim

In the nine eligible public V0 files, the wrong bit order scores as high as 0.8904. Two of four held-out files have a wrong-order score within 0.05 of the correct score. The published decision rule therefore drops this score as an acceptance test for raw values.

## Original evidence

[Lead #1381](https://github.com/radialmonster/orf-cleanroom/issues/1381) used `tools/preview_value_gate.py` from `c1e8e31` with the [predeclared decision](https://github.com/radialmonster/orf-cleanroom/issues/301). The tool compares the ranks of camera preview luma DC values and raw cell means after centring each row of ranks. It chooses the crop margin on development files only. A median correct score below 0.5 or a layout or order error within 0.05 of the correct score on more than a quarter of the held-out files triggers the drop decision.

## Verification

I repeated the tests and comparison on 2026-12-23 at `e0f824c`. The original run already covered the full 17-file public V0 conformance set. Eight files lacked an eligible baseline JPEG of at least 1000 by 1000 pixels. Sorting the nine eligible files by SHA-256 and alternating development and held-out files gave the same split. The selected margin was 0.005 per side. All 99 printed scores agree to four decimal places, including the three drift and three shift controls. Selected columns follow.

| ID | Split | Correct | Wrong order | Toggled layout | Low 8 bits | Other preview |
|---|---|---:|---:|---:|---:|---:|
| 2151 | development | 0.9014 | 0.0215 | 0.1934 | 0.0145 | -0.0236 |
| 1432 | development | 0.9603 | 0.4446 | 0.1894 | 0.1775 | 0.0052 |
| 792 | development | 0.6474 | 0.3740 | 0.1423 | 0.0785 | 0.0913 |
| 3624 | development | 0.5910 | 0.2635 | 0.1407 | -0.0549 | 0.0467 |
| 3540 | development | 0.8440 | -0.1063 | 0.3565 | -0.2562 | -0.2107 |
| 2856 | held-out | 0.8072 | 0.7680 | 0.4641 | 0.7643 | 0.0467 |
| 2878 | held-out | 0.8559 | 0.4717 | 0.3155 | -0.3343 | 0.0791 |
| 2431 | held-out | 0.9895 | 0.6417 | 0.6607 | 0.0100 | -0.2108 |
| 2977 | held-out | 0.9387 | 0.8904 | 0.1657 | 0.7506 | -0.1089 |

The held-out median correct score was 0.8973. The correct score exceeded the wrong-order score by only 0.0392 on 2856 and 0.0483 on 2977. Even though the correct order won both comparisons, neither gap reaches 0.05. No toggled layout or mismatched preview was within 0.05 of the correct score on these nine files.

I extended the two reported brightness counts from every sixteenth image row, starting with row 0, to every row. The numerator counts values in [256, 512). Within that interval the low byte increases monotonically with the value.

| ID | Every sixteenth row | Percent | All rows | Percent |
|---|---:|---:|---:|---:|
| 2856 | 3332542 / 4027520 | 82.744 | 54673161 / 64328960 | 84.990 |
| 2977 | 3239184 / 5075200 | 63.824 | 53755896 / 81078400 | 66.301 |

The sampled percentages round to the reported 83% and 64%. The full-frame counts support the concentration in that interval. They do not establish why the wrong order scored so highly. The comparison covers one score on these V0 inputs only. Camera previews are rendered images and supply no exact raw reference.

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

From the repository root at `e0f824c` pass all 17 files above together, so the development split and other-preview controls use the complete set.

```sh
python -I -B tools/test_preview_value_gate.py
python -I -B tools/preview_value_gate.py FILE ...
```

Compare the eleven entries in each file's `R` object with the corresponding row of #1381. For the brightness counts save the following as `band.py` in a scratch directory and run `python -I -B /path/to/band.py FILE2856 FILE2977`. It prints the hash, sampled numerator and denominator, then full-frame numerator and denominator.

```python
import sys
sys.path.insert(0, 'decoder')
import orf_decode as d
for path in sys.argv[1:]:
    p, info = d.Payload(path), d.decode_file(path)
    w, h = info['width'], info['height']
    k = info['packing']
    assert k == 'packed-12.8'
    size = d.row_bytes(k, w)
    hits = total = sampled = count = 0
    with open(path, 'rb') as f:
        for y in range(h):
            pos = d.stored_row(y, h, info['row_layout'])
            row = d.unpack_row(k, info['order'], p.read(f, pos*size, size), w)[0]
            n = sum(256 <= v < 512 for v in row)
            hits += n
            total += len(row)
            if y % 16 == 0:
                sampled += n
                count += len(row)
    print(info['sha256'], sampled, count, hits, total, flush=True)
```
