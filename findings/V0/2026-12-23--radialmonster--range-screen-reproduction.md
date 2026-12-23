# The 12-bit range check rejects 315 of 357 V0 simulations and changes with window size

Author: @radialmonster
Verified by: @mszyndel
Lead: #1388
Variant: V0
Builds on: #301

## Claim

In the published 1024 by 512 windows, the 12-bit range check rejects 315 of 357 deliberately wrong reconstructions. The left and median-gradient predictor substitutions each fail in every applicable case. All six remaining classes can pass. A pass cannot certify correct reconstruction.

## Original evidence

[Lead #1388](https://github.com/radialmonster/orf-cleanroom/issues/1388) used the [test plan on #301](https://github.com/radialmonster/orf-cleanroom/issues/301) and `tools/range_gate_power.py`. Each generator starts from known V0 values. Two rows and columns are supplied as seeds. One rebuilt value outside 0 through 4095 rejects the case. Each class gets the tool's “usable gate” verdict only if every applicable case is rejected.

## Verification

I reran the five synthetic tests and the experiment on 2026-12-23 at `97f0aa6`. The original already used all 17 public V0 conformance files. I repeated the test with centred 1536 by 768 windows on the same files, changing only the two size limits. Each run checked 51 matching reconstructions against their input values and tested 357 wrong cases. All matching reconstructions passed. Every original count and verdict matched, as did each reported fraction at its printed precision.

Each triplet counts rejected files out of 17 for the left, average and median-gradient generators in that order. A dash omits a matching generator. The fractions use the tool's sorted middle entry (upper middle for an even count) of the per-case fractions outside the range, excluding the supplied seeds. The table gives the tool's six-decimal precision.

| Error | Original counts | Fraction | Wider counts | Fraction |
|---|---|---:|---|---:|
| Predictor left | - / 17 / 17 | 0.264804 | - / 17 / 17 | 0.336775 |
| Predictor median-gradient | 17 / 17 / - | 0.441888 | 17 / 17 / - | 0.452455 |
| Predictor average | 17 / - / 14 | 0.089139 | 17 / - / 17 | 0.144087 |
| Flip all residual signs | 17 / 17 / 15 | 0.056634 | 17 / 17 / 17 | 0.133409 |
| Clear low two bits | 14 / 16 / 14 | 0.383830 | 14 / 17 / 14 | 0.494313 |
| Flip one sign in 1000 in expectation | 15 / 10 / 10 | 0.000157 | 14 / 11 / 11 | 0.000732 |
| Swap adjacent lanes | 13 / 16 / 15 | 0.038721 | 14 / 14 / 16 | 0.051041 |
| Slip one word | 13 / 16 / 15 | 0.038999 | 13 / 14 / 16 | 0.061160 |

The wider windows rejected 321 cases. Substituting the average predictor and flipping all residual signs now also rejected every applicable case. The four remaining classes still had misses. Neither size gave a “drop” verdict for any class.

Pairing by file, generator and error, 308 cases failed at both sizes and 29 passed at both. Another 13 failed only in the wider window and seven only in the original. The windows overlap, but changing the dimensions also changes the seed locations and residual indexing. These counts do not measure a simple extension of a fixed stream. This simulation makes no claim about which rules a compressed camera file uses.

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

From the repository root at `97f0aa6`, pass the 17 files listed above together.

```sh
python -I -B tools/test_range_gate_power.py
python -I -B tools/range_gate_power.py FILE ...
```

For the wider run save this as `wider.py` in a scratch directory and run `python -I -B /path/to/wider.py FILE ...` with the same files.

```python
import sys
sys.path.insert(0, 'tools')
import range_gate_power as gate
gate.WIDTH, gate.HEIGHT = 1536, 768
sys.exit(gate.main(sys.argv[1:]))
```

I ran the wider files in four batches and pooled the per-file records before calculating the table. Passing them all together gives the same summary. For each error, group the `files` entries by the key after `>` in `out_of_range`. Count positive fractions by generator and take the sorted entry at zero-based index `len(fractions) // 2` across applicable generators. For the paired counts match `sha256` and the full `out_of_range` key, then count the four combinations of zero and positive fractions.
