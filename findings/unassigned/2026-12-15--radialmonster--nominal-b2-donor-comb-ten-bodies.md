# Nominal-lattice b2 donor comb reproduces on E-M1 Mark II 1993 and transfers to calm E-M5 Mark III 3588 but fails on eight busy or other-width bodies

Author: @radialmonster
Verified by: @ruedbi
Lead: #30
Variant: unassigned
Partial: nominal-lattice b2 donor-comb contingencies at lags 2W-2, 2W and 2W+2 across all four ((t//W)%2, (t%W)%2) classes on ten public CC0 bodies (first 262,144 complete tokens, zero extra escape bits, endpoint q at least 17 omitted); not #30's unspecified private donor metric, serpentine/physical row order or other #30 negatives
Builds on: #11, #268

## Claim

Using unchanged `tools/token_donor_comb_probe.py` (first `262,144` complete candidate tokens from payload bit zero, `q` zeros + stop bit + 5-bit suffix, zero extra escape bits, endpoint `q >= 17` pairs omitted, lags `2W-2`, `2W`, and `2W+2` split into the four nominal `((t//W)%2, (t%W)%2)` parity classes):

1. All four width-transfer files in `stats/lead30-donor-width-transfer.json` (`241` E-P3, `1051` E-M1, `4126` E-M10 Mark IV, `6946` TG-7) reproduce bit-for-bit across all 48 contingency tables, pair/omission counts, bit endpoints, and correlations (`0/4` files pass the strict `+ / - / +` sign criterion across all four classes; `1/16` individual classes passes, `4126` class `(1,0)`).
2. The `#268` baseline reproduces identically (`1993` E-M1 Mark II passes `4/4` classes with `r` in `[+0.0979..+0.1348]` at `2W-2`, `[-0.1564..-0.1011]` at `2W`, `[+0.0581..+0.0932]` at `2W+2`; `6343` OM-5 passes `0/4` with `|r| <= 0.0046`).
3. Across four additional public CC0 bodies not in `#268` or `stats/lead30-donor-width-transfer.json` (`3588` E-M5 Mark III, `3800` E-M1 Mark III, `7262` OM-1 Mark II, `7796` OM-3), calm 5240-wide E-M5 Mark III `3588` (`1` escape in `262,144` tokens) transfers the strict `+ / - / +` pattern to all `4/4` nominal classes at even larger amplitude than `1993` (`r` in `[+0.1120..+0.1371]` at `2W-2`, `[-0.2150..-0.1468]` at `2W`, `[+0.0821..+0.1045]` at `2W+2`), whereas the three busier/drifting bodies (`3800`, `7262`, `7796`) pass `0/4` classes (`|r| <= 0.0089`).

This verifies that the nominal `2W-2 / 2W / 2W+2` all-class `+ / - / +` `b2` comb occurs on a second 5240-wide body (`E-M5 Mark III 3588`) alongside `1993`, while failing to appear at fixed nominal stride `W` on `8/10` tested bodies. Because nominal `W` is not an established physical row stride on busy files, this descriptive result neither establishes serpentine/shear/mirror physical layout nor contradicts `#30`'s unspecified private donor metric.

## Original evidence

Lead `#30` (by `@radialmonster`, 2026-10-19) noted that the donor correlation comb at offsets `2W-2`, `2W`, `2W+2` was identical across all four `(row parity, column parity)` classes on its tested calm stream, arguing against serpentine row order. Subsequent unverified public diagnostics under `#30` introduced `tools/token_donor_comb_probe.py` (`#268`, testing `1993` and `6343`) and `stats/lead30-donor-width-transfer.md` / `.json` (`#291`, testing `241`, `1051`, `4126`, `6946`, finding `0/4` files and `1/16` classes matching the strict `+ / - / +` sign criterion).

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `134756e`, `tools/token_donor_comb_probe.py` at `f009e96d6d12fe78caf778b9ec8eb0720f2ef4c4`). All ten public CC0 files matched their `samples/manifest.csv` SHA-256 digests before running. Tool self-tests passed: `tools/test_token_donor_comb_probe.py` (`rc = 0`) and `tools/suffix_joint_probe.py --self-test` (`rc = 0`). All ten files parsed `262,144` complete tokens with `0` prefix shortfall and `0` failures.

Comparison against `stats/lead30-donor-width-transfer.json`: all four sample objects (`241`, `1051`, `4126`, `6946`) matched identically across every 2x2 contingency table, pair count, escape-omission count, bit offset, and binary Pearson correlation (`4/4` exact JSON equality).

### Complete ten-body table (class order `(0,0), (0,1), (1,0), (1,1)`)

| Public ID and name | SHA-256 | W x H | Bits consumed | Escapes (`q>=17`) | Strict `+-+` classes | `r` at `2W-2` | `r` at `2W` | `r` at `2W+2` |
| --- | --- | --- | ---: | ---: | --- | --- | --- | --- |
| 1993, Olympus - E-M1MarkII - 16bit (4:3).ORF | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | 5240x3912 | 1,595,634 | 1 | `4/4` (`+-+` all) | `0.103217, 0.097927, 0.112929, 0.134802` | `-0.145248, -0.142187, -0.101085, -0.156417` | `0.058064, 0.059401, 0.072084, 0.093218` |
| 6343, OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | 5240x3912 | 1,725,464 | 34 | `0/4` | `0.002080, -0.003222, 0.002628, -0.001692` | `0.003599, 0.002524, 0.002526, -0.004620` | `-0.001498, 0.002149, 0.003939, -0.002664` |
| 241, Olympus - E-P3 - 16bit (4:3).ORF | `540edabdd9d4e6ef8602f56443730cc3133d714dc4d3d2c607e2f0aa6be5cbcd` | 4080x3040 | 1,737,004 | 3 | `0/4` | `0.003313, 0.005719, 0.000212, -0.001475` | `0.000853, -0.004124, 0.001120, -0.001037` | `-0.000620, -0.000431, 0.000523, -0.003789` |
| 1051, Olympus - E-M1 - 16bit (4:3).orf | `19ba17e778ae802d4039f0e88bb1cd68825780788b8058c479067e32b9a63eda` | 4640x3472 | 1,775,448 | 3 | `0/4` | `-0.005738, -0.007002, 0.002642, -0.003752` | `-0.002713, 0.001526, -0.005021, 0.005140` | `0.002163, -0.002567, -0.003233, 0.002969` |
| 4126, Olympus - E-M10 Mark IV - 16bit (4:3).ORF | `ce03e936cb2e8131343e7045a3249f78477bd2ae944e121ace72058b89fef509` | 5200x3904 | 1,737,857 | 1 | `1/4` (`(1,0)`) | `0.001329, 0.008800, 0.007903, 0.008894` | `0.003008, 0.001836, -0.001061, 0.006188` | `0.004521, 0.012893, 0.000416, 0.002063` |
| 6946, OM System - TG-7 - 16bit (4:3).ORF | `4f7344c67bfcfcfec45f754195ba612fc2ad6312f5fab87812bf04b9e9e7d46a` | 4040x3016 | 1,946,399 | 2235 | `0/4` | `-0.002506, -0.005001, -0.001292, 0.002843` | `0.007258, -0.001990, -0.005597, 0.001292` | `0.000878, 0.003944, 0.006427, -0.001472` |
| 3588, OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | 5240x3912 | 1,595,569 | 1 | `4/4` (`+-+` all) | `0.137146, 0.112010, 0.119193, 0.126340` | `-0.214980, -0.146815, -0.182147, -0.204218` | `0.104529, 0.082096, 0.087837, 0.101163` |
| 3800, Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | 5240x3912 | 1,725,196 | 2 | `0/4` | `0.003958, 0.000355, 0.003610, 0.004893` | `0.000594, -0.003699, -0.001674, -0.003587` | `-0.002238, -0.004100, -0.002471, -0.000667` |
| 7262, OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | 5220x3912 | 1,790,936 | 1156 | `0/4` | `0.005147, -0.006298, -0.002087, 0.004103` | `0.004507, -0.001816, 0.005023, 0.001106` | `0.001368, 0.006254, 0.001209, 0.003709` |
| 7796, OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | 5220x3912 | 1,846,686 | 557 | `0/4` | `-0.001005, -0.005475, 0.008876, 0.000908` | `-0.001857, 0.007166, 0.000070, 0.003475` | `0.006020, -0.001932, -0.000745, 0.002086` |

Both files passing all four nominal classes (`1993` and `3588`) are calm 5240x3912 captures with only `1` parsed escape in the first `262,144` tokens (`~6.087` bits/token) and known prefix stride `S = W = 5240`. The eight failing files either have `S > W` or higher escape/token-length rates (`6.58..7.42` bits/token), where a fixed `2W` lag does not lock onto a constant row stride.

Limitations: `W` is nominal declared width, not an established token row length on busy captures; omitting endpoint `q >= 17` pairs does not repair uncertain post-escape framing; all ten inputs are previously studied public CC0 files; and exact contingency signs are descriptive with no calibrated significance model. No serpentine, shear, mirror, or physical-row rule follows.

## Reproduce

At repo commit `134756e` (`tools/token_donor_comb_probe.py` at `f009e96d6d12fe78caf778b9ec8eb0720f2ef4c4`), run the tool tests and invoke the CLI on the ten hash-verified public CC0 files listed in the table above:

```sh
python -I -B tools/test_token_donor_comb_probe.py
python -I -B tools/suffix_joint_probe.py --self-test
python -I -B tools/token_donor_comb_probe.py --sample ID PUBLIC_NAME FILE [...]
```
