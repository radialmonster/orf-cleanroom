# Expanded radius-64 head-by-stride held-out transfer fails across nine of fifteen selections on five public CC0 bodies

Author: @radialmonster
Verified by: @ruedbi
Lead: #144
Variant: V1
Partial: radius-64 head-by-stride training selection (rows 0-149) and non-overlapping held-out test transfer (rows 154-303) at heads 8, 32 and 128 on five above-width public CC0 files; not global stride search, physical row boundaries or decoding
Builds on: #11, #218, #266

## Claim

Using unchanged `tools/token_head_stride_probe.py` (`--radius 64`, heads `8, 32, 128`, `150` training rows `0..149`, non-overlapping held-out `150`-row test starting at candidate row `154` with a global non-overlap gap of `1,852..4,584` tokens):

1. OM-5 `6343` (`center = 5472`, search `5408..5536`) reproduces `stats/lead144-om5-expanded-stride-boundary.json` identically across all 387 head/stride cells: `1,682,944` tokens (`11,052,864` bits), all three heads uniquely select interior `S = 5455` (`training z = 5.9889 / 12.5020 / 19.8620`), and held-out test scores drop to `+0.0171 / -1.0518 / -3.1547`.
2. Extending the exact `--radius 64` held-out protocol to four additional above-width public CC0 files (`6345` OM-5 ORI `center = 5533`, `8549` OM-5 Mark II `center = 5327`, `5283` OM-1 `center = 6010`, `7262` OM-1 Mark II `center = 5566`; `15` head-by-file selections total) shows:
   - All `15/15` training winners lie strictly interior to `[center - 64, center + 64]` (`0/15` search-edge hits), yet `0/15` equal their historical 300-row center stride (shifting by `-41` to `+50` tokens on the 150-row training split).
   - On the immediately following non-overlapping 150-row held-out split (`rows 154..303`), `9/15` selected strides flip negative (`3/3` on `5283`, `2/3` on `6343`, `2/3` on `6345`, `2/3` on `7262`) and only `6/15` remain positive (`8549` keeps `3/3` positive at modest `z = +0.1100 / +1.8475 / +2.4615`, `6345` `h=8` reaches `+5.7040`, `7262` `h=32` reaches `+2.8979`).

Thus even over adjacent 150-row halves within the first 304 candidate rows, locally optimal above-width strides shift away from their 300-row centers and fail to preserve positive sign in `9/15` held-out splits. No global stride maximum, physical row origin, or decoder rule follows.

## Original evidence

Lead `#144` (by `@radialmonster`, 2026-10-21) reported 300-row above-width prefix strides `S > W` on busy bodies. A subsequent unverified `stats/` report (`stats/lead144-om5-expanded-stride-boundary.md` / `.json`) ran `tools/token_head_stride_probe.py --radius 64` centered at `5472` on `6343` to resolve a prior lower-edge hit at `5456`, finding all three heads (`8, 32, 128`) uniquely selected interior `S = 5455` on rows `0..149` while held-out rows `154..303` dropped to `+0.0171 / -1.0518 / -3.1547`.

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `bf231df`, `tools/token_head_stride_probe.py` at `4263fa37ab43d6204380d5a65273655399698a61`). All five public CC0 files matched their `samples/manifest.csv` SHA-256 digests before running. `python -I -B tools/test_token_head_stride_probe.py` passed (`rc = 0`). All five runs completed with `ok = True`, `complete = True`, and `token_shortfall = 0`.

On `6343`, `parsed_tokens` (`1,682,944`), `consumed_bits` (`11,052,864`), `test_start_candidate_row` (`154`), all three `selected_stride` values (`5455`), and all training and held-out test `signed_mean_over_se` scores matched `stats/lead144-om5-expanded-stride-boundary.json` within `1e-12`.

### Complete five-file radius-64 head-by-stride holdout table

Each selection cell reports `selected S (INT/EDGE), train z, held-out test z (test mean head-minus-rest)`:

| Group | Public ID and name | SHA-256 | Center (`[lo..hi]`, gap, bits) | Head `8` | Head `32` | Head `128` |
| --- | --- | --- | --- | --- | --- | --- |
| orig | 6343, OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | 5472 (`5408..5536`, 2432, 11052864) | `5455 (INT), tr=5.9889, te=+0.0171 (+0.000865)` | `5455 (INT), tr=12.5020, te=-1.0518 (-0.037691)` | `5455 (INT), tr=19.8620, te=-3.1547 (-0.077091)` |
| ext | 6345, OM System - OM-5 - 16bit (4:3).ORI | `c8277d133c7ac86c7e4af5787fa06515fef8fe044c1b22209c62704537c48e02` | 5533 (`5469..5597`, 2676, 11301024) | `5531 (INT), tr=5.1979, te=+5.7040 (+0.233329)` | `5516 (INT), tr=10.8303, te=-2.8097 (-0.085093)` | `5528 (INT), tr=17.8526, te=-0.9062 (-0.023737)` |
| ext | 8549, OM System - OM-5 Mark II - 16bit (4:3).ORF | `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` | 5327 (`5263..5391`, 1852, 10691971) | `5273 (INT), tr=2.2444, te=+0.1100 (+0.003642)` | `5332 (INT), tr=2.8586, te=+1.8475 (+0.044420)` | `5332 (INT), tr=3.0671, te=+2.4615 (+0.041184)` |
| ext | 5283, OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | 6010 (`5946..6074`, 4584, 12855435) | `5974 (INT), tr=4.1738, te=-2.9017 (-0.134925)` | `5969 (INT), tr=6.7474, te=-2.3274 (-0.069187)` | `5972 (INT), tr=8.9615, te=-7.5860 (-0.247121)` |
| ext | 7262, OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | 5566 (`5502..5630`, 2808, 11528394) | `5558 (INT), tr=4.6413, te=-2.5918 (-0.163617)` | `5614 (INT), tr=6.4629, te=+2.8979 (+0.157154)` | `5616 (INT), tr=9.8356, te=-2.1809 (-0.083265)` |

Limitations: each candidate stride uses absolute `r * S` token blocks with no phase refit; `q` is capped at 40 with zero extra escape skip; the centers are previously published exploratory 300-row strides on previously studied CC0 files; and signed mean/SE is descriptive without calibrated significance.

## Reproduce

At repo commit `bf231df` (`tools/token_head_stride_probe.py` at `4263fa37ab43d6204380d5a65273655399698a61`), run the unit tests and invoke the CLI with `--radius 64` on the five hash-verified public CC0 files listed above:

```sh
python -I -B tools/test_token_head_stride_probe.py
python -I -B tools/token_head_stride_probe.py --radius 64 --sample ID PUBLIC_NAME SHA256 CENTER FILE [...]
```
