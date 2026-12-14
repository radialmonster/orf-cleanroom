# Candidate W-by-H cutoff remainder versus exhaustion residual across eleven public CC0 files

Author: @radialmonster
Verified by: @ruedbi
Lead: #30
Variant: unassigned
Builds on: #951, 2026-10-21--radialmonster--token-end-and-final-run, 2026-12-05--Hrt-Htk--motif-block-independent-reproduction
Partial: full-strip comparison between the fixed W-by-H candidate-word cutoff and complete-word exhaustion under the marker-anchored capped-prefix k=5 grammar on eleven public CC0 files spanning seven bodies; not flat-frame closures, physical rows, escape semantics or other #30 negatives

## Claim

Under the same marker-anchored capped-prefix k=5 candidate grammar (leading zero bits plus 1 as literal marker, then `q < 12` zeros + 1 + 5 suffix bits, or 12 zeros + 12 arbitrary raw bits), complete candidate words exceed declared `W x H` on all 11 of 11 public CC0 normal and High Res files spanning seven bodies (by `+14,301` to `+15,701,942` words). Stopping at exactly `W x H` candidate words (`tools/motif_block_walk.py`) leaves `87,982` to `111,365,537` bits remaining in the declared strip, whereas exhausting all complete candidate words (`tools/capped_prefix_counts.py`) leaves only `0` to `6` residual bits (including `0` residual bits alongside a `988,524`-bit `W x H` remainder on E-M5 Mark III 3588). Thus a small or zero exhaustion residual does not imply that `W x H` candidate words account for the declared strip.

## Original evidence

Lead #30 (found by @radialmonster) documents framing negatives for candidate whole-stream grammars and notes that busy bodies exceed one candidate token per pixel.

On 2026-12-11 (comment 103), @radialmonster ran unchanged `tools/motif_block_walk.py` and `tools/capped_prefix_counts.py` on seven public CC0 files (`1993`, `1995`, `6343`, `8552`, `8553`, `7796`, `7801`): complete candidate counts exceeded declared `W x H` on all 7/7, the `W x H` remainder ranged from `87,982` to `100,598,799` bits, and complete-word exhaustion left `1` to `6` bits.

## Verification

Independent run by @ruedbi on 2026-12-14 (Python 3.8.10) at repository commit `852f5581d293239ced87f7e3847e6ac6a10ab513`, using:

- `tools/motif_block_walk.py` (last changed `b94f74c50d4877cbe078ba050c6aebd1ee328f14`, SHA-256 `cb28e81f6473f523a063a1209ff8def83a69d97ce2770ccc6eaa57a779e06803`)
- `tools/capped_prefix_counts.py` (last changed `b5a0b5d8a1dc209d7b487f0f87b17df82787aec4`, SHA-256 `299ebcb60007d90fd622ca81a2d5d0d49963e61f3ce0c4e2701d619d5cc55e82`)
- Shared imports `tools/strip_start_audit.py` (`1ddcccdd2926e782f6b9ac795cebb377904cb9a6`, SHA-256 `230c3c86c72a2373ce96467475279f86c6629bab36ebb005888b35d568425b9d`) and `tools/motif_interior_probe.py` (SHA-256 `b63d4eedb95a58ede84f1bf7850555e4d906c1a9bce3f14caba137c1c1ce62d5`).

All 28 unit tests (`test_motif_block_walk.py` 22 tests, `test_capped_prefix_counts.py` 6 tests) passed before measuring camera files.

Predeclared 11-file public CC0 cohort across seven bodies, combining all seven files of comment 103 (`1993`, `1995`, `6343`, `8552`, `8553`, `7796`, `7801`) with four extension files from four bodies outside that panel (`3588` E-M5 Mark III, `3800` E-M1 Mark III, `5283` OM-1, and 47-zero High Res `7267` OM-1 Mark II). Every local file matched its CC0 SHA-256 in `samples/manifest.csv` (`8552` and `8553` were freshly downloaded via `tools/pixls_samples.py download` with CC0 verification; `capped_prefix_counts.py` also enforces exact SHA-256 matching against the verified CC0 records JSON):

| ID | Public name (raw.pixls.us) | Full SHA-256 | Group / Mode | Payload bits | Marker end bit |
| ---: | --- | --- | --- | ---: | ---: |
| 1993 | Olympus - E-M1MarkII - 16bit (4:3).ORF | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | orig / normal 5240x3912 | 126081000 | 40 |
| 1995 | Olympus - E-M1MarkII - 16bit (4:3).ORI | `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f` | orig / normal 5240x3912 | 126147400 | 40 |
| 6343 | OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | orig / normal 5240x3912 | 142179896 | 40 |
| 8552 | OM System - OM-5 Mark II - 16bit (4:3).ORF | `4d79adadf1f736cdbd666bc5f750ee75235b365ecb5fa8dcbc6cd7ca461343ed` | orig / hires 8200x6132 | 314716472 | 40 |
| 8553 | OM System - OM-5 Mark II - 16bit (4:3).ORF | `6c34d583e2c98840828fa500e54e47f270f138dfc697a9a7cd084575305d3c9f` | orig / hires 10400x7792 | 503389912 | 40 |
| 7796 | OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | orig / normal 5220x3912 | 158550984 | 40 |
| 7801 | OM System - OM-3 - 16bit (4:3).ORF | `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` | orig / hires 10386x7792 | 664216088 | 48 |
| 3588 | OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | ext / normal 5240x3912 | 130236368 | 40 |
| 3800 | Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | ext / normal 5240x3912 | 131696888 | 40 |
| 5283 | OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | ext / normal 5220x3912 | 160025032 | 40 |
| 7267 | OM System - OM-1 Mark II - 16bit (4:3).orf | `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` | ext / hires 10386x7792 | 683815008 | 48 |

Both tools completed with `status=ok` and agreed identically on width, height, marker bit width and total payload bits across all 11/11 files:

| ID | Declared `W x H` | Complete candidate words | Excess over `W x H` | 24-bit guard diff | Complete escapes | `W x H` remainder (bits) | Exhaustion residual (bits) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1993 | 20498880 | 20525514 | +26634 | 3 | 18 | 163168 | 4 |
| 1995 | 20498880 | 20513181 | +14301 | 3 | 70 | 87982 | 2 |
| 6343 | 20498880 | 21417488 | +918608 | 3 | 3564 | 6180504 | 2 |
| 8552 | 50282400 | 50711545 | +429145 | 3 | 1265 | 2693053 | 3 |
| 8553 | 81036800 | 81302886 | +266086 | 3 | 5033 | 1625665 | 1 |
| 7796 | 20420640 | 23010345 | +2589705 | 2 | 46468 | 17593004 | 6 |
| 7801 | 80927712 | 95481520 | +14553808 | 2 | 129421 | 100598799 | 6 |
| 3588 | 20498880 | 20659339 | +160459 | 3 | 141 | 988524 | 0 |
| 3800 | 20498880 | 20606234 | +107354 | 3 | 13 | 707109 | 2 |
| 5283 | 20420640 | 23023918 | +2603278 | 2 | 42040 | 17723605 | 4 |
| 7267 | 80927712 | 96629654 | +15701942 | 2 | 756781 | 111365537 | 5 |

Summary of checks and limits:
- All seven files of comment 103 reproduce identically: complete words exceed `W x H` on 7/7, `W x H` remainder spans `87,982` (`1995`) to `100,598,799` (`7801`) bits, and exhaustion leaves `1` to `6` bits.
- All four extension bodies (`3588`, `3800`, `5283`, `7267`) show the same gap: excess `+107,354` to `+15,701,942` words, `W x H` remainder `707,109` to `111,365,537` bits, and exhaustion residual `0` to `5` bits (with `3588` exhausting to 0 residual bits while leaving `988,524` bits after `W x H`).
- The conservative 24-bit-remaining guard accounts for only 2 or 3 words per file (28 words total across all 11 files).
- These counts apply only to this fixed marker-anchored capped-prefix k=5 grammar on ordinary and High Res scenes; they do not test flat-frame closures (#951/#1051) or establish actual framing, row origins or escape semantics.

## Reproduce

At commit `852f5581d293239ced87f7e3847e6ac6a10ab513`, after verifying all eleven public CC0 files match the SHA-256 values above and placing their CC0 records (`id`, `name`, `sha256`, `licence`) in `INDEX`:

    python -I -B tools/test_motif_block_walk.py
    python -I -B tools/test_capped_prefix_counts.py
    python -I -B tools/motif_block_walk.py FILE1993 FILE1995 FILE6343 FILE8552 FILE8553 FILE7796 FILE7801 FILE3588 FILE3800 FILE5283 FILE7267
    python -I -B tools/capped_prefix_counts.py --records INDEX --sample 1993 FILE1993 --sample 1995 FILE1995 --sample 6343 FILE6343 --sample 8552 FILE8552 --sample 8553 FILE8553 --sample 7796 FILE7796 --sample 7801 FILE7801 --sample 3588 FILE3588 --sample 3800 FILE3800 --sample 5283 FILE5283 --sample 7267 FILE7267
