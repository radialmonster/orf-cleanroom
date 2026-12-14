# Literal Figure 8 parsing stops before one row under both sign rules and marker-end origins

Author: @radialmonster
Verified by: @ruedbi
Lead: #196
Variant: unassigned
Builds on: 2026-10-21--radialmonster--figure8-negative-highres-e-m1-mark-ii, 2026-10-27--radialmonster--figure8-normal-count-reproduction, 2026-12-11--radialmonster--figure8-literal-stop-em1iii
Partial: literal 12-code Figure 8 stop counts and first invalid bit positions under both extend and separate sign rules at bit origin 45 and exact marker-end origins (40 or 48) across eight public CC0 files spanning 39-zero and 47-zero payloads; not general patent syntax or other candidate decoders

## Claim

Under the literal 12-code JP4869149B2 Figure 8 tables (`tools/huffman_figure8_probe.py`, 156 nominal rows), every one of 64 trials across eight public CC0 files (four 39-leading-zero payloads and all four public 47-leading-zero payloads), both tables (Table 1 and Table 2), both implemented sign rules (`extend` and `separate`), and both bit origins (historical bit 45 and exact literal marker-end bit 40 or 48) stops at the unused 9-bit code `111111111` (`invalid=1`) before completing a single candidate row (65 to 3,484 values). Shifting the start origin from bit 45 to the measured end of the initial zero-plus-one marker preserves the exact first invalid bit position (`endbit`) in all 32 matched `(file, table, sign)` pairs. In all 64 corresponding ad hoc category-5 completion controls, the parse reaches the full 156-row value cap with `invalid=0`, roughly uniform `row_mod8` distributions and mixed-sign preview correlations.

## Original evidence

Lead #196 (found by @radialmonster) transcribes the authoritative 12-row JP4869149B2 Figure 8 table (Kraft sum 0.998047, unused code `111111111`, 0 JP length mismatches vs 6 US8218885B2 printed length mismatches) and tests literal parsing with `tools/huffman_figure8_probe.py` at start bit 45 with `--sign extend`. Earlier verified findings covered only `--start 45 --sign extend`.

On 2026-12-11, @radialmonster published follow-up runs on #196 using unchanged `tools/huffman_figure8_probe.py --rows 156` across both `--sign extend` and `--sign separate` and both origins (`45` and literal marker-end `40` or `48`):
- Comment 35 (`7267`, 47 leading zeros, `--sign extend`): Table 1 produced 125 values at both origins 45 and 48 (first invalid code starting at bit 749, `endbit=758`); Table 2 produced 271 values at 45 and 270 at 48 (starting at bit 3184, `endbit=3193`).
- Comment 37 (`7801`, 47 leading zeros, `--sign extend`): Table 1 kept 332 values at both 45 and 48 (starting at bit 1953, `endbit=1962`); Table 2 kept 741 at 45 and 740 at 48 (starting at bit 8651, `endbit=8660`).
- Comment 39 (`1993`, `1995`, `7267`, `7801`; 32 literal trials across both tables, both sign rules and both origins): all 32 stopped at `111111111` before one candidate row with 107 to 3,484 values, every matched pair preserved the first invalid bit position, and all 32 ad hoc category-5 completion controls reached the 156-row cap.

## Verification

Independent run by @ruedbi on 2026-12-14 (Python 3.8.10) at repository commit `777935c7d6ecef707afb73ea740ad6690aadeabc`, using:

- `tools/huffman_figure8_probe.py` (last changed `e38cf378378d11d488835bf87ea5b49eb68950cb`, SHA-256 `a5a14058841f00af5adce50ed65b37e9bbdb454bc3ed85fd296f2fd334f0487c`)
- Shared imports `tools/orf_tokens.py` (`2744ab63601d66855452858eb64d642fdb5db66d`, SHA-256 `758a80dda00e3eeead3e0693f419f207a894fb0902e6a464a2fa09ba2272215b`) and `tools/jpeg_dc.py` (`3d70fa80aeb3f2b337e12df96663c2dae8574bef`, SHA-256 `d191b55d44b430ce32db525f4adc3b20fe27c9e6b9a8913e8f42d3fee9f2de75`)
- Container signatures checked with `tools/orf_signature.py` (`9f748fdcf9dbf0bf8ef2cecff7c8992c2314c982`, SHA-256 `1dab1d4b54b987bfa5458ea7f419fb3aee047107374ac9375edf5fe0a1af48cd`).

`python -I -B tools/huffman_figure8_probe.py --self-test` passed (8/8 unit tests + built-in prefix/Kraft/sequence self-test) before measuring camera files.

Predeclared eight-file public CC0 cohort combining the four files of comment 39 (`1993`, `1995`, `7267`, `7801`) with four extension files (`3588` E-M5 Mark III and `5283` OM-1 in the 39-zero group; `7269` OM-1 Mark II and `7803` OM-3 completing all four public 47-zero payloads). Every input matched its CC0 SHA-256 in `samples/manifest.csv` (`7267`, `7269`, `7801` and `7803` were freshly downloaded via `tools/pixls_samples.py download` with CC0 verification), and each file's literal leading zero count was confirmed directly from `orf_tokens.locate`:

| ID | Public name (raw.pixls.us) | Full SHA-256 | Model | Payload WxH | bpp | Leading zeros / marker end bit | 156-row cap |
| ---: | --- | --- | --- | --- | ---: | --- | ---: |
| 1993 | Olympus - E-M1MarkII - 16bit (4:3).ORF | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | E-M1MarkII | 5240x3912 | 6.151 | 39 / 40 | 817440 |
| 1995 | Olympus - E-M1MarkII - 16bit (4:3).ORI | `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f` | E-M1MarkII | 5240x3912 | 6.154 | 39 / 40 | 817440 |
| 3588 | OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | E-M5MarkIII | 5240x3912 | 6.353 | 39 / 40 | 817440 |
| 5283 | OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | OM-1 | 5220x3912 | 7.836 | 39 / 40 | 814320 |
| 7267 | OM System - OM-1 Mark II - 16bit (4:3).orf | `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` | OM-1MarkII | 10386x7792 | 8.450 | 47 / 48 | 1620216 |
| 7269 | OM System - OM-1 Mark II - 16bit (4:3).orf | `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec` | OM-1MarkII | 8172x6132 | 8.794 | 47 / 48 | 1274832 |
| 7801 | OM System - OM-3 - 16bit (4:3).ORF | `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` | OM-3 | 10386x7792 | 8.208 | 47 / 48 | 1620216 |
| 7803 | OM System - OM-3 - 16bit (4:3).ORF | `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0` | OM-3 | 8172x6132 | 8.446 | 47 / 48 | 1274832 |

All eight files are variable-size, TIFF compression tag 1, and printed `jp_lengths: kraft=0.998047 mismatched_codes=0` and `us_printed_lengths: kraft=0.936523 mismatched_codes=6`. Every literal trial below stopped with `invalid=1` at the unused `111111111` code (`endbit` is the cursor position immediately after reading that 9-bit code, so the unused code starts at `endbit - 9`).

### Literal 12-code stops on 39-zero files (`--start 45` vs `--start 40`)

| ID | Sign rule | Table 1 values (45 / 40) | Table 1 `endbit` (45 / 40) | Table 2 values (45 / 40) | Table 2 `endbit` (45 / 40) | Completed ctrl `r` T1 / T2 (45) | Completed ctrl `r` T1 / T2 (40) |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 1993 | extend | 3483 / 3484 | 20078 / 20078 | 2484 / 2484 | 28892 / 28892 | -0.12956 / -0.16255 | -0.12952 / -0.16255 |
| 1993 | separate | 2693 / 2694 | 17681 / 17681 | 1632 / 1632 | 20489 / 20489 | +0.13369 / +0.10786 | +0.13374 / +0.10786 |
| 1995 | extend | 470 / 471 | 2797 / 2797 | 236 / 237 | 2798 / 2798 | +0.07010 / -0.02927 | +0.07009 / -0.02922 |
| 1995 | separate | 411 / 411 | 2798 / 2798 | 218 / 219 | 2799 / 2799 | -0.16451 / -0.08024 | -0.16451 / -0.08024 |
| 3588 | extend | 3225 / 3226 | 18225 / 18225 | 1559 / 1559 | 18226 / 18226 | +0.14610 / -0.01049 | +0.14617 / -0.01055 |
| 3588 | separate | 2737 / 2736 | 18225 / 18225 | 3320 / 3321 | 41686 / 41686 | -0.09497 / -0.18168 | -0.09501 / -0.18168 |
| 5283 | extend | 1791 / 1792 | 10463 / 10463 | 726 / 727 | 8515 / 8515 | +0.17567 / +0.32552 | +0.17558 / +0.32553 |
| 5283 | separate | 95 / 96 | 687 / 687 | 3244 / 3244 | 41076 / 41076 | -0.25316 / -0.34638 | -0.25313 / -0.34638 |

### Literal 12-code stops on 47-zero files (`--start 45` vs `--start 48`)

| ID | Sign rule | Table 1 values (45 / 48) | Table 1 `endbit` (45 / 48) | Table 2 values (45 / 48) | Table 2 `endbit` (45 / 48) | Completed ctrl `r` T1 / T2 (45) | Completed ctrl `r` T1 / T2 (48) |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 7267 | extend | 125 / 125 | 758 / 758 | 271 / 270 | 3193 / 3193 | -0.32959 / -0.52666 | -0.32959 / -0.52666 |
| 7267 | separate | 107 / 107 | 758 / 758 | 2153 / 2153 | 27177 / 27177 | +0.12591 / +0.52710 | +0.12591 / +0.52710 |
| 7269 | extend | 65 / 65 | 469 / 469 | 373 / 374 | 4413 / 4413 | -0.47920 / -0.51090 | -0.47920 / -0.51089 |
| 7269 | separate | 449 / 449 | 3078 / 3078 | 479 / 479 | 6072 / 6072 | +0.35478 / +0.51297 | +0.35478 / +0.51297 |
| 7801 | extend | 332 / 332 | 1962 / 1962 | 741 / 740 | 8660 / 8660 | +0.08475 / +0.22569 | +0.08475 / +0.22567 |
| 7801 | separate | 493 / 492 | 3302 / 3302 | 1830 / 1830 | 23129 / 23129 | -0.07125 / -0.21855 | -0.07128 / -0.21855 |
| 7803 | extend | 475 / 475 | 2767 / 2767 | 265 / 264 | 3122 / 3122 | +0.15477 / +0.19690 | +0.15477 / +0.19691 |
| 7803 | separate | 453 / 452 | 3125 / 3125 | 244 / 244 | 3128 / 3128 | -0.09696 / -0.19227 | -0.09676 / -0.19227 |

Summary of checks and limits:
- Every figure reported in comments 35, 37 and 39 (`1993`, `1995`, `7267`, `7801`; 32 literal trials, 107 to 3,484 values before failure, matching `endbit` across origins) reproduces exactly, and the four extension files (`3588`, `5283`, `7269`, `7803`; 32 additional literal trials) behave identically (65 to 3,321 values before failure, 16/16 matched `endbit` pairs).
- Across all 64 literal trials, none completes even a single candidate row (minimum payload width is 5,220). All 64 ad hoc category-5 completion controls reach the 156-row cap (`814,320` to `1,620,216` values, `invalid=0`) with mixed-sign correlations; an ad hoc complete prefix code parses any bitstream and establishes no valid syntax or reconstruction.
- This tests only the two implemented category-plus-magnitude sign conventions (`extend` and `separate`) at fixed origins `45`, `40` and `48` with no row reset or alternative framing. It does not assign these files to V1 or V2 or exclude every possible interpretation of US8218885B2 / JP4869149B2.

## Reproduce

At commit `777935c7d6ecef707afb73ea740ad6690aadeabc`, after verifying all eight public CC0 files match the SHA-256 values above:

    python -I -B tools/huffman_figure8_probe.py --self-test
    python -I -B tools/orf_signature.py FILE1993 FILE1995 FILE3588 FILE5283 FILE7267 FILE7269 FILE7801 FILE7803
    python -I -B tools/huffman_figure8_probe.py FILE1993 FILE1995 FILE3588 FILE5283 --rows 156 --start 45 --sign extend
    python -I -B tools/huffman_figure8_probe.py FILE1993 FILE1995 FILE3588 FILE5283 --rows 156 --start 45 --sign separate
    python -I -B tools/huffman_figure8_probe.py FILE1993 FILE1995 FILE3588 FILE5283 --rows 156 --start 40 --sign extend
    python -I -B tools/huffman_figure8_probe.py FILE1993 FILE1995 FILE3588 FILE5283 --rows 156 --start 40 --sign separate
    python -I -B tools/huffman_figure8_probe.py FILE7267 FILE7269 FILE7801 FILE7803 --rows 156 --start 45 --sign extend
    python -I -B tools/huffman_figure8_probe.py FILE7267 FILE7269 FILE7801 FILE7803 --rows 156 --start 45 --sign separate
    python -I -B tools/huffman_figure8_probe.py FILE7267 FILE7269 FILE7801 FILE7803 --rows 156 --start 48 --sign extend
    python -I -B tools/huffman_figure8_probe.py FILE7267 FILE7269 FILE7801 FILE7803 --rows 156 --start 48 --sign separate
