# Independent reproduction of prefix head-width stride sensitivity and later-band transfer (#974)

Author: @radialmonster
Verified by: @ruedbi
Lead: #974
Variant: V1
Reproduces: 2026-11-25--radialmonster--stride-head-sensitivity-reproduction
Builds on: #144, #30, 2026-10-22--radialmonster--later-band-row-stride-drift, 2026-11-25--radialmonster--stride-head-sensitivity-reproduction

## Claim

Independent verification by a second person (`@ruedbi`) reproduces every prefix stride winner, head-32 winner, rows 1000–1299 sign count (`23+/22-` own winner, `14+/31-` fixed head-32), rows 2000–2299 sign cell (`90/90` exact, `20+/25-` own winner, `18+/27-` fixed head-32), and inter-band sign flip count (`19/45` and `20/45`) of `2026-11-25--radialmonster--stride-head-sensitivity-reproduction` (#974) across all nine original public CC0 files. Extending the identical protocol (`heads = 8, 16, 32, 64, 128`, scan `W..W+1200`, rows `0..299`, `1000..1299`, and `2000..2299`) to three additional public CC0 bodies (`3588` E-M5 Mark III, `3800` E-M1 Mark III, and `7262` OM-1 Mark II) reproduces head-dependent winner changes on `2/3` bodies (`10/12` combined), and shows that even on head-invariant `7262` (`S = 5566` for all five heads), later-band contrasts flip negative (`+----` in rows 1000–1299 and `-----` in rows 2000–2299). This remains descriptive sensitivity of one nominal candidate-token fold, not a measurement of physical rows, head length, or variant membership.

## Original evidence

Finding `2026-11-25--radialmonster--stride-head-sensitivity-reproduction` (self-verified for lead `#974`) evaluated `tools/stride_head_sensitivity.py` and `tools/token_band_profile.py` at `4b0f9b3750c8fd492cc148762d1c9d926d9fcea2` on nine public CC0 files (`1993`, `1995`, `1997`, `1998`, `6343`, `6344`, `6345`, `8549`, `5283`) with heads `8, 16, 32, 64, 128`, candidate strides `W..W+1200`, `q` capped at 40, and 300-row bands starting at rows `0`, `1000`, and `2000`:

- Prefix winner changes with head width on `8/9` files (all except `8549`), with `45/45` positive prefix scores.
- Rows `1000–1299`: `23+/22-` own-head winners and `14+/31-` fixed head-32 winners.
- Rows `2000–2299`: `20+/25-` own-head winners and `18+/27-` fixed head-32 winners, with `19/45` and `20/45` sign flips relative to rows `1000–1299`.

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `140a1cd`, with `tools/stride_head_sensitivity.py` and `tools/token_band_profile.py` byte-identical to `4b0f9b3750c8fd492cc148762d1c9d926d9fcea2`). All twelve local public CC0 files matched their `samples/manifest.csv` SHA-256 digests before running. `python -I -B tools/test_stride_head_sensitivity.py` passed (`rc = 0`).

### Exact reproduction of all nine original files (`45/45` prefix, `90/90` band 1000, `90/90` band 2000)

All nine files matched the original CLI run and every cell of the rows `2000–2299` table (signs ordered for heads `8 / 16 / 32 / 64 / 128` using the unrounded `sum_contrast_numerator`):

| Public ID | W x H | Head-32 winner | Own winners (`8, 16, 32, 64, 128`) | Rows 1000–1299 (own / h32) | Rows 2000–2299 (own / h32) |
| ---: | --- | ---: | --- | --- | --- |
| 1993 | 5240x3912 | 5240 | 5252, 5252, 5240, 5240, 5240 | `--+++` / `+++++` | `+++++` / `+++++` |
| 1995 | 5240x3912 | 5240 | 5241, 5240, 5240, 5240, 5240 | `-----` / `-----` | `+----` / `-----` |
| 1997 | 5240x3912 | 5240 | 5241, 5240, 5240, 5240, 5240 | `-----` / `-----` | `+----` / `-----` |
| 1998 | 5240x3912 | 5240 | 6431, 5240, 5240, 5240, 5240 | `+----` / `-----` | `+----` / `-----` |
| 6343 | 5240x3912 | 5472 | 5469, 5469, 5472, 5469, 5469 | `++-++` / `-----` | `+++++` / `+++++` |
| 6344 | 8200x6132 | 8365 | 8365, 8365, 8365, 8365, 8364 | `--+++` / `--+++` | `----+` / `-----` |
| 6345 | 5240x3912 | 5533 | 5531, 5531, 5533, 5532, 5531 | `++-++` / `-----` | `--++-` / `+++++` |
| 8549 | 5240x3912 | 5327 | 5327, 5327, 5327, 5327, 5327 | `+++++` / `+++++` | `---+-` / `---+-` |
| 5283 | 5220x3912 | 6010 | 6010, 6013, 6010, 5989, 5990 | `-++-+` / `--+--` | `++-+-` / `++---` |

Original-cohort totals match identically: `8/9` files change winning stride across heads, `45/45` prefix winners are positive, rows `1000–1299` give `23+/22-` (own) and `14+/31-` (fixed head-32), rows `2000–2299` give `20+/25-` (own) and `18+/27-` (fixed head-32), and `19/45` (own) and `20/45` (fixed head-32) signs flip between rows `1000–1299` and `2000–2299`.

### Extension to three additional public CC0 bodies (`3588`, `3800`, `7262`)

Applying the identical `stride_head_sensitivity.compare` + `token_band_profile.profile` protocol (rows `0–299`, `1000–1299`, and `2000–2299`, all `300/300` complete nominal rows and finite scores) to three additional bodies not in `#974`:

| Public ID and name | SHA-256 | W x H | Head-32 winner | Own winners (`8, 16, 32, 64, 128`) | Rows 1000–1299 (own / h32) | Rows 2000–2299 (own / h32) |
| --- | --- | --- | ---: | --- | --- | --- |
| 3588, OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | 5240x3912 | 5240 | 6431, 5240, 5240, 5240, 5240 | `-----` / `-----` | `+-+++` / `+-+++` |
| 3800, Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | 5240x3912 | 5998 | 6335, 6387, 5998, 5289, 5290 | `+++++` / `+++++` | `--+--` / `+++++` |
| 7262, OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | 5220x3912 | 5566 | 5566, 5566, 5566, 5566, 5566 | `+----` / `+----` | `-----` / `-----` |

Selected prefix standardized scores (`z`) on the three added bodies:
- `3588`: `2.540244` (h=8, S=6431), `18.562006` (h=16, S=5240), `47.200926` (h=32, S=5240), `38.684296` (h=64, S=5240), `28.828725` (h=128, S=5240).
- `3800`: `2.537525` (h=8, S=6335), `3.215610` (h=16, S=6387), `3.170300` (h=32, S=5998), `3.827303` (h=64, S=5289), `5.014441` (h=128, S=5290).
- `7262`: `4.619835` (h=8), `6.636938` (h=16), `8.151109` (h=32), `9.076251` (h=64), `10.141500` (h=128), all at `S = 5566`.

Across the three added bodies: `2/3` change winning stride across heads (`10/12` combined), `15/15` prefix scores are positive, rows `1000–1299` give `6+/9-` (own) and `6+/9-` (fixed head-32), rows `2000–2299` give `5+/10-` (own) and `9+/6-` (fixed head-32), and `9/15` (own) and `5/15` (fixed head-32) signs flip between bands. Even `7262`, whose prefix winner `5566` is invariant across all five heads, drops to `1+/4-` in rows `1000–1299` and `0+/5-` in rows `2000–2299`.

Limitations: all caveats of `2026-11-25--radialmonster--stride-head-sensitivity-reproduction` remain in force. The three added files are previously studied public CC0 captures; different heads and strides share overlapping tokens within a band, and no physical row origin, row length, or codec syntax follows.

## Reproduce

At repo commit `140a1cd` (`tools/stride_head_sensitivity.py` and `tools/token_band_profile.py` unchanged since `4b0f9b3750c8fd492cc148762d1c9d926d9fcea2`), run the self-test and the CLI on the nine original public CC0 files listed in `2026-11-25--radialmonster--stride-head-sensitivity-reproduction`:

```sh
python -I -B tools/test_stride_head_sensitivity.py
python -I -B tools/stride_head_sensitivity.py --sample ID PUBLIC_NAME SHA256 FILE [...]
python -I -B tools/token_band_profile.py --sample ID PUBLIC_NAME SHA256 FILE --stride S --head K --start-row 2000 --rows 300
```

For the three added bodies (`3588`, `3800`, `7262`), call `stride_head_sensitivity.scan_payload` / `stride_head_sensitivity.compare` on `1300 * (W + 1200)` tokens and `token_band_profile.profile` at `--start-row 2000 --rows 300` on `2300 * max(winners)` tokens for each hash-verified public CC0 file above.
