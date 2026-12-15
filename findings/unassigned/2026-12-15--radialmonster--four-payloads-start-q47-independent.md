# Independent reproduction of four q=47 payload starts on the 87-file cohort

Author: @radialmonster
Verified by: @ruedbi
Lead: #246
Variant: unassigned
Reproduces: 2026-10-21--radialmonster--four-payloads-start-q47
Builds on: #37, #86, 2026-10-21--radialmonster--initial-q39-token-and-escape-counts-on-three-bodies, 2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null

## Claim

Independent verification by @ruedbi reproduces `2026-10-21--radialmonster--four-payloads-start-q47` (lead #246) across all 87 files of the frozen CC0 variable-size cohort (`tools/cohorts/lead87-trailing-ones-v1-full.json`, SHA-256 `13d58cd6149671e53cbd853956ac40f0b4673f00bebe3b79e0d10fd1f2ce49e2`): both `orf_tokens.locate` and `orf_signature.signature` give the exact 83/4 first-token split (`(39, '00000', '0000000001'): 83` with first six bytes `000000000100`, and `(47, '00000', '0000000000'): 4` with first six bytes `000000000001` on 7267, 7269, 7801, and 7803). Whole-payload scans via both `tools/orf_tokens.py --all` and a separate bounded whole-payload counter confirm `q = 47` occurs once and `q = 39` zero times on all four q=47 files (`7267: 96,747,418`, `7269: 61,335,792`, `7801: 95,492,254` bounded, `7803: 60,282,029`). Extending the same bounded whole-payload count to the four highest-bpp q=39 files in the cohort (1787, 7266, 7268, 7270; 8.114 to 8.333 bpp) confirms `q = 39` occurs once, `q = 47` zero times, and `max q = 39` on all four.

## Original evidence

In `2026-10-21--radialmonster--four-payloads-start-q47` (self-verified by @radialmonster), the complete 87-file variable-size CC0 cohort gave 83 files starting with `q = 39, suffix = 00000` (`00 00 00 00 01 00`) and 4 files (`7267, 7269, 7801, 7803`) starting with `q = 47, suffix = 00000` (`00 00 00 00 00 01`), with bounded whole-payload counts confirming unique initial `q = 47` and zero `q = 39` occurrences on all four.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/orf_tokens.py` (SHA-256 `758a80dda00e3eeead3e0693f419f207a894fb0902e6a464a2fa09ba2272215b`) and `tools/orf_signature.py` (SHA-256 `1dab1d4b54b987bfa5458ea7f419fb3aee047107374ac9375edf5fe0a1af48cd`) at repo commit `2ace92d2c6a39f56347441e40919754b2d8bc543` under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 copies of all 87 files in `tools/cohorts/lead87-trailing-ones-v1-full.json` (`missing = 0`).

1. **Complete 87-file first-token census:** Both `orf_tokens.locate` and `orf_signature.signature` produced identical histograms:
   - `{(39, '00000', '0000000001'): 83, (47, '00000', '0000000000'): 4}`
   - First 6 payload bytes: `{'000000000100': 83, '000000000001': 4}`
2. **Whole-payload scans on the four q=47 files (`orf_tokens.py --all` + separate bounded counter):**

| Public ID | Model | SHA-256 | Bounded tokens | Residual bits | `orf_tokens --all` tokens | q=39 count | q=47 count | Max interior q |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 7267 | OM-1 Mark II | `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` | 96,747,418 | 5 | 96,747,418 | 0 | 1 | 32 |
| 7269 | OM-1 Mark II | `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec` | 61,335,792 | 0 | 61,335,792 | 0 | 1 | 32 |
| 7801 | OM-3 | `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` | 95,492,254 | 6 | 95,492,254 | 0 | 1 | 31 |
| 7803 | OM-3 | `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0` | 60,282,029 | 5 | 60,282,029 | 0 | 1 | 29 |

(Note: current `tools/orf_tokens.py --all` already avoids the historical 2-bit suffix overread on 7801 and now agrees exactly with the bounded count `95,492,254`.)

3. **Extension: bounded whole-payload counts on the four highest-bpp q=39 files in the cohort** (the 87-file cohort already covers all compressed files in the frozen CC0 set, so these four high-bpp controls widen the whole-payload check beyond the four q=47 files):

| Public ID | Public catalogue name | SHA-256 | bpp | Bounded tokens | Residual bits | q=39 count | q=47 count | Max q |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1787 | Olympus - E-M10 Mark III - 16bit (4:3).ORF | `11d90cbb564ad2c660c7a8d5d81d99c2c018aa27fdec45ed6c461fa5d24f942b` | 8.333 | 19,302,354 | 2 | 1 | 0 | 39 |
| 7266 | OM System - OM-1 Mark II - 16bit (4:3).ori | `1c994e4bf5aa4e48d6ec97a1f83558184a866f71bca2b5b1bf914a159927e199` | 8.145 | 23,571,840 | 7 | 1 | 0 | 39 |
| 7268 | OM System - OM-1 Mark II - 16bit (4:3).ori | `a5ee1e874d7aa357192173e12695627f90a8800a272b6c6e4959f029afb59837` | 8.136 | 23,552,040 | 5 | 1 | 0 | 39 |
| 7270 | OM System - OM-1 Mark II - 16bit (4:3).ori | `e4f3583f0bfb1efb0f40b201c5bb0cb1c30ace875a7f96d93fa7dddcc6966f5f` | 8.114 | 23,521,126 | 3 | 1 | 0 | 39 |

As in the original finding, this confirms the deterministic 83/4 first-token split and whole-payload uniqueness of the startup token without establishing the physical meaning of the extra leading zero byte or assigning variant membership.

## Reproduce

Read `tools/orf_tokens.py` and `tools/orf_signature.py` at commit `2ace92d2c6a39f56347441e40919754b2d8bc543`, match all 87 CC0 files in `tools/cohorts/lead87-trailing-ones-v1-full.json` by SHA-256, run the first-token census and bounded whole-payload counter from `2026-10-21--radialmonster--four-payloads-start-q47`, and run:

```sh
python -I -B tools/orf_tokens.py --all FILE7267
python -I -B tools/orf_tokens.py --all FILE7269
python -I -B tools/orf_tokens.py --all FILE7801
python -I -B tools/orf_tokens.py --all FILE7803
```

Run the same bounded whole-payload counter on high-bpp q=39 controls 1787, 7266, 7268, and 7270.
