# Literal Rice k4 and k5 boundary counts on five public OM-3 files

Author: @radialmonster
Verified by: @mszyndel
Lead: #574
Variant: unassigned
Builds on: #339, 2026-10-27--mtakemoto--controlled-flat-family-counts
Reproduces: 2026-10-27--radialmonster--rice-boundary-reproduction

## Claim

The positive shared endpoints of the literal stop-1 Rice k=4 and k=5 parses reproduce on all six original 3 MB cases and their six 6 MB extensions. Two additional dark captures have fewer shared endpoints in the original byte order than after the fixed shuffle at both lengths.

## Original evidence

The lead and [original finding](2026-10-27--radialmonster--rice-boundary-reproduction.md) used `tools/rice_boundary_compare.py` at `e8ad4a3`. In the first 3,000,000 bytes the white, ISO 200 dark and ISO 800 dark had 2, 5 and 6,266 positive shared endpoints respectively. The corresponding shuffled counts were 1, 57,878 and 137,097. The 6,000,000-byte counts were 2, 6 and 12,662 in original order and 5, 115,427 and 273,582 after shuffling.

All five OM-3 inputs are public CC0 captures from #338. I checked the SHA-256 values against `samples/om3-flat-338-provenance.json` and `samples/manifest.csv` before the runs.

| Input | Role | SHA-256 |
|---|---|---|
| PA210010.ORF | Original white | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` |
| PA200010.ORF | Original dark ISO 200 | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200012.ORF | Original dark ISO 800 | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200011.ORF | Additional dark ISO 200 | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200013.ORF | Additional dark ISO 800 | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |

## Verification

On 2026-12-22 I ran the same tool afresh on all five inputs at both lengths, in original and shuffled order. The checkout was `af56732`. The tool and its two local dependencies were unchanged from `e8ad4a3`. All 20 runs completed. On the original files I matched every tabulated count, endpoint, span, residual and tail in the two published windows. PA200011 and PA200013 were outside the lead and its first verification.

Each parse starts at bit zero, MSB first. A shared endpoint must be positive and complete in both parses. The maximum span covers closed intervals only, starting at the previous shared endpoint or zero for the first interval. All pairs below are k4 / k5. The end is the last complete endpoint, the residual follows it, and the open tail runs from the last shared endpoint to that end. MB denotes 1,000,000 bytes.

| File | MB | Order | Shared | Last shared bit | Max span (bits) | End (bits) | Residual (bits) | Tail (bits) | Tail (words) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| PA210010.ORF | 3 | real | 2 | 31529 | 31396 | 24000000 / 23999995 | 0 / 5 | 23968471 / 23968466 | 3993215 / 3993214 |
| PA210010.ORF | 3 | shuffle | 1 | 10126565 | 10126565 | 23999996 / 23999997 | 4 / 3 | 13873431 / 13873432 | 1870630 / 1869336 |
| PA210010.ORF | 6 | real | 2 | 31529 | 31396 | 48000000 / 47999995 | 0 / 5 | 47968471 / 47968466 | 7991683 / 7991682 |
| PA210010.ORF | 6 | shuffle | 5 | 42786507 | 16898376 | 48000000 / 47999993 | 0 / 7 | 5213493 / 5213486 | 703011 / 702499 |
| PA200010.ORF | 3 | real | 5 | 21793383 | 15261360 | 23999995 / 23999997 | 5 / 3 | 2206612 / 2206614 | 367630 / 367629 |
| PA200010.ORF | 3 | shuffle | 57878 | 23999801 | 4069 | 24000000 / 23999995 | 0 / 5 | 199 / 194 | 30 / 28 |
| PA200010.ORF | 6 | real | 6 | 26444345 | 15261360 | 47999996 / 47999997 | 4 / 3 | 21555651 / 21555652 | 3591234 / 3591234 |
| PA200010.ORF | 6 | shuffle | 115427 | 47999823 | 4069 | 47999996 / 47999997 | 4 / 3 | 173 / 174 | 28 / 26 |
| PA200012.ORF | 3 | real | 6266 | 23996530 | 31203 | 23999995 / 23999998 | 5 / 2 | 3465 / 3468 | 578 / 578 |
| PA200012.ORF | 3 | shuffle | 137097 | 23999851 | 1750 | 23999995 / 23999996 | 5 / 4 | 144 / 145 | 23 / 20 |
| PA200012.ORF | 6 | real | 12662 | 47997361 | 39120 | 47999999 / 47999995 | 1 / 5 | 2638 / 2634 | 440 / 439 |
| PA200012.ORF | 6 | shuffle | 273582 | 47999947 | 1957 | 47999999 / 48000000 | 1 / 0 | 52 / 53 | 9 / 8 |
| PA200011.ORF | 3 | real | 5 | 19269319 | 12250815 | 24000000 / 23999995 | 0 / 5 | 4730681 / 4730676 | 788147 / 788146 |
| PA200011.ORF | 3 | shuffle | 59321 | 23999501 | 4355 | 23999998 / 23999995 | 2 / 5 | 497 / 494 | 77 / 72 |
| PA200011.ORF | 6 | real | 8 | 46398827 | 14506717 | 47999997 / 47999999 | 3 / 1 | 1601170 / 1601172 | 266760 / 266760 |
| PA200011.ORF | 6 | shuffle | 119030 | 47998469 | 4355 | 47999998 / 47999999 | 2 / 1 | 1529 / 1530 | 245 / 230 |
| PA200013.ORF | 3 | real | 6414 | 23999062 | 42215 | 23999997 / 23999998 | 3 / 2 | 935 / 936 | 156 / 156 |
| PA200013.ORF | 3 | shuffle | 137565 | 23999954 | 2142 | 23999999 / 24000000 | 1 / 0 | 45 / 46 | 7 / 7 |
| PA200013.ORF | 6 | real | 13016 | 47997493 | 42215 | 47999999 / 47999997 | 1 / 3 | 2506 / 2504 | 418 / 417 |
| PA200013.ORF | 6 | shuffle | 274634 | 47999914 | 2142 | 47999995 / 47999998 | 5 / 2 | 81 / 84 | 13 / 12 |

The white file illustrates the limit of the span statistic. In original order the last shared endpoint is bit 31,529 at both lengths. The 6 MB window leaves over 47 million bits of complete words after that point in both parses. The maximum closed span of 31,396 bits does not bound this unfinished interval.

This reproduces the measurement with the same parser, locator and shuffle. The comparison cannot identify the camera code, physical framing, synchronization of internal states or a causal effect of ISO.

## Reproduce

From the repository root at `af56732`, set `FILE` to each input in the table and run the following commands. Each shuffle uses a fresh seed of 20261022 on the entire payload before taking the prefix.

```sh
python -I -B tools/rice_boundary_compare.py "$FILE" --prefix-bytes 3000000
python -I -B tools/rice_boundary_compare.py "$FILE" --prefix-bytes 3000000 --shuffle --seed 20261022
python -I -B tools/rice_boundary_compare.py "$FILE" --prefix-bytes 6000000
python -I -B tools/rice_boundary_compare.py "$FILE" --prefix-bytes 6000000 --shuffle --seed 20261022
```

Read `positive_shared`, `last_shared` and `intervals.span_max`. The final four columns use `last_endpoint`, `residual_bits`, `open_tail_bits` and `open_tail_words` from the two entries of `parses`.
