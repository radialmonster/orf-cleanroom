# Clipped highlight counts reproduce on seven files with a TG-7 qualification

Author: @radialmonster
Verified by: @mszyndel
Lead: #1414
Variant: V1
Builds on: 2026-12-22--radialmonster--blown-highlights-decode-to-exactly-the-clip-value, 2026-12-22--radialmonster--close-alternatives-to-compressed-decode-rules-fail
Partial: The seven published counts and fixed comparisons. On the TG-7 some alternatives retain more than half of the hits at 4095.

## Claim

In all seven published windows the recorded rule gives more values at 4095 than any of the 12 fixed alternatives and zero values above 4095. The same holds for three longer windows. On the TG-7, three alternatives retain over half the recorded count at 4095.

## Original evidence

The [test on #1414](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7956260669) asked whether every alternative loses most of the pile-up at the clip value. The [published results](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7957249716) and [finding from #1435](2026-12-22--radialmonster--blown-highlights-decode-to-exactly-the-clip-value.md) give the recorded count and the largest alternative count for each file. The TG-7 row gives 33,425 and 20,600 respectively.

## Verification

On 2026-12-22 I repeated the seven runs at `b49d759` with the original script from `4a02bb8`. Every published count matched. The first seven rows below reproduce the original windows. The lead reported that all available compressed CC0 files had already been tried, so I also widened the 600-row windows to 700 on 1723 and 7262, then on 6946 to check the TG-7 exception. These are overlapping measurements on the same files.

Here **near** is the mean of the counts at 4094 and 4093. **Above** counts values greater than 4095. The alternative shown has the largest count at 4095 among the 12. All columns count stored values without cropping or clamping.

| ID | Rows | Recorded 4095 | Near | Above | Alternative | Alternative 4095 | Near | Above |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| 1723 | 600 | 160151 | 67.5 | 0 | tie with N in between | 18095 | 4800.5 | 66730 |
| 6946 | 600 | 33425 | 11 | 0 | limit 33 | 20600 | 313.5 | 6782 |
| 241 | 1800 | 2343 | 0 | 0 | limit 33 | 54 | 5.5 | 1969 |
| 7262 | 600 | 1627 | 138.5 | 0 | limit 33 | 113 | 53 | 296 |
| 7270 | 600 | 2498 | 231.5 | 0 | limit 33 | 222 | 72.5 | 543 |
| 3041 | 1800 | 4349 | 106.5 | 0 | limit 33 | 236 | 807.5 | 445 |
| 7265 | 250 | 2565 | 24 | 0 | state weight 0 | 817 | 766.5 | 879039 |
| 1723 | 700 | 206621 | 76 | 0 | tie with N in between | 19325 | 5668.5 | 81655 |
| 7262 | 700 | 1818 | 158 | 0 | limit 33 | 115 | 54 | 334 |
| 6946 | 700 | 33813 | 11 | 0 | limit 33 | 20621 | 315.5 | 6859 |

On 6946 at 600 rows, limit 31 retains 19,171 hits, limit 33 retains 20,600 and treating a tie with N as in between retains 16,921. Each exceeds half of 33,425. They also produce 8,276, 6,782 and 11,027 values above 4095 respectively. At 700 rows the same alternatives retain 19,183, 20,621 and 16,945 hits out of 33,813.

Taking “loses most” to mean losing more than half the exact hits, six of the original seven windows pass that condition for every alternative. The TG-7 does not. This qualification concerns the interpretation of the original counts. Exceeding 4095 is a separate observation. These measurements do not establish camera bit-exactness, cover 14-bit clipping or resolve [provenance](../../PROVENANCE.md).

### Public CC0 files

| Source | File | SHA-256 |
|---|---|---|
| raw.pixls.us 1723 | Olympus - TG-5 - 16bit (4:3).ORF | `1fd6d09b8c93a9bb629e1871859c18a6763397301396844c34217330de094453` |
| raw.pixls.us 6946 | OM System - TG-7 - 16bit (4:3).ORF | `4f7344c67bfcfcfec45f754195ba612fc2ad6312f5fab87812bf04b9e9e7d46a` |
| raw.pixls.us 241 | Olympus - E-P3 - 16bit (4:3).ORF | `540edabdd9d4e6ef8602f56443730cc3133d714dc4d3d2c607e2f0aa6be5cbcd` |
| raw.pixls.us 7262 | OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` |
| raw.pixls.us 7270 | OM System - OM-1 Mark II - 16bit (4:3).ori | `e4f3583f0bfb1efb0f40b201c5bb0cb1c30ace875a7f96d93fa7dddcc6966f5f` |
| raw.pixls.us 3041 | Olympus - E-M1X - 16bit (4:3).ORF | `ab171cedfe3a65438dd47c2df704a7d3001f45f5ab43e67b7f96cfe30b6ebbcf` |
| raw.pixls.us 7265 | OM System - OM-1 Mark II - 16bit (4:3).orf | `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3` |

## Reproduce

Use the [original Reproduce script](2026-12-22--radialmonster--blown-highlights-decode-to-exactly-the-clip-value.md#reproduce) unchanged. It uses `tools/compressed_rule_variants.py` at `a20cf50` and `tools/value_rule_harness.py` at `e3c8f58`. From the repository root at `b49d759`, set `SCRIPT` to that script's path and `FILE` and `ROWS` to each file and prefix length in the table.

```sh
python -I -B "$SCRIPT" "$ROWS" "$FILE"
```

Compare the first number after each rule name to the recorded count. Select the largest alternative count and retain the other two numbers on its line. For the majority test compare twice each alternative count with the recorded count.
