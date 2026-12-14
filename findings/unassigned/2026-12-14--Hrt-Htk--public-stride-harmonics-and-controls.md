# Public CC0 fold-harmonic stride peaks, controls, and non-5240 width comparison

Author: @Hrt-Htk
Verified by: @ruedbi
Lead: #724
Variant: unassigned
Builds on: #144, 2026-11-12--radialmonster--wide-row-stride-om5-50-own-files
Partial: public-CC0 reproduction of the W=5240 fold-harmonic ladder (6/5, 9/8, 11/10) and synthetic/tiled/shuffle controls on 14 normal-mode files, plus comment 21 High Res audit (6 files at 300/600 rows) and non-5240 normal/High Res comparison (16 files); the original 50 private OM-5 files, later bands, physical rows and decoding remain open.

## Claim

Using unchanged `tools/stride_harmonics.py` (`0901366`) across 36 public CC0 files from eight camera bodies (two distinct normal-mode widths `W = 5240` and `W = 5220`, plus High Res `W = 8180`, `8200`, `10400`):

1. **Public CC0 normal-mode `W = 5240` cohort (14 files across E-M1 Mark II, E-M5 Mark III, E-M1 Mark III, OM-5, OM-5 Mark II) directly reproduces lead #724's exact `W*p/q` fold-harmonic ladder and all three controls:**
   - Real scan (`--rows 300`): `9` secondary peaks, **`8` within 2 tokens, `8` exact (`+0.00` residual)** against `0.4` expected by chance (`chance = 0.0416`). All 8 exact peaks sit on the same three integer rationals of `W = 5240` reported in lead #724 (`6/5 = 6288`, `9/8 = 5895`, `11/10 = 5764`), occurring on the four files with strong `S0 = W = 5240` primaries (`1995`, `1997`, `1998` E-M1 Mark II; `3588` E-M5 Mark III, which exhibits all three exact harmonics simultaneously). The sole non-target peak is `1993` `S = 5273` (`W + 33`, a primary shoulder).
   - Matched `--control synthetic` (`--period 5240`, `--seed 20261112`): reproduces all three exact targets (`6288`, `5895`, `5764`) on every one of those four files (`12/12` exact, `0` on the other 10 files).
   - Matched `--control shuffle` (`--seed 20261112`): `0/14` secondary peaks (best `z` `2.65..3.77`).
   - Moving-period control (`--control tiled --period 6288` on `3588`): moves the primary to `6288` and shifts the secondary ladder to `5240` (`5/6` of `6288`), `5502` (`7/8`), `5764` (`11/12`) and `5895` (`15/16`), reproducing lead #724's moving-ladder control.
2. **Comment 21 six-file High Res audit (`3573`, `5284`, `5285`, `6346`, `8553`, `3803`) reproduces identically:**
   - Real `--rows 300`: `2` secondary peaks (`5285` `S=10700`, `6346` `S=10616`), `0/2` within 2 tokens of `W*p/q`, `0/2` exact (`expected = 0.0`).
   - Real `--rows 600`: `5` secondary peaks (`5284` `S=8806, 8774`; `5285` `S=10625`; `6346` `S=10608`; `8553` `S=11350`), `0/5` within 2 tokens of `W*p/q`, `0/5` exact (`expected = 0.1`).
   - `3803`: `0` secondary peaks at both 300 and 600 rows.
   - `--control synthetic` (`--period W`, `--seed 20261112`): `0` secondary peaks across all `12/12` file-row runs.
3. **Non-5240 width comparison (13 `W = 5220` normal-mode files plus 3 additional low-bpp High Res files `1994`, `1996`, `8552`):**
   - On the 13 public `W = 5220` normal-mode files (OM-1, OM-1 Mark II, OM-3), no file peaks at `W = 5220` (all primaries sit at `5566..6010` or below `z = 4`), giving `13` secondary peaks (shoulders near the wide primaries), `1` within 2 tokens (`7266` `S = 5694`, `12/11` offset `-1`), `0` exact (`expected = 0.5`), `0/13` in `--control synthetic` (`--period 5220`), and `0/13` in `--control shuffle`.
   - On `1994` (`W = 10400`, `best S0 = 10405`, `z = 33.29`), `1996` (`W = 10400`, `best S0 = 10408`, `z = 14.83`), and `8552` (`W = 8200`, `best S0 = 8206`, `z = 10.63`), `0/3` real secondary peaks sit within 2 tokens of `W*p/q`. Post-hoc descriptive observation (not a preregistered test; relevant to #724 Next step 5): each of the three non-shoulder secondary peaks on `1994` (`11561`, `11272`), `1996` (`11449`) and `8553` at 600 rows (`11350`, `S0 = 10404`) sits within `0.20` tokens of a low-order rational `S0 * p / q` anchored at the file's own primary `S0` (`10405*10/9 = 11561.11`, `10405*13/12 = 11272.08`, `10408*11/10 = 11448.80`, `10404*12/11 = 11349.82`).

Limits: the 50 private OM-5 files of lead #724 are not publicly downloadable, so their exact 23-peak / 15-exact tally is outside this verification. The public `W = 5240` cohort reproduces the exact rational ladder and controls across two other bodies (E-M1 Mark II, E-M5 Mark III) where the primary sits at `W = 5240`, while files whose primary sits away from `W` do not show a `W`-anchored ladder. No physical row boundary, whole-frame period, variant assignment or decoding step is established.

## Original evidence

Lead #724 (opened 2026-11-12 by @Hrt-Htk) analyzed 50 private OM-5 normal-mode files (`W = 5240`) with `tools/token_row_stride.py` and the companion tool `tools/stride_harmonics.py` (commit `0901366`), finding 23 secondary peaks (`z >= 4.0`, `--suppress 32`, `--min-distance 8`), 16 within 2 tokens of `W*p/q` (`q <= 12`) and 15 exact on `6/5 = 6288` (8 files), `9/8 = 5895` (4 files) and `11/10 = 5764` (3 files), plus synthetic/tiled/shuffle controls reproducing the ladder, shifting it with imposed period `6288`, and eliminating all peaks after shuffling. Follow-up comment 21 (2026-12-11 by @radialmonster) ran `tools/stride_harmonics.py` on six public CC0 High Res files (`3573`, `5284`, `5285`, `6346`, `8553`, `3803`) at `--rows 300`, `--rows 600`, and `--control synthetic`, reporting `2` real secondary peaks at 300 rows (`0` within 2 tokens), `5` at 600 rows (`0` within 2 tokens), `0` on `3803`, and `0` across all 12 synthetic runs.

## Verification

Independent verification was run on 2026-12-14 UTC by @ruedbi using `tools/stride_harmonics.py` at commit `0901366` (HEAD `f650a41`, Python 3.8.10, `python -I -B`, stdlib only). `python -I -B tools/stride_harmonics.py --self-test` printed `self-test ok: period 120 peaks at [160, 150, 144, 168, 140] (4/3, 5/4, 6/5, 7/5, 7/6 of it), none above z=4 after shuffling`, and `python -I -B tools/test_stride_harmonics.py` passed all 22 unit tests.

All 36 public CC0 raw.pixls.us inputs were matched by full SHA-256 against `samples/manifest.csv` before running:
- `1993` (E-M1MarkII normal 5240x3912, bpp=6.151) `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8`
- `1994` (E-M1MarkII hires 10400x7792, bpp=6.021) `f8d04ca777b3cd4d1eed4c2971d713d6ac7397bf1254929b4097c4b619f49c23`
- `1995` (E-M1MarkII normal 5240x3912, bpp=6.154) `8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f`
- `1996` (E-M1MarkII hires 10400x7792, bpp=6.022) `eeb589558062114c1f4db00c2341eac6741fb345be871a40f3428600f84a95a2`
- `1997` (E-M1MarkII normal 5240x3912, bpp=6.154) `89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a`
- `1998` (E-M1MarkII normal 5240x3912, bpp=6.156) `4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71`
- `3573` (E-M5MarkIII hires 10400x7792, bpp=6.479) `391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e`
- `3588` (E-M5MarkIII normal 5240x3912, bpp=6.353) `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226`
- `3800` (E-M1MarkIII normal 5240x3912, bpp=6.425) `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f`
- `3802` (E-M1MarkIII normal 5240x3912, bpp=6.395) `83932e61123a90a423a81f87d08c9ed66bca5feb0d900d7d1d0924845dfa9f46`
- `3803` (E-M1MarkIII hires 10400x7792, bpp=6.112) `4ad47518e3766fae6b98f8b18f3aae3c277e5966028e3f2e0d2702bb0f17a3cd`
- `3804` (E-M1MarkIII normal 5240x3912, bpp=6.712) `d831692b608471ad64667eb2485bab553de0ddb9366d384c4ecb731092b5dc42`
- `5283` (OM-1 normal 5220x3912, bpp=7.836) `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b`
- `5284` (OM-1 hires 8180x6132, bpp=6.947) `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf`
- `5285` (OM-1 hires 10400x7792, bpp=6.283) `862dda54644400335633578ea3a37912fbe56429f755499fdbcab9e993543874`
- `5286` (OM-1 normal 5220x3912, bpp=7.813) `2fd8bd46e2644fe28092fd921d9647007afd6d1e879c5ff19b1e3df50c578df1`
- `5287` (OM-1 normal 5220x3912, bpp=7.538) `dcbc06ba28c641197b65d931c203c5dd697fd34ae79b649a9a6d9cfc84e4bca2`
- `6343` (OM-5 normal 5240x3912, bpp=6.936) `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7`
- `6345` (OM-5 normal 5240x3912, bpp=7.149) `c8277d133c7ac86c7e4af5787fa06515fef8fe044c1b22209c62704537c48e02`
- `6346` (OM-5 hires 10400x7792, bpp=6.445) `ffd47d5924b65abdd8af761665d67705fe028cfd08e5efbc264b64a20830d9f4`
- `6347` (OM-5 normal 5240x3912, bpp=7.173) `062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9`
- `7262` (OM-1MarkII normal 5220x3912, bpp=8.078) `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- `7264` (OM-1MarkII normal 5220x3912, bpp=8.107) `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df`
- `7266` (OM-1MarkII normal 5220x3912, bpp=8.145) `1c994e4bf5aa4e48d6ec97a1f83558184a866f71bca2b5b1bf914a159927e199`
- `7268` (OM-1MarkII normal 5220x3912, bpp=8.136) `a5ee1e874d7aa357192173e12695627f90a8800a272b6c6e4959f029afb59837`
- `7270` (OM-1MarkII normal 5220x3912, bpp=8.114) `e4f3583f0bfb1efb0f40b201c5bb0cb1c30ace875a7f96d93fa7dddcc6966f5f`
- `7796` (OM-3 normal 5220x3912, bpp=7.764) `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
- `7798` (OM-3 normal 5220x3912, bpp=7.944) `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43`
- `7800` (OM-3 normal 5220x3912, bpp=7.849) `5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58`
- `7802` (OM-3 normal 5220x3912, bpp=7.851) `2f8c0363376fe1c4f669f1c6c881611e8a71e39320bbac3c691405583b671cf2`
- `7804` (OM-3 normal 5220x3912, bpp=7.916) `bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0`
- `8549` (OM-5MarkII normal 5240x3912, bpp=6.913) `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`
- `8550` (OM-5MarkII normal 5240x3912, bpp=6.926) `8ebb09fb177f29f88faab15a1b1498182448a4b6d65dc5a2f533d5d5b5de1be0`
- `8552` (OM-5MarkII hires 8200x6132, bpp=6.259) `4d79adadf1f736cdbd666bc5f750ee75235b365ecb5fa8dcbc6cd7ca461343ed`
- `8553` (OM-5MarkII hires 10400x7792, bpp=6.212) `6c34d583e2c98840828fa500e54e47f270f138dfc697a9a7cd084575305d3c9f`
- `8554` (OM-5MarkII normal 5240x3912, bpp=6.784) `de530604f60a7e4f867ff8bf7889fc8b49fbe3e93f660ba72d13dccabe5bc583`

### Cohort 1: Public CC0 normal-mode `W = 5240` (14 files, `--rows 300`)

| id | Body | Real best S (z) | Real secondary peaks | Synth (period=5240) peaks | Shuffle best z (peaks) |
| ---: | --- | --- | --- | --- | --- |
| 1993 | E-M1MarkII | 5240 (10.00) | 5273 (z=5.80, no target) | none (best 5240 z=14.72) | 2.85 (0) |
| 1995 | E-M1MarkII | 5240 (39.77) | 6288 (z=5.34, **6/5 exact**) | 6288/5895/5764 (**3 exact**) | 2.97 (0) |
| 1997 | E-M1MarkII | 5240 (43.33) | 6288 (z=5.90, **6/5**), 5895 (z=4.14, **9/8**) | 6288/5895/5764 (**3 exact**) | 3.17 (0) |
| 1998 | E-M1MarkII | 5240 (47.68) | 6288 (z=6.47, **6/5**), 5895 (z=4.68, **9/8**) | 6288/5895/5764 (**3 exact**) | 2.65 (0) |
| 3588 | E-M5MarkIII | 5240 (47.20) | 6288 (z=6.38, **6/5**), 5895 (z=5.36, **9/8**), 5764 (z=4.44, **11/10**) | 6288/5895/5764 (**3 exact**) | 3.17 (0) |
| 3800..8554 (9 files) | E-M1III / OM-5 / OM-5II | 5300..5998 (3.09..14.30) | none (0 peaks) | none (best z 2.68..3.17) | 2.78..3.77 (0) |
| **Total (14 files)** | | | **9 peaks, 8 within, 8 exact (exp 0.4)** | **12 peaks, 12 exact (exp 0.5)** | **0 peaks** |

Moving-period control on `3588` (`--control tiled --period 6288`): best `S = 6288`; secondary peaks at `5240` (`z = 9.91`, `5/6` of `6288`), `5502` (`z = 5.85`, `7/8`), `5764` (`z = 5.51`, `11/12`), `5895` (`z = 4.14`, `15/16`).

### Cohort 2: Comment 21 High Res audit (6 files, `--rows 300` and `--rows 600`)

| id | Body (W) | 300-row best / peaks (within) | 600-row best / peaks (within) | Synth 300 / 600 peaks |
| ---: | --- | --- | --- | --- |
| 3573 | E-M5MarkIII (10400) | 10562 (4.28) / 0 | 10569 (5.53) / 0 | 0 / 0 |
| 5284 | OM-1 (8180) | 8733 (12.19) / 0 | 8730 (13.11) / 8806 (6.91), 8774 (4.76) (0) | 0 / 0 |
| 5285 | OM-1 (10400) | 10624 (8.59) / 10700 (4.32) (0) | 10582 (8.86) / 10625 (8.26) (0) | 0 / 0 |
| 6346 | OM-5 (10400) | 10575 (10.48) / 10616 (4.63) (0) | 10574 (8.29) / 10608 (4.33) (0) | 0 / 0 |
| 8553 | OM-5MarkII (10400) | 10404 (11.43) / 0 | 10404 (9.99) / 11350 (4.53) (0; +4.55 from 10400*12/11) | 0 / 0 |
| 3803 | E-M1MarkIII (10400) | 10426 (3.46) / 0 | 11268 (3.93) / 0 | 0 / 0 |
| **Total (6 files)** | | **2 peaks, 0 within, 0 exact** | **5 peaks, 0 within, 0 exact** | **0 / 0** |

### Cohort 3: Non-5240 normal (`W = 5220`, 13 files) and low-bpp High Res (`1994`, `1996`, `8552`)

- **13 `W = 5220` normal-mode files (`5283`, `5286`, `5287`, `7262`, `7264`, `7266`, `7268`, `7270`, `7796`, `7798`, `7800`, `7802`, `7804`):** real `--rows 300` gives `13` secondary peaks (3 on OM-1 `5283`/`5286`/`5287`, 10 on OM-1 Mark II `7262..7270`, 0 on OM-3 `7796..7804`), `1` within 2 tokens (`7266` `S=5694`, `12/11` offset `-1`), `0` exact (`chance = 0.0416`, `expected = 0.5`). Both `--control synthetic` (`--period 5220`) and `--control shuffle` give `0/13` secondary peaks.
- **3 low-bpp High Res files (`--rows 300`):**
  - `1994` (`W = 10400`): best `S = 10405` (`z = 33.29`), secondary peaks `11561` (`z = 4.94`, `+5.44` from `10400*10/9`; `-0.11` from `10405*10/9`) and `11272` (`z = 4.39`, `+5.33` from `10400*13/12`; `-0.08` from `10405*13/12`), `0/2` within 2 tokens of `W*p/q`.
  - `1996` (`W = 10400`): best `S = 10408` (`z = 14.83`), secondary peak `11449` (`z = 4.82`, `+9.00` from `10400*11/10`; `+0.20` from `10408*11/10`), `0/1` within 2 tokens of `W*p/q`.
  - `8552` (`W = 8200`): best `S = 8206` (`z = 10.63`), `0` secondary peaks.

## Reproduce

Run from the repository root with `tools/stride_harmonics.py` at commit `0901366` (or HEAD `f650a41`), passing verified CC0 files matched by SHA-256 against `samples/manifest.csv`:

```sh
python -I -B tools/stride_harmonics.py --self-test
python -I -B tools/test_stride_harmonics.py
# Cohort 1 (14 W=5240 normal-mode files)
python -I -B tools/stride_harmonics.py --names FILE1993 FILE1995 FILE1997 FILE1998 FILE3588 FILE3800 FILE3802 FILE3804 FILE6343 FILE6345 FILE6347 FILE8549 FILE8550 FILE8554
python -I -B tools/stride_harmonics.py --names --control synthetic FILE1993 ... FILE8554
python -I -B tools/stride_harmonics.py --names --control shuffle FILE1993 ... FILE8554
python -I -B tools/stride_harmonics.py --names --control tiled --period 6288 FILE3588
# Cohort 2 (comment 21 High Res panel)
python -I -B tools/stride_harmonics.py --names FILE3573 FILE5284 FILE5285 FILE6346 FILE8553 FILE3803
python -I -B tools/stride_harmonics.py --names --rows 600 FILE3573 FILE5284 FILE5285 FILE6346 FILE8553 FILE3803
python -I -B tools/stride_harmonics.py --names --control synthetic FILE3573 FILE5284 FILE5285 FILE6346 FILE8553 FILE3803
python -I -B tools/stride_harmonics.py --names --rows 600 --control synthetic FILE3573 FILE5284 FILE5285 FILE6346 FILE8553 FILE3803
# Cohort 3 (13 W=5220 normal-mode files + 3 low-bpp High Res files)
python -I -B tools/stride_harmonics.py --names FILE5283 FILE5286 FILE5287 FILE7262 FILE7264 FILE7266 FILE7268 FILE7270 FILE7796 FILE7798 FILE7800 FILE7802 FILE7804
python -I -B tools/stride_harmonics.py --names --control synthetic FILE5283 ... FILE7804
python -I -B tools/stride_harmonics.py --names --control shuffle FILE5283 ... FILE7804
python -I -B tools/stride_harmonics.py --names FILE1994 FILE1996 FILE8552
```
