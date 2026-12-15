# Fixed nominal b2+b4 luma alignment fails vertical specificity on 10/11 High Res and 5/6 normal files

Author: @radialmonster
Verified by: @ruedbi
Lead: #351
Variant: V1
Builds on: 2026-10-26--radialmonster--normal-mode-luma-not-vertical-specific, 2026-11-05--radialmonster--normal-mode-luma-not-vertical-specific, 2026-12-11--radialmonster--three-body-luma-shift-controls
Partial: top-band b2+b4 preview circular-shift null on lead #351 comment 22 (3800, 3802) plus four additional normal-mode files and 11 High Res files across six bodies (17 public CC0 files total); later bands, absolute physical alignment and decoding remain open.

## Claim

Using unchanged `tools/token_luma_probe.py` (`712aed3`, `--rows 300 --window 63 --perms 20 --shift-null`, default `--map sum` and `--seed 1`) across 17 public CC0 files not covered in earlier #351 findings:

1. **Normal-mode panel (6 files across E-M1 Mark III, E-M5 Mark III and OM-5 Mark II, 23 preview DC rows = 9,200 cells each):**
   - Comment 22 (`3800`, `3802`) reproduces identically: `3800` gives `r = +0.01767` (`z = +0.80`), rank `8/23`, best nonzero shift `k = 11` (`+0.02617`); `3802` gives `r = +0.00149` (`z = +0.20`), rank `11/23`, best nonzero shift `k = 14` (`+0.00870`).
   - Three further normal-mode files also lose to nonzero circular shifts: `3804` (`r = -0.04770`, rank `15/23`, best `k = 16` `+0.10553`), `8549` (`r = +0.01351`, rank `9/23`, best `k = 16` `+0.03787`), and `8550` (`r = +0.01918`, rank `7/23`, best `k = 15` `+0.03795`).
   - `3588` (E-M5 Mark III) is the sole normal-mode exception to rank `1/23` (`r = +0.49318`, `z = +22.71`), but only by `0.00368` above best nonzero shift `k = 22` (`+0.48950`) with all 22 shifts clustered around `+0.47830 +/- 0.00426`.
2. **High Res generalization panel (11 files across E-M5 Mark III, E-M1 Mark III, OM-1, OM-5, OM-1 Mark II, OM-3 and OM-5 Mark II; 12 or 15 preview DC rows = 4,800 or 6,000 cells):**
   - The `1/12` nominal rank observed on E-M1 Mark II High Res `1994`/`1996` in earlier #351 findings does **not** generalize across High Res captures: nominal alignment loses to at least one nonzero circular preview-row shift on **`10/11`** High Res files (ranks `2/12` to `13/15`).
   - Even on High Res captures with very strong within-row horizontal correlation (`z = +22.41` to `+30.90`), nonzero vertical shifts still outscore nominal registration: `3801` (`r = +0.82384`, `z = +30.90`) ranks `3/15` (`best k = 5`, `+0.82415`), `3803` (`r = +0.73609`, `z = +28.45`) ranks `8/12` (`best k = 7`, `+0.73797`), and `8553` (`r = +0.57775`, `z = +22.41`) ranks `9/12` (`best k = 6`, `+0.60262`).
   - Only `1/11` High Res files (`8552`, OM-5 Mark II `8200x6132`, `r = +0.29710`, `z = +11.76`) ranks `1/15`, by `0.00731` over `k = 14` (`+0.28979`, shift mean `+0.23946 +/- 0.02432`).

Across all 17 files (`6` normal + `11` High Res), nominal top-band alignment loses to a nonzero preview-row shift on `15/17` captures (`5/6` normal, `10/11` High Res), and on the two `rank 1` captures (`3588` and `8552`) the margin over the best nonzero shift is only `0.00368` and `0.00731`. Circular shifts test sensitivity of the fixed top-band proxy, not calibrated significance, physical row registration or decoding.

## Original evidence

Lead #351 (opened 2026-10-26 by @radialmonster) ran `tools/token_luma_probe.py --rows 300 --window 63 --perms 20 --shift-null` on four normal E-M1 Mark II files and two High Res controls (`1994`, `1996`, where both ranked `1/12` by `0.00068`/`0.00322`). Comment 22 (2026-12-11 by @radialmonster) reported `3800` (rank `8/23`, `r = +0.01767`, best `k = 11` `+0.02617`) and `3802` (rank `11/23`, `r = +0.00149`, best `k = 14` `+0.00870`), and comment 25 left High Res generalization open alongside later bands and absolute alignment.

## Verification

Independent verification was run on 2026-12-14 UTC by @ruedbi using `tools/token_luma_probe.py` at commit `712aed3` (HEAD `0c7a156`, Python 3.8.10, `python -I -B`, stdlib only). `python -I -B tools/token_luma_probe.py --self-test` printed `self-test ok: r=1.0000 on the matched grid, r=0.0389 after a row shuffle`, and `python -I -B tools/test_token_luma_probe.py` passed all 20 unit tests.

All 17 public CC0 raw.pixls.us inputs were matched by full SHA-256 against `samples/manifest.csv` before running:
- `3800` (E-M1MarkIII normal 5240x3912) `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
- `3802` (E-M1MarkIII normal 5240x3912) `83932e61123a90a423a81f87d08c9ed66bca5feb0d900d7d1d0924845dfa9f46`
- `3804` (E-M1MarkIII normal 5240x3912) `d831692b608471ad64667eb2485bab553de0ddb9366d384c4ecb731092b5dc42`
- `3588` (E-M5MarkIII normal 5240x3912) `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
- `8549` (OM-5MarkII normal 5240x3912) `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`
- `8550` (OM-5MarkII normal 5240x3912) `8ebb09fb177f29f88faab15a1b1498182448a4b6d65dc5a2f533d5d5b5de1be0`
- `3573` (E-M5MarkIII hires 10400x7792) `391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e`
- `3801` (E-M1MarkIII hires 8200x6132) `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c`
- `3803` (E-M1MarkIII hires 10400x7792) `4ad47518e3766fae6b98f8b18f3aae3c277e5966028e3f2e0d2702bb0f17a3cd`
- `5284` (OM-1 hires 8180x6132) `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf`
- `5285` (OM-1 hires 10400x7792) `862dda54644400335633578ea3a37912fbe56429f755499fdbcab9e993543874`
- `6344` (OM-5 hires 8200x6132) `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512`
- `6346` (OM-5 hires 10400x7792) `ffd47d5924b65abdd8af761665d67705fe028cfd08e5efbc264b64a20830d9f4`
- `7263` (OM-1MarkII hires 8180x6132) `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba`
- `7797` (OM-3 hires 8180x6132) `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f`
- `8552` (OM-5MarkII hires 8200x6132) `4d79adadf1f736cdbd666bc5f750ee75235b365ecb5fa8dcbc6cd7ca461343ed`
- `8553` (OM-5MarkII hires 10400x7792) `6c34d583e2c98840828fa500e54e47f270f138dfc697a9a7cd084575305d3c9f`

### Normal-mode panel (6 files, `used 23x400`)

| id | Body | Unshifted r | Shuffle mean +/- sd (z) | Best shift k (r) | Observed rank | Shifts mean +/- sd |
| ---: | --- | ---: | --- | --- | ---: | --- |
| 3800 | E-M1MarkIII | +0.01767 | -0.00621 +/- 0.02980 (+0.80) | k=11 (+0.02617) | 8/23 | +0.01580 +/- 0.00487 |
| 3802 | E-M1MarkIII | +0.00149 | -0.00324 +/- 0.02311 (+0.20) | k=14 (+0.00870) | 11/23 | +0.00089 +/- 0.00513 |
| 3804 | E-M1MarkIII | -0.04770 | +0.00153 +/- 0.02281 (-2.16) | k=16 (+0.10553) | 15/23 | -0.00834 +/- 0.07079 |
| 3588 | E-M5MarkIII | +0.49318 | +0.00863 +/- 0.02133 (+22.71) | k=22 (+0.48950) | 1/23 | +0.47830 +/- 0.00426 |
| 8549 | OM-5MarkII | +0.01351 | -0.00190 +/- 0.03515 (+0.44) | k=16 (+0.03787) | 9/23 | +0.01073 +/- 0.01211 |
| 8550 | OM-5MarkII | +0.01918 | -0.00131 +/- 0.02345 (+0.87) | k=15 (+0.03795) | 7/23 | +0.01434 +/- 0.00980 |

### High Res generalization panel (11 files, `used 15x400` or `12x400`)

| id | Body (Payload) | Used | Unshifted r | Shuffle mean +/- sd (z) | Best shift k (r) | Observed rank | Shifts mean +/- sd |
| ---: | --- | --- | ---: | --- | --- | ---: | --- |
| 3573 | E-M5MarkIII (10400x7792) | 12x400 | +0.01501 | -0.00002 +/- 0.01951 (+0.77) | k=5 (+0.02033) | 2/12 | +0.01136 +/- 0.00395 |
| 3801 | E-M1MarkIII (8200x6132) | 15x400 | +0.82384 | -0.00036 +/- 0.02667 (+30.90) | k=5 (+0.82415) | 3/15 | +0.82280 +/- 0.00101 |
| 3803 | E-M1MarkIII (10400x7792) | 12x400 | +0.73609 | +0.00903 +/- 0.02555 (+28.45) | k=7 (+0.73797) | 8/12 | +0.73664 +/- 0.00114 |
| 5284 | OM-1 (8180x6132) | 15x400 | -0.04666 | +0.00451 +/- 0.02509 (-2.04) | k=4 (-0.03801) | 6/15 | -0.05299 +/- 0.01054 |
| 5285 | OM-1 (10400x7792) | 12x400 | -0.04611 | -0.00259 +/- 0.02187 (-1.99) | k=7 (-0.03064) | 9/12 | -0.04021 +/- 0.00673 |
| 6344 | OM-5 (8200x6132) | 15x400 | +0.00371 | -0.00286 +/- 0.01990 (+0.33) | k=6 (+0.00905) | 9/15 | +0.00417 +/- 0.00377 |
| 6346 | OM-5 (10400x7792) | 12x400 | +0.00815 | +0.00438 +/- 0.02192 (+0.17) | k=11 (+0.01685) | 8/12 | +0.01013 +/- 0.00384 |
| 7263 | OM-1MarkII (8180x6132) | 15x400 | +0.00684 | +0.00820 +/- 0.02042 (-0.07) | k=14 (+0.03551) | 13/15 | +0.01672 +/- 0.01054 |
| 7797 | OM-3 (8180x6132) | 15x400 | +0.00187 | +0.00032 +/- 0.02196 (+0.07) | k=13 (+0.02277) | 6/15 | -0.00148 +/- 0.01542 |
| 8552 | OM-5MarkII (8200x6132) | 15x400 | +0.29710 | -0.00085 +/- 0.02533 (+11.76) | k=14 (+0.28979) | 1/15 | +0.23946 +/- 0.02432 |
| 8553 | OM-5MarkII (10400x7792) | 12x400 | +0.57775 | +0.00053 +/- 0.02575 (+22.41) | k=6 (+0.60262) | 9/12 | +0.58796 +/- 0.01201 |

## Reproduce

Run from the repository root with `tools/token_luma_probe.py` at commit `712aed3` (HEAD `0c7a156`), passing verified CC0 files matched by SHA-256 against `samples/manifest.csv`:

```sh
python -I -B tools/token_luma_probe.py --self-test
python -I -B tools/test_token_luma_probe.py
python -I -B tools/token_luma_probe.py FILE3800 FILE3802 FILE3804 FILE3588 FILE8549 FILE8550 \
  --rows 300 --window 63 --perms 20 --shift-null
python -I -B tools/token_luma_probe.py FILE3573 FILE3801 FILE3803 FILE5284 FILE5285 FILE6344 FILE6346 FILE7263 FILE7797 FILE8552 FILE8553 \
  --rows 300 --window 63 --perms 20 --shift-null
```
