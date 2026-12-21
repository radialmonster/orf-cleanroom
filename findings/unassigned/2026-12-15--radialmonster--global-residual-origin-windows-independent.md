# Independent reproduction of global integer residual-origin sensitivity

Author: @radialmonster
Verified by: @ruedbi
Lead: #788
Variant: unassigned
Reproduces: 2026-11-17--radialmonster--global-residual-origin-windows
Builds on: #32, #777

## Claim

Independent verification by @ruedbi reproduces `2026-11-17--radialmonster--global-residual-origin-windows` (lead #788) identically across all 1,536 completed cells on 1993, 1995, and 6344 plus all 512 escape-undefined cells on 5283: under the fixed free-anchor second-order model, the original four-file cohort leaves `POSSIBLE = {3}` only for `B16 signed_digit d2` and empty `POSSIBLE` sets for all seven other mapping/stride/bit-depth families. Extending the identical tool to four additional public CC0 bodies shows that E-M5 Mark III 3588 (zero escapes in all four windows) rejects `B16 signed_digit d2` at `c = 3` in every single window (`[3, 2], [3, 2], [2, 3], [3, 2]`), leaving an empty joint `POSSIBLE` set across all eight families when 3588 is included; E-M1 Mark III 3800 retains `c = 3` (`[1, 2], [2, 2], [2, 2], [2, 2]`), while OM-1 Mark II 7262 and OM-3 7796 are escape-undefined in all four windows.

## Original evidence

In `2026-11-17--radialmonster--global-residual-origin-windows` (self-verified by @radialmonster), `tools/free_anchor_origin.py` and `tools/free_anchor_origin_summary.py` evaluated four 4,096-token windows starting at 262,144, 524,288, 1,048,576, and 1,572,864 across `B in {16, 12}`, `mapping in {signed_digit, signed_low3}`, `stride in {1, 2}`, and `c in -8..15` (`signed_digit`) or `-4..3` (`signed_low3`) on discovery files 1993 and 5283 and post-lead files 1995 and 6344.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/free_anchor_origin.py` (SHA-256 `8d24811a32c8a6326d0c906fc85c5886ea15502d81c39efe093ee9f5b59e4676`) and `tools/free_anchor_origin_summary.py` (SHA-256 `2f42e67392739ee4e0f5bb8356ab86a69cc99372879d61320b5f8df7d946dcd3`) at repo commit `d3ac1af` under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

1. **Exact original-cohort reproduction:** Every single one of the 1,536 published lane segment-count cells across 1993, 1995, and 6344 matched the original finding table with 0 mismatches, and 5283 reproduced all 512 escape-undefined cells with exact per-window escape counts `[4, 5, 9, 4]`. Running `tools/free_anchor_origin_summary.py --stage verification` reproduced `discovery` and `combined_restricted` identically: `possible = [3]`, `complete_pass = [3]`, `conclusion = not_rejected` for `B16 signed_digit d2`, and `possible = []`, `complete_pass = []`, `conclusion = rejected` for all seven other families.
2. **New-body extensions (four additional bodies):**

| Stage | Public ID | Model / geometry | SHA-256 | Escape counts (4 windows) | B16 `signed_digit` d2 `c=3` segments | Single-file non-empty POSSIBLE families |
|---|---:|---|---|---|---:|---|
| original | 1993 | E-M1MarkII 5240x3912 | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | [0, 0, 0, 0] | `[2,1], [2,1], [2,2], [2,2]` (4/4 pass) | `B16 signed_digit d2: [3]` |
| original | 5283 | OM-1 5220x3912 | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | [4, 5, 9, 4] | escape-undefined (4/4) | undefined |
| original | 1995 | E-M1MarkII 5240x3912 | `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f` | [0, 0, 0, 0] | `[1,1], [2,2], [1,1], [2,2]` (4/4 pass) | `B16 signed_digit d2: [3]` (plus `signed_low3 d2: [0]`) |
| original | 6344 | OM-5 8200x6132 | `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512` | [0, 0, 0, 0] | `[2,2], [1,2], [2,2], [1,2]` (4/4 pass) | `B16 signed_digit d2: [3]` (plus `signed_low3 d2: [0]`) |
| extension | 3588 | E-M5MarkIII 5240x3912 | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | [0, 0, 0, 0] | `[3,2], [3,2], [2,3], [3,2]` (0/4 pass) | `B16 signed_low3 d2: [0]` only |
| extension | 3800 | E-M1MarkIII 5240x3912 | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | [0, 0, 0, 0] | `[1,2], [2,2], [2,2], [2,2]` (4/4 pass) | `B16 signed_digit d2: [3]`, `B16 signed_low3 d2: [0]` |
| extension | 7262 | OM-1 Mark II 5220x3912 | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | [14, 15, 9, 16] | escape-undefined (4/4) | undefined |
| extension | 7796 | OM-3 5220x3912 | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | [13, 7, 10, 4] | escape-undefined (4/4) | undefined |

Public names of the four extension CC0 files (all verified in `samples/manifest.csv`):
- 3588: `Olympus - E-M5MarkIII - 16bit (4:3).ORF`
- 3800: `Olympus - E-M1MarkIII - 16bit (4:3).ORF`
- 7262: `OM System - OM-1 Mark II - 16bit (4:3).orf`
- 7796: `OM System - OM-3 - 16bit (4:3).ORF`

Because `B16 signed_low3 d2` at `c = 0` was already eliminated by discovery file 1993 (`[3, 3]` at start 524,288) and `B16 signed_digit d2` at `c = 3` is eliminated by all four escape-free windows of E-M5 Mark III 3588, no global integer origin survives across all eight declared families in the expanded cohort. This remains a test of the declared free-anchor candidate model only; non-integer/scaled mappings, other budgets, and physical framing remain open.

## Reproduce

Read `tools/free_anchor_origin.py` and `tools/free_anchor_origin_summary.py` at commit `d3ac1af`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/free_anchor_origin.py --sample ID PUBLIC_NAME FILE > REPORT_ID.json
python -I -B tools/free_anchor_origin_summary.py --stage verification --discovery REPORT_1993.json --discovery REPORT_5283.json --postlead REPORT_1993.json --postlead REPORT_5283.json --postlead REPORT_1995.json --postlead REPORT_6344.json
```

Run `tools/free_anchor_origin.py` with the same command on 3588, 3800, 7262, and 7796 for the four new-body extensions.
