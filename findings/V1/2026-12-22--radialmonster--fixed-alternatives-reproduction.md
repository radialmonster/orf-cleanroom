# The 12 published alternatives reproduce on the original 500-row windows

Author: @radialmonster
Verified by: @mszyndel
Lead: #1414
Variant: V1
Builds on: 2026-12-22--radialmonster--state-and-switching-predictor-decode-compressed-files
Reproduces: 2026-12-22--radialmonster--close-alternatives-to-compressed-decode-rules-fail
Partial: Only the 12 published alternatives on fixed prefixes. The comparison does not establish uniqueness or bit-exactness.

## Claim

The 500-row comparison in #1421 reproduces at the precision printed in its table. Each alternative gives either a minimum below 245 on scene 1993 or a mean more than 0.5 from 254 on dark P1010009. The recorded rule meets both checks on those files. These cutoffs apply to the stated captures.

## Original evidence

The [lead comment](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7949143699) reported a dark mean of 253.86 and zero scene values below 245 under the recorded rule. The [first verification](2026-12-22--radialmonster--close-alternatives-to-compressed-decode-rules-fail.md) used 1997, P1010011 and 5283 with `tools/compressed_rule_variants.py` at `a20cf50`. P1010011 is a public E-M5 Mark II capture from Zenodo record 23700343.

## Verification

I reran the fixed script on 2026-12-22 at `b49d759` with the published 500 rows. All 39 pairs of differing-value count and minimum or mean match the original table to its displayed precision. In particular, the mean printed there as 5822 is 5822.033. The following table adds a count below 245 on 1993 and two comparisons outside the original table and lead. The PEN and OM-3 columns count differences from the recorded rule on PB030009 and PA200012. These files were used in earlier range work.

| Rule | 1997 differing / min | P1010011 differing / mean | 5283 differing / min | 1993 below 245 | PEN differing | OM-3 differing |
|---|---:|---:|---:|---:|---:|---:|
| recorded | 0 / 263 | 0 / 253.855 | 0 / 269 | 0 | 0 | 0 |
| state weight 2 | 0 / 263 | 0 / 253.855 | 2570915 / 40 | 24394 | 680811 | 0 |
| state weight 0 | 2616775 / 263 | 2317907 / 5822.033 | 2605732 / 272 | 0 | 2616471 | 2607738 |
| state 11/128 | 1910761 / 250 | 0 / 253.855 | 2572274 / 139 | 111736 | 1255899 | 1262467 |
| state 25/256 | 633475 / 263 | 2204077 / 257.56 | 2567829 / -39 | 49984 | 800922 | 1281166 |
| limit 31 | 0 / 263 | 0 / 253.855 | 2229546 / 160 | 394667 | 362519 | 3257 |
| limit 33 | 23769 / 263 | 0 / 253.855 | 2239324 / 210 | 127223 | 342421 | 37485 |
| ties in between | 2538513 / 184 | 2294432 / 210.242 | 2371546 / 184 | 604225 | 2519684 | 2562372 |
| tie with W in between | 2492472 / 207 | 2285578 / 217.947 | 2263290 / 150 | 508961 | 2478913 | 2539081 |
| tie with N in between | 2491333 / 213 | 2273066 / 232.396 | 2290586 / 166 | 403507 | 2464416 | 2519737 |
| average up | 2580235 / 266 | 2234679 / 268.635 | 2489306 / 247 | 192240 | 2582114 | 2566284 |
| average to even | 2542178 / 264 | 2111714 / 258.813 | 2413102 / 155 | 285792 | 2544129 | 2524451 |
| average also outside | 2592279 / 131 | 2300934 / 197.462 | 2543580 / 63 | 786199 | 2591395 | 2585011 |

On P1010009 the recorded mean is 253.862. The only alternative with zero low values on 1993, state weight 0, gives 5816.096 on that dark. The recorded minima on 1993 and 1995 are 246 and 261. In two further runs on 1998 and P1010013, the recorded minimum on the scene is 262 and the dark mean is 254.074.

State weight 2 leaves every measured value unchanged on the OM-3 dark but changes 680,811 on the PEN. The extra columns measure differences only. I did not transfer the 245 cutoff to those cameras. This is a second contributor's rerun with the same project tools and fixed alternatives. It tests neither new rules nor the origin of the existing rules. [Provenance remains unverified](../../PROVENANCE.md).

### Public CC0 files

| Source | File | SHA-256 |
|---|---|---|
| raw.pixls.us 1997 | Olympus - E-M1MarkII - 16bit (4:3).ORI | `89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a` |
| Zenodo 23700343 | P1010011.ORF | `d34532152c79ef24b22c60c6cf743cef41fe28196b40fe16b557c16b7a7ea03d` |
| raw.pixls.us 5283 | OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` |
| Zenodo 23700343 | P1010009.ORF | `ce4e204f1df7064076a2fffdfb32284a6a1bf05d9a04c571178710a25f137b8c` |
| raw.pixls.us 1993 | Olympus - E-M1MarkII - 16bit (4:3).ORF | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` |
| raw.pixls.us 1995 | Olympus - E-M1MarkII - 16bit (4:3).ORI | `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f` |
| raw.pixls.us 1998 | Olympus - E-M1MarkII - 16bit (4:3).ORF | `4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71` |
| Zenodo 23700343 | P1010013.ORF | `81acdd3675c329b351a634cfb4e22228f2db8df94f36480690e04416ded0817d` |
| Zenodo 23923637 | PB030009.ORF | `d95afd7b8574efc72ac961931d0ce312ddbbb0b44e6d6272a1654ddaa24b89ad` |
| #338 OM-3 | PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |

## Reproduce

From the repository root at `b49d759`, set `FILE` to each input above in turn. Use the first 500 stored rows in all cases.

```sh
python -I -B tools/compressed_rule_variants.py --rows 500 "$FILE"
```

For the additional count on 1993, run this one-off count as `python -I -B below245.py 500 "$FILE"` with that file. It uses exactly the published list.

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
    print(name, sum(v < 245 for r in rows for v in r), flush=True)
```
