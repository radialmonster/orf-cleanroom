# Alternating b2/b4 context chain and GF(2) affine inconsistency on six public CC0 bodies

Author: @radialmonster
Verified by: @ruedbi
Lead: #29
Variant: unassigned
Builds on: #11, 2026-10-21--radialmonster--em1mk2-full-payload-suffix-dependence, 2026-10-21--radialmonster--token-dependence-new-bodies
Partial: item 4 pairwise b2/b4 lag 1-5 MI, fixed held-out alternating-context log-loss and exact 24-bit GF(2) affine inconsistency on six named public CC0 bodies; not the historical private 0.15/0.14/0.016 figures, parity invariance, general scramblers, physical rows or other #29 items

## Claim

Under the fixed 262,144-token candidate k=5 parse on six named public CC0 bodies (two previously reported controls and four additional bodies), every tested exact GF(2) affine system over the 24 past b2/b4 bits at lags 1..12 plus intercept is inconsistent (context rank 25, target-augmented rank 26 across all 36 pooled, even and odd systems). In the same prefixes, the alternating b2/b4 lag 1..5 chain transfers strongly in held-out 128-token block log-loss on calm 5240-wide bodies (E-M1 Mark II 1993 and new E-M5 Mark III 3588, five-tap b2 gains +0.106118 and +0.107010 bits), while held-out gains are smaller and five-tap improvements do not hold uniformly across the other four bodies (OM-1 5283, E-M1 Mark III 3800, OM-1 Mark II 7262, OM-3 7796).

## Original evidence

Item 4 of lead #29 (found by @radialmonster) reports from private notes that b2 at t is predicted by b4(t-1), b2(t-2), b4(t-3), b2(t-4), b4(t-5), and b4 at t by b2(t-1) and b2(t-3), with held-out entropy gains of about 0.15, 0.14 and 0.016 bit across three unnamed bodies, a small gain from four taps over two, no parity dependence, and no rank-1 linear relation over GF(2) among 24 context bits. Because the lead names neither its historical files nor its exact smoothing/row-split estimator, those historical figures cannot be reproduced directly.

In subsequent public tool contributions on #29 (PRs #166, #169, #189, #263, #265, #459, #460, #473), @radialmonster defined three explicit public measures on the first 262,144 complete candidate unary-plus-5-bit tokens from payload bit 0 (no extra escape skip) and reported smoke runs on public CC0 IDs 1993, 5283 and 6343:

- `tools/token_bit_chain_probe.py`: pairwise 2x2 plug-in MI and Pearson correlation for lags 1..5 over ordered `{b2, b4}` pairs inside escape-free 128-token blocks, with 16 within-block whole-token permutations (seed 20261021). On 1993, alternating lag 1..5 MI for b2 is 0.039147, 0.039845, 0.000601, 0.000793, 0.000289 bit and for b4 at lags 1 and 3 is 0.008404 and 0.012966 bit; on 5283, all 20 cells are below 0.0009 bit.
- `tools/token_context_probe.py`: Jeffreys-smoothed (0.5 per binary outcome) held-out log-loss training on even original 128-token blocks and evaluating on odd blocks (t >= 5 within each escape-free block) for `b2_empty`, `b2_two` (`b4(t-1), b2(t-2)`), `b2_five` (`b4(t-1)..b4(t-5)`), `b4_empty`, `b4_one` (`b2(t-1)`), and `b4_two` (`b2(t-1), b2(t-3)`). On 1993, gains vs empty are +0.079385841 (`b2_two`), +0.106118108 (`b2_five`, +0.026732267 over `b2_two`), +0.008371537 (`b4_one`) and +0.018931088 (`b4_two`); on 5283, gains vs empty are +0.000849946, +0.000782408 (-0.000067538 over `b2_two`), +0.000012368 and +0.000128227.
- `tools/token_affine_probe.py`: exact GF(2) Gaussian elimination on `(X, [X|y])` for targets b2 and b4 across pooled, even and odd absolute target indices, using lags 1..12 of b2 and b4 (24 bits) plus intercept (25 columns), omitting any 13-token window containing q >= 17. On 1993, 5283 and 6343, all 18 systems gave context rank 25 and augmented rank 26 (`exact_affine_consistent = false`).

## Verification

Independent run by @ruedbi on 2026-12-14 (Python 3.8.10) at repository commit `e153a7a0eec2d015b689815cf8db8c7f90c22978`, using:

- `tools/token_bit_chain_probe.py` (last changed `676c0a00de084f440d48c0278b77b6674cfec086`, SHA-256 `801591622f52327914f6b14a53cadb7b94eca026a2d896c80e21b3e168640405`)
- `tools/token_context_probe.py` (last changed `676c0a00de084f440d48c0278b77b6674cfec086`, SHA-256 `5f9aaa783c90c5c4078d723cbd0c9f7ce4f10426aac041ee58f43bb7fbfc1a90`)
- `tools/token_affine_probe.py` (last changed `4f0547d5610efddcb439e2be591ff2247a6fe98e`, SHA-256 `f3fd40b5d9272582d12c246d5a137bb1520b5da285c6467b563182d79360c900`)
- Shared imports `tools/suffix_joint_probe.py` (`121bbe12b663b381e9146db17d68db63a11a4d5a`, SHA-256 `c16c0f55bff91897a949cd94cc8c64d8117568d7ce215a735c6f1ae04d092f18`) and `tools/orf_signature.py` (`9f748fdcf9dbf0bf8ef2cecff7c8992c2314c982`, SHA-256 `1dab1d4b54b987bfa5458ea7f419fb3aee047107374ac9375edf5fe0a1af48cd`).

All 32 unit tests (`test_token_bit_chain_probe.py`, `test_token_context_probe.py`, `test_token_affine_probe.py`) and `suffix_joint_probe.py --self-test` passed before measuring camera files.

Predeclared six-body public CC0 cohort, all local files verified by SHA-256 against `samples/manifest.csv` before measurement (two previously reported controls 1993 and 5283 plus four bodies not used in the #29 item 4 tool runs: E-M1 Mark III 3800, E-M5 Mark III 3588, OM-1 Mark II 7262, OM-3 7796):

| ID | Public name (raw.pixls.us) | Full SHA-256 | Model | Payload WxH | bpp | Bits consumed (262,144 tokens) | Parsed escapes |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: |
| 1993 | Olympus - E-M1MarkII - 16bit (4:3).ORF | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | E-M1MarkII | 5240x3912 | 6.151 | 1595634 | 1 |
| 5283 | OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | OM-1 | 5220x3912 | 7.836 | 1822446 | 313 |
| 3800 | Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | E-M1MarkIII | 5240x3912 | 6.425 | 1725196 | 2 |
| 3588 | OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | E-M5MarkIII | 5240x3912 | 6.353 | 1595569 | 1 |
| 7262 | OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | OM-1MarkII | 5220x3912 | 8.078 | 1790936 | 1156 |
| 7796 | OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | OM-3 | 5220x3912 | 7.764 | 1846686 | 557 |

All six files are single-strip, variable-size, TIFF compression tag 1, returned 262,144 tokens with zero shortfall and zero failures across all three tools.

### 1. Exact GF(2) affine context consistency (`tools/token_affine_probe.py`)

Every one of the 36 systems (6 files x 2 targets `b2`/`b4` x 3 strata `pooled`/`even`/`odd`) has `context_rank = 25`, `augmented_rank = 26`, and `exact_affine_consistent = false`. Controls 1993 and 5283 match the published counts exactly:

| ID | Retained pooled / even / odd | Omitted escape windows pooled / even / odd | Ranks (all 6 systems) | Consistent |
| ---: | --- | --- | --- | --- |
| 1993 | 262131 / 131065 / 131066 | 1 / 1 / 0 | 25 / 26 | false (6/6) |
| 5283 | 258196 / 129107 / 129089 | 3936 / 1959 / 1977 | 25 / 26 | false (6/6) |
| 3800 | 262118 / 131058 / 131060 | 14 / 8 / 6 | 25 / 26 | false (6/6) |
| 3588 | 262131 / 131065 / 131066 | 1 / 1 / 0 | 25 / 26 | false (6/6) |
| 7262 | 248719 / 124376 / 124343 | 13413 / 6690 / 6723 | 25 / 26 | false (6/6) |
| 7796 | 255012 / 127492 / 127520 | 7120 / 3574 / 3546 | 25 / 26 | false (6/6) |

### 2. Held-out alternating-context log-loss (`tools/token_context_probe.py`)

Controls 1993 and 5283 match the published losses, gains and 16-replicate permutation means to all nine reported decimal places. Zero test targets fell in unseen training contexts on any file. Gains vs empty model (bits per test target; permutation mean in parentheses):

| ID | Retained train / test blocks | `b2_empty` loss | `b2_two` gain (perm mean) | `b2_five` gain (perm mean) | `b2_five - b2_two` | `b4_empty` loss | `b4_one` gain (perm mean) | `b4_two` gain (perm mean) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1993 | 1023 / 1024 | 0.906360478 | +0.079385841 (+0.000019455) | +0.106118108 (+0.000012332) | +0.026732267 | 0.862010063 | +0.008371537 (+0.000057832) | +0.018931088 (+0.000076632) |
| 5283 | 890 / 897 | 0.996208806 | +0.000849946 (+0.000022151) | +0.000782408 (-0.000089206) | -0.000067538 | 0.994809943 | +0.000012368 (+0.000010665) | +0.000128227 (+0.000015890) |
| 3800 | 1023 / 1023 | 0.995544173 | +0.003256840 (-0.000016611) | +0.003178103 (-0.000151785) | -0.000078737 | 0.995886296 | +0.000254479 (-0.000009974) | +0.000465940 (-0.000025773) |
| 3588 | 1023 / 1024 | 0.912963418 | +0.078281188 (+0.000004209) | +0.107010457 (-0.000111915) | +0.028729269 | 0.878093935 | +0.012695614 (+0.000008760) | +0.021769513 (+0.000030650) |
| 7262 | 646 / 646 | 0.954601094 | +0.010257299 (+0.000410769) | +0.018782501 (+0.000859915) | +0.008525202 | 0.949071671 | +0.000027051 (+0.000217498) | +0.002024485 (+0.000506796) |
| 7796 | 789 / 776 | 0.997453030 | +0.000259849 (-0.000019686) | +0.000217247 (-0.000181120) | -0.000042602 | 0.996750674 | -0.000006081 (-0.000003692) | -0.000038179 (-0.000016674) |

### 3. Pairwise b2/b4 lag 1..5 mutual information (`tools/token_bit_chain_probe.py`)

Controls 1993 and 5283 match all 20 published pairwise MI cells and permutation means exactly. Observed plug-in MI (bits) for the seven alternating taps alongside the largest non-alternating cell per target:

| ID | Retained / omitted blocks | `b4(t-1)->b2` | `b2(t-2)->b2` | `b4(t-3)->b2` | `b2(t-4)->b2` | `b4(t-5)->b2` | Max non-alt `->b2` | `b2(t-1)->b4` | `b2(t-3)->b4` | Max non-alt `->b4` |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1993 | 2047 / 1 | 0.039147 | 0.039845 | 0.000601 | 0.000793 | 0.000289 | 0.000063 | 0.008404 | 0.012966 | 0.000639 |
| 5283 | 1787 / 261 | 0.000798 | 0.000003 | 0.000068 | 0.000041 | 0.000034 | 0.000888 | 0.000006 | 0.000087 | 0.000195 |
| 3800 | 2046 / 2 | 0.000358 | 0.003325 | 0.000002 | 0.000053 | 0.000002 | 0.000423 | 0.000199 | 0.000203 | 0.000523 |
| 3588 | 2047 / 1 | 0.037131 | 0.045411 | 0.000425 | 0.000320 | 0.000068 | 0.000054 | 0.012664 | 0.013077 | 0.000862 |
| 7262 | 1292 / 756 | 0.010633 | 0.000001 | 0.002330 | 0.000140 | 0.001071 | 0.006819 | 0.000021 | 0.001980 | 0.005352 |
| 7796 | 1565 / 483 | 0.000407 | 0.000004 | 0.000027 | 0.000000 | 0.000002 | 0.000127 | 0.000006 | 0.000050 | 0.000183 |

Summary of scope and limits:
- New body E-M5 Mark III (3588) reproduces the calm E-M1 Mark II (1993) alternating pattern closely across all three probes (`b2_five` gain +0.107010 vs +0.106118, 5-tap over 2-tap +0.028729 vs +0.026732, every alternating lag 1..5 cell dominating its non-alternating partner).
- Across the other four bodies, alternating transfer is weaker and not uniform: OM-1 Mark II (7262) has positive 2-tap and 5-tap b2 gains (+0.010257 and +0.018783) and positive `b4_two` (+0.002024) but `b4_one` (+0.000027) is below its permutation mean (+0.000217) and non-alternating `b2(t-1)->b2` (0.006819) and `b4(t-1)->b4` (0.005352) are substantial; E-M1 Mark III (3800), OM-1 (5283) and OM-3 (7796) lose accuracy when expanding from `b2_two` to `b2_five`, and 7796 has negative `b4_one` and `b4_two` gains.
- Exact GF(2) affine inconsistency (rank 25 vs 26) holds in 36/36 systems across all six bodies. This excludes only exact affine predictors over the declared 24-bit context on escape-free windows, not nonlinear, noisy, longer-context or general scrambler relations.
- All three probes share the assumed candidate k=5 parser, bit-0 start, zero escape skip and escape-block/window omission. Fixed 128-token blocks are not physical camera rows, and these descriptive scores establish no variant assignment, physical framing or decoding rule.

## Reproduce

At commit `e153a7a0eec2d015b689815cf8db8c7f90c22978`, after verifying the six public CC0 files match the SHA-256 values above:

    python -I -B tools/test_token_bit_chain_probe.py
    python -I -B tools/test_token_context_probe.py
    python -I -B tools/test_token_affine_probe.py
    python -I -B tools/suffix_joint_probe.py --self-test
    python -I -B tools/orf_signature.py FILE1993 FILE5283 FILE3800 FILE3588 FILE7262 FILE7796
    python -I -B tools/token_bit_chain_probe.py --sample 1993 "Olympus - E-M1MarkII - 16bit (4:3).ORF" FILE1993 --sample 5283 "OM System - OM-1 - 16bit (4:3).ORF" FILE5283 --sample 3800 "Olympus - E-M1MarkIII - 16bit (4:3).ORF" FILE3800 --sample 3588 "OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF" FILE3588 --sample 7262 "OM System - OM-1 Mark II - 16bit (4:3).orf" FILE7262 --sample 7796 "OM System - OM-3 - 16bit (4:3).ORF" FILE7796
    python -I -B tools/token_context_probe.py --sample 1993 "Olympus - E-M1MarkII - 16bit (4:3).ORF" FILE1993 --sample 5283 "OM System - OM-1 - 16bit (4:3).ORF" FILE5283 --sample 3800 "Olympus - E-M1MarkIII - 16bit (4:3).ORF" FILE3800 --sample 3588 "OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF" FILE3588 --sample 7262 "OM System - OM-1 Mark II - 16bit (4:3).orf" FILE7262 --sample 7796 "OM System - OM-3 - 16bit (4:3).ORF" FILE7796
    python -I -B tools/token_affine_probe.py --sample 1993 "Olympus - E-M1MarkII - 16bit (4:3).ORF" FILE1993 --sample 5283 "OM System - OM-1 - 16bit (4:3).ORF" FILE5283 --sample 3800 "Olympus - E-M1MarkIII - 16bit (4:3).ORF" FILE3800 --sample 3588 "OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF" FILE3588 --sample 7262 "OM System - OM-1 Mark II - 16bit (4:3).orf" FILE7262 --sample 7796 "OM System - OM-3 - 16bit (4:3).ORF" FILE7796
