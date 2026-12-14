# Nested prefix-length sensitivity of k=5 null excess across 16 OM-1-family files

Author: @radialmonster
Verified by: @ruedbi
Lead: #106
Variant: unassigned
Builds on: 2026-10-21--radialmonster--null-distance-tracks-bpp-within-body, 2026-11-18--radialmonster--null-distance-tracks-bpp-within-body, 2026-10-21--radialmonster--remaining-om1-family-null-distance
Partial: nested prefix-length sensitivity (375k, 1.5M, 6M candidate tokens) of the k=5 Bernoulli-null excess on the ten OM-1 Mark II and OM-3 files from lead #106 comment 49 plus six OM-1-family extension files; scene, ISO, mode and startup-class causality, whole-payload counts and decoding remain open.

## Claim

On the ten public CC0 OM-1 Mark II and OM-3 files in lead #106 comment 49 (ids 7262, 7263, 7265, 7267, 7269, 7796, 7797, 7799, 7801, 7803), the `tools/orf_tokens.py` nested prefix-length sensitivity pass at `--max-tokens` 375,000, 1,500,000 and 6,000,000 completes 30/30 prefix scans and reproduces all reported properties:

- Within each tested body, both 39-zero High Res files exceed both 47-zero High Res files in relative `t/px` excess `100 * (real/null - 1)` at all three token limits:
  - OM-1 Mark II: 39-zero High Res 7263 (`+10.88%`, `+11.57%`, `+12.94%`) and 7265 (`+11.70%`, `+11.79%`, `+12.89%`) exceed 47-zero High Res 7267 (`+2.25%`, `+2.25%`, `+2.89%`) and 7269 (`+0.70%`, `+1.01%`, `+1.96%`) by at least 8.63 percentage points at every limit.
  - OM-3: 39-zero High Res 7797 (`+4.28%`, `+4.16%`, `+3.74%`) and 7799 (`+5.13%`, `+5.18%`, `+4.86%`) exceed 47-zero High Res 7801 (`+0.49%`, `+0.47%`, `+0.44%`) and 7803 (`-0.37%`, `-0.33%`, `-0.54%`) by at least 3.30 percentage points at every limit.
- Estimated excess signs are invariant across all three token limits on all 10 files (9/10 positive at every limit; 7803 negative at every limit).
- The comment 47 real-minus-Bernoulli rates and 6M lag-1/2/3 correlations on 7799 (`+0.0500` at 1.5M, `+0.0470` at 6M; lags `+0.0635/+0.0578/+0.0855`) and 7801 (`+0.0055` at 1.5M, `+0.0051` at 6M; lags `+0.0287/+0.0160/+0.0182`) reproduce exactly.

Extending the same three-limit protocol to six further public CC0 OM-1-family files (OM-1 Mark II ORIs 7264, 7266; OM-3 ORIs 7798, 7800; OM-1 39-zero High Res 5284, 5285; 18 further prefix scans, 48/48 total):

- OM-1 Mark II ORIs remain clearly positive at every limit (`7264`: `+4.51%` to `+5.75%`; `7266`: `+3.48%` to `+4.60%`), tracking the OM-1 Mark II normal-mode band (`7262`: `+4.75%` to `+5.92%`).
- OM-1 39-zero High Res files remain clearly positive and ordered by bpp at every limit (`5284` at 6.947 bpp: `+6.97%`, `+6.91%`, `+6.07%`; `5285` at 6.283 bpp: `+10.04%`, `+10.39%`, `+10.72%`).
- Near-zero high-bpp OM-3 ORIs do not guarantee prefix-length sign invariance: `7800` stays small positive (`+0.25%`, `+0.18%`, `+0.39%`), while `7798` (7.944 bpp) crosses zero across limits (`+0.09%` at 375k, `-0.02%` at 1.5M, `+0.13%` at 6M). Within OM-1 Mark II 39-zero High Res, `7263` (`+12.94%`) also overtakes `7265` (`+12.89%`) by 0.05 percentage points at 6M.

Limits: these are nested prefix estimates from prefix bits-per-token and prefix ones-density, not whole-payload token counts. Scene, bitrate, payload geometry, capture mode and startup class are linked in these public samples, so this measurement does not isolate causal effects of body, mode, ISO or startup class, and does not establish physical framing or decoding.

## Original evidence

Lead #106 (opened 2026-10-20 by @radialmonster) and its 2026-12-11 follow-up comments 47 and 49 reported `tools/orf_tokens.py` (last modified at commit `2744ab6`, unchanged at `30607fe7e051dc80dbb6ec424410123cda00f56b` and `c935ca5`) at `--max-tokens 375000`, `1500000` and `6000000` on ten public CC0 OM-1 Mark II and OM-3 files (7262, 7263, 7265, 7267, 7269, 7796, 7797, 7799, 7801, 7803). Comment 47 gave exact 1.5M and 6M real-minus-Bernoulli differences and 6M lag-1/2/3 correlations for 7799 and 7801. Comment 49 reported 30/30 prefix completions, invariant signs across all 10 files, and both 39-zero High Res files exceeding both 47-zero High Res files within each body at all three limits. Earlier Partial findings (`2026-10-21--radialmonster--null-distance-tracks-bpp-within-body`, independently reproduced in `2026-11-18--radialmonster--null-distance-tracks-bpp-within-body`, and `2026-10-21--radialmonster--remaining-om1-family-null-distance`) reported only the single 1,500,000-token prefix.

## Verification

Independent verification was run on 2026-12-14 UTC by @ruedbi on `tools/orf_tokens.py` at `2744ab6` (HEAD `c935ca5`, Python 3.8.10, `python -I -B`, stdlib only). `python -I -B tools/test_orf_tokens.py` passed all 13 synthetic unit tests.

All 16 public CC0 raw.pixls.us inputs were matched by full SHA-256 against `samples/manifest.csv` before running:
- `5284` (OM-1 High Res 39-zero) `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf`
- `5285` (OM-1 High Res 39-zero) `862dda54644400335633578ea3a37912fbe56429f755499fdbcab9e993543874`
- `7262` (OM-1 Mark II normal) `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- `7263` (OM-1 Mark II High Res 39-zero) `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba`
- `7264` (OM-1 Mark II ORI) `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df`
- `7265` (OM-1 Mark II High Res 39-zero) `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3`
- `7266` (OM-1 Mark II ORI) `1c994e4bf5aa4e48d6ec97a1f83558184a866f71bca2b5b1bf914a159927e199`
- `7267` (OM-1 Mark II High Res 47-zero) `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756`
- `7269` (OM-1 Mark II High Res 47-zero) `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec`
- `7796` (OM-3 normal) `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
- `7797` (OM-3 High Res 39-zero) `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f`
- `7798` (OM-3 ORI) `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43`
- `7799` (OM-3 High Res 39-zero) `9da7407d27007320c5bcf4e4d0b8c5c7bb533669cf4fabdf4e6a4b567cf318cc`
- `7800` (OM-3 ORI) `5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58`
- `7801` (OM-3 High Res 47-zero) `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82`
- `7803` (OM-3 High Res 47-zero) `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0`

All 48 runs (`16 files x 3 limits`) completed as prefix scans (`tokens parsed = N (prefix)`). Excess is computed from the printed four-decimal `real` and `Bernoulli null` estimates as `100 * (real/null - 1)`.

### Ten comment-49 files (30/30 conditions)

| id | Body / class | Payload | bpp | 375k real / null (excess) | 1.5M real / null (excess) | 6M real / null (excess) | 6M min(q,8) lag 1 / 2 / 3 |
| ---: | --- | --- | ---: | --- | --- | --- | --- |
| 7262 | OM-1 Mark II normal (39z) | 5220x3912 | 8.078 | 1.1841 / 1.1304 (+4.75%) | 1.1987 / 1.1317 (+5.92%) | 1.1939 / 1.1301 (+5.65%) | +0.1840 / +0.2090 / +0.1467 |
| 7263 | OM-1 Mark II High Res (39z) | 8180x6132 | 7.191 | 1.1157 / 1.0062 (+10.88%) | 1.1214 / 1.0051 (+11.57%) | 1.1334 / 1.0035 (+12.94%) | +0.2718 / +0.2339 / +0.2293 |
| 7265 | OM-1 Mark II High Res (39z) | 10400x7792 | 6.980 | 1.0933 / 0.9788 (+11.70%) | 1.0939 / 0.9785 (+11.79%) | 1.1030 / 0.9771 (+12.89%) | +0.2669 / +0.2335 / +0.2328 |
| 7267 | OM-1 Mark II High Res (47z) | 10386x7792 | 8.450 | 1.2208 / 1.1939 (+2.25%) | 1.2213 / 1.1944 (+2.25%) | 1.2313 / 1.1967 (+2.89%) | +0.0957 / +0.1219 / +0.0957 |
| 7269 | OM-1 Mark II High Res (47z) | 8172x6132 | 8.794 | 1.2422 / 1.2336 (+0.70%) | 1.2472 / 1.2347 (+1.01%) | 1.2634 / 1.2391 (+1.96%) | +0.0916 / +0.1479 / +0.0877 |
| 7796 | OM-3 normal (39z) | 5220x3912 | 7.764 | 1.1032 / 1.0965 (+0.61%) | 1.1014 / 1.0961 (+0.48%) | 1.1024 / 1.0950 (+0.68%) | +0.0463 / +0.0180 / +0.0191 |
| 7797 | OM-3 High Res (39z) | 8180x6132 | 6.993 | 1.0372 / 0.9946 (+4.28%) | 1.0361 / 0.9947 (+4.16%) | 1.0325 / 0.9953 (+3.74%) | +0.0772 / +0.0565 / +0.0669 |
| 7799 | OM-3 High Res (39z) | 10400x7792 | 6.760 | 1.0159 / 0.9663 (+5.13%) | 1.0161 / 0.9661 (+5.18%) | 1.0131 / 0.9661 (+4.86%) | +0.0635 / +0.0578 / +0.0855 |
| 7801 | OM-3 High Res (47z) | 10386x7792 | 8.208 | 1.1678 / 1.1621 (+0.49%) | 1.1682 / 1.1627 (+0.47%) | 1.1673 / 1.1622 (+0.44%) | +0.0287 / +0.0160 / +0.0182 |
| 7803 | OM-3 High Res (47z) | 8172x6132 | 8.446 | 1.1823 / 1.1867 (-0.37%) | 1.1824 / 1.1863 (-0.33%) | 1.1787 / 1.1851 (-0.54%) | +0.0305 / +0.0271 / +0.0125 |

### Six OM-1-family extension files (18/18 conditions)

| id | Body / class | Payload | bpp | 375k real / null (excess) | 1.5M real / null (excess) | 6M real / null (excess) | 6M min(q,8) lag 1 / 2 / 3 |
| ---: | --- | --- | ---: | --- | --- | --- | --- |
| 7264 | OM-1 Mark II ORI (39z) | 5220x3912 | 8.107 | 1.1842 / 1.1331 (+4.51%) | 1.2000 / 1.1348 (+5.75%) | 1.1956 / 1.1336 (+5.47%) | +0.1798 / +0.2092 / +0.1438 |
| 7266 | OM-1 Mark II ORI (39z) | 5220x3912 | 8.145 | 1.1761 / 1.1366 (+3.48%) | 1.1910 / 1.1387 (+4.59%) | 1.1900 / 1.1377 (+4.60%) | +0.1629 / +0.2022 / +0.1320 |
| 7798 | OM-3 ORI (39z) | 5220x3912 | 7.944 | 1.1205 / 1.1195 (+0.09%) | 1.1183 / 1.1185 (-0.02%) | 1.1192 / 1.1177 (+0.13%) | +0.0399 / +0.0171 / +0.0121 |
| 7800 | OM-3 ORI (39z) | 5220x3912 | 7.849 | 1.1096 / 1.1068 (+0.25%) | 1.1082 / 1.1062 (+0.18%) | 1.1099 / 1.1056 (+0.39%) | +0.0431 / +0.0177 / +0.0156 |
| 5284 | OM-1 High Res (39z) | 8180x6132 | 6.947 | 1.0543 / 0.9856 (+6.97%) | 1.0537 / 0.9856 (+6.91%) | 1.0467 / 0.9868 (+6.07%) | +0.1308 / +0.1065 / +0.1299 |
| 5285 | OM-1 High Res (39z) | 10400x7792 | 6.283 | 0.9819 / 0.8923 (+10.04%) | 0.9845 / 0.8918 (+10.39%) | 0.9872 / 0.8916 (+10.72%) | +0.1565 / +0.1579 / +0.2085 |

All 1.5M values match the previously published `1500000`-token findings identically on every overlapping file.

## Reproduce

Run from the repository root with `tools/orf_tokens.py` at commit `2744ab6` (or HEAD `c935ca5`), passing verified CC0 files matched by SHA-256 against `samples/manifest.csv`:

```sh
python -I -B tools/test_orf_tokens.py
for N in 375000 1500000 6000000; do
  python -I -B tools/orf_tokens.py --max-tokens "$N" \
    FILE5284 FILE5285 \
    FILE7262 FILE7263 FILE7264 FILE7265 FILE7266 FILE7267 FILE7269 \
    FILE7796 FILE7797 FILE7798 FILE7799 FILE7800 FILE7801 FILE7803
done
```

For each file and token limit, read `payload`, `bpp`, `tokens parsed`, `real`, `Bernoulli null` and `correlation of min(q,8)` from stdout, and compute `100 * (real / null - 1)` from the printed `real` and `Bernoulli null` estimates.
