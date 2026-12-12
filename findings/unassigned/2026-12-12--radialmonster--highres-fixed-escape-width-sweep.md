# Fixed escape-width sweep misses High Res site counts

Author: @radialmonster
Verified by: @radialmonster
Lead: #1159
Variant: unassigned
Builds on: #87, #197, #1060

## Claim

In two public OM-3 High Res ORFs, none of the 153 fixed raw escape widths from 8 through 160 bits gives exactly as many candidate words as stored sites when ordinary words use k=6. The last complete candidate ends at the same bit for all widths on each file. Two public OM-1 Mark II High Res ORFs give the same scoped result.

## Original evidence

Lead #1159 swept the full declared strip independently for each escape width D. The walk begins at bit 48, after 47 literal zeros and a one. An ordinary word has up to eleven zeros, a one and six suffix bits. A capped word has exactly twelve zeros followed by D bits. All D-bit values count. The walk stops before an incomplete final word. The reference count is the stored width times height.

The OM-3 inputs 7801 and 7803 are both listed as `OM System - OM-3 - 16bit (4:3).ORF` in the CC0 catalogue. Complete SHA-256 values are `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` and `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0`, respectively. The [grammar probe from #1158](https://github.com/radialmonster/orf-cleanroom/blob/8ef2e40/tools/bit_depth_grammar_probe.py) reproduces the rule with explicit grammar pairs.

## Verification

A separate full sweep after the lead reproduced all 306 original records. The Python grammar probe independently reproduced the two reported widths that bracket the target on each OM-3 file, using a sequential prefix search in place of the original packed-byte cursor. The sweep also ran on the CC0 catalogue inputs 7267 and 7269, both named `OM System - OM-1 Mark II - 16bit (4:3).orf`. Their SHA-256 values are `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` and `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec`, respectively. All actual hashes matched the retained public records.

| CC0 ID | Stored sites | Widths with exact count | Closest D | Signed word surplus at closest D | Bits left at every width |
| --- | ---: | ---: | ---: | ---: | ---: |
| 7801 | 80,927,712 | 0/153 | 128 | −3,403 | 6 |
| 7803 | 50,110,704 | 0/153 | 107 | −1,113 | 4 |
| 7267 | 80,927,712 | 0/153 | 42 | +15,830 | 2 |
| 7269 | 50,110,704 | 0/153 | 50 | −29,249 | 3 |

At D=127 and D=128, the 7801 word totals are 80,938,383 and 80,924,309. At D=106 and D=107, the 7803 totals are 50,128,050 and 50,109,591. Each pair has the same terminal bit on its file. The results give a constraint on fixed-width candidates. Physical site mapping and cursor-dependent rules remain open.

## Reproduce

At `8ef2e4019a75bf818f8d9bdf1edeb708d70938a5`, verify the input against `samples/manifest.csv` and run the tool with the matching public name, hash and local file path. This example checks the OM-3 bracketing widths.

```text
python -I -B tools/bit_depth_grammar_probe.py --prefix-bytes 125000000 --grammar 6 106 --grammar 6 107 --grammar 6 127 --grammar 6 128 --sample NAME SHA256 FILE
```

For the full sweep, pass one `--grammar 6 D` argument per integer D from 8 through 160. Confirm that `parsed_prefix_bits` equals `payload_bits`, then subtract the stored width times height from `words` and compare `residual_bits` across hypotheses.
