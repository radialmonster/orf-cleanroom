# Token-parity mean contribution to q lag differences (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #585
Variant: unassigned
Reproduces: 2026-10-27--radialmonster--q-parity-lag-reproduction
Builds on: #86, 2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null, 2026-10-27--radialmonster--q-parity-lag-reproduction

## Claim

Independent reproduction of `2026-10-27--radialmonster--q-parity-lag-reproduction` (lead #585) by a different contributor (`@ruedbi`) matches every reported lag-1 and lag-2 Pearson correlation, between-parity component, and between-delta share to 12 decimal places on all four public CC0 q47-prefix files (7267, 7269, 7801, 7803) at both `--tokens 1000000` and `--tokens 2000000`. Extending the same tool to a wider `--tokens 4000000` prefix on all four files and to six additional OM-1 Mark II and OM-3 CC0 files not used in lead #585 (7262, 7263, 7265, 7796, 7797, 7799 at `--tokens 1000000`) shows the same outcome: whenever `r2 - r1 > 0`, the between-parity mean component share is far below 0.5 (`0.000002` to `0.002035`).

## Original evidence

See `2026-10-27--radialmonster--q-parity-lag-reproduction` (lead #585, opened and self-verified by `@radialmonster` on 2026-10-27 using `tools/q_parity_covariance.py` at `df652ca`). On 7267 and 7269 (OM-1 Mark II q47 High Res), the between-parity share of `r2 - r1` was `0.000001938071` and `0.000005385922` at 1M tokens and `0.000021385830` and `0.000006352369` at 2M tokens (`>= 0.5: false`), while on 7801 and 7803 (OM-3 q47 High Res), `r2 - r1 <= 0` (`not applicable`).

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` using `python -I -B tools/q_parity_covariance.py` (`df652cabe9ede38faed68e3acdc6758b28abadbf`, unchanged at repo `0fb0cdd`) under Python 3.8.10. All ten local CC0 files were matched by SHA-256 against `samples/manifest.csv`:

- 7267 `OM System - OM-1 Mark II - 16bit (4:3).orf` `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` (`10386x7792`, `8.450` bpp)
- 7269 `OM System - OM-1 Mark II - 16bit (4:3).orf` `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec` (`8172x6132`, `8.794` bpp)
- 7801 `OM System - OM-3 - 16bit (4:3).ORF` `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` (`10386x7792`, `8.208` bpp)
- 7803 `OM System - OM-3 - 16bit (4:3).ORF` `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0` (`8172x6132`, `8.446` bpp)
- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` (`5220x3912`, `8.078` bpp)
- 7263 `OM System - OM-1 Mark II - 16bit (4:3).orf` `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba` (`8180x6132`, `7.191` bpp)
- 7265 `OM System - OM-1 Mark II - 16bit (4:3).orf` `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3` (`10400x7792`, `6.980` bpp)
- 7796 `OM System - OM-3 - 16bit (4:3).ORF` `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` (`5220x3912`, `7.764` bpp)
- 7797 `OM System - OM-3 - 16bit (4:3).ORF` `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f` (`8180x6132`, `6.993` bpp)
- 7799 `OM System - OM-3 - 16bit (4:3).ORF` `9da7407d27007320c5bcf4e4d0b8c5c7bb533669cf4fabdf4e6a4b567cf318cc` (`10400x7792`, `6.760` bpp)

### Exact reproduction of 1M-token and 2M-token prefixes

All 8 original runs (4 files x 1M and 2M tokens) reproduced every rounded 12-decimal entry identically:

- 1M tokens:
  - 7267: `r1=0.086010584603`, `r2=0.115710063669`, `between1=-0.000000028364`, `between2=0.000000029196`, `share=0.000001938071`, `>= 0.5: false` (`consumed_bits=6929498`)
  - 7269: `r1=0.076278736579`, `r2=0.146467692931`, `between1=-0.000000187911`, `between2=0.000000190121`, `share=0.000005385922`, `>= 0.5: false` (`consumed_bits=7061064`)
  - 7801: `r1=0.027549707530`, `r2=0.015588614423`, `between1=-0.000005449150`, `between2=0.000005437646`, `not applicable` (`consumed_bits=7027040`)
  - 7803: `r1=0.035322375910`, `r2=0.027012072224`, `between1=-0.000000273099`, `between2=0.000000270444`, `not applicable` (`consumed_bits=7137424`)
- 2M tokens:
  - 7267: `r1=0.088748422565`, `r2=0.122335466604`, `between1=-0.000000359141`, `between2=0.000000359145`, `share=0.000021385830`, `>= 0.5: false` (`consumed_bits=13822685`)
  - 7269: `r1=0.081053788224`, `r2=0.148531188802`, `between1=-0.000000213724`, `between2=0.000000214917`, `share=0.000006352369`, `>= 0.5: false` (`consumed_bits=14066392`)
  - 7801: `r1=0.028266162011`, `r2=0.016892259198`, `between1=-0.000001004046`, `between2=0.000001001566`, `not applicable` (`consumed_bits=14049533`)
  - 7803: `r1=0.033683887237`, `r2=0.027852642449`, `between1=-0.000000682081`, `between2=0.000000679995`, `not applicable` (`consumed_bits=14293552`)

### Wider 4M-token prefix on the four original files

| Public ID | r1 | r2 | between1 | between2 | share | >= 0.5 | consumed_bits |
|---|---:|---:|---:|---:|---:|---|---:|
| 7267 | 0.093503131113 | 0.121954044263 | -0.000000165044 | 0.000000165560 | 0.000011620150 | false | 27502270 |
| 7269 | 0.086847723923 | 0.147854068000 | -0.000000059901 | 0.000000059579 | 0.000001958478 | false | 27977346 |
| 7801 | 0.027994576677 | 0.015666434295 | -0.000000109980 | 0.000000109687 | not applicable | not applicable | 28114715 |
| 7803 | 0.031775589485 | 0.028025766162 | -0.000000460298 | 0.000000459555 | not applicable | not applicable | 28646354 |

### Extension to six additional OM-1 Mark II and OM-3 CC0 files (`--tokens 1000000`)

| Public ID | Model / geometry | r1 | r2 | between1 | between2 | share | >= 0.5 | consumed_bits |
|---|---|---:|---:|---:|---:|---:|---|---:|
| 7262 | OM-1MarkII 5220x3912 | 0.185374124169 | 0.186039408955 | -0.000000679367 | 0.000000674595 | 0.002035160955 | false | 6757744 |
| 7263 | OM-1MarkII 8180x6132 | 0.252747626889 | 0.215172175962 | -0.000000399843 | 0.000000394892 | not applicable | not applicable | 6430852 |
| 7265 | OM-1MarkII 10400x7792 | 0.250101061229 | 0.216905344937 | -0.000000628615 | 0.000000621901 | not applicable | not applicable | 6388864 |
| 7796 | OM-3 5220x3912 | 0.037723446330 | 0.006557332212 | -0.000000137952 | 0.000000136168 | not applicable | not applicable | 7045862 |
| 7797 | OM-3 8180x6132 | 0.089928871874 | 0.072008000401 | -0.000000027495 | 0.000000026375 | not applicable | not applicable | 6741015 |
| 7799 | OM-3 10400x7792 | 0.063631470684 | 0.059008170029 | -0.000000243302 | 0.000000239539 | not applicable | not applicable | 6652144 |

On 7262 (`r2 - r1 = +0.000665`), the between-parity mean component share is `0.002035` (`>= 0.5: false`); on the other five additional files `r2 < r1`, so the positive-difference criterion is not applicable. Across every run (`first_q_capped=8`), the between-parity mean component contributes negligible covariance (`|between| < 6e-6`).

Limits: as in the original finding, this tests only the token-index parity between-group mean contribution under the candidate `q+stop+5` parse capped at 8, and does not rule out other parity structure or establish CFA/row framing or a codec.

## Reproduce

At `0fb0cdd` (`tools/q_parity_covariance.py` at `df652cabe9ede38faed68e3acdc6758b28abadbf`), run on each verified CC0 file (matched by SHA-256 above):

    python -I -B tools/q_parity_covariance.py "<FILE>" --tokens 1000000
    python -I -B tools/q_parity_covariance.py "<FILE>" --tokens 2000000
    python -I -B tools/q_parity_covariance.py "<FILE>" --tokens 4000000

Use `--tokens 1000000`, `2000000`, and `4000000` on 7267, 7269, 7801, 7803, and `--tokens 1000000` on 7262, 7263, 7265, 7796, 7797, 7799.
