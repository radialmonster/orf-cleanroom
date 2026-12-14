# Fixed capped-prefix k=5 overcounts across 26 busy High Res, OM-3 and OM-1 Mark II files

Author: @Hrt-Htk
Verified by: @ruedbi
Lead: #951
Variant: unassigned
Builds on: 2026-11-24--Hrt-Htk--flat-selected-boundary-extension, 2026-12-14--radialmonster--wh-cutoff-vs-exhaustion-eleven-files
Partial: busy-file whole-strip capped-prefix k=5 overcounts and W-by-H motif block walks on the comment 34 eight-file High Res panel, comment 36 nine-file OM-3 panel, and nine-file OM-1 Mark II extension (26 public CC0 files); flat-frame row framing, six-field border syntax, code-length adaptation and decoding remain open.

## Claim

Applying lead #951's fixed capped-prefix `k=5` grammar (`q < 12` zeros + `1` + 5 suffix bits; otherwise 12 zeros + 12 raw bits, starting after the literal initial zeros and one) to 26 busy public CC0 files reproduces comments 34 and 36 identically and extends the scope limit across all nine public OM-1 Mark II files:

1. **Comment 34 eight-file High Res panel (`1994`, `1996`, `3801`, `3803`, `5284`, `5285`, `6344`, `6346`):**
   - `8/8` have a 40-bit startup marker, finish with `0..4` residual bits, and exceed declared `W*H` by the exact reported counts: `1994` `+28,044`, `1996` `+30,903`, `3801` `+4,455`, `3803` `+26,923`, `5284` `+2,480,561`, `5285` `+534,275`, `6344` `+1,011,929`, `6346` `+1,344,603`.
   - The conservative 24-bit guard accounts for `22` words total across all eight files (`2..3` words per file).
2. **Comment 36 full nine-file public OM-3 panel (`7796..7804`):**
   - `9/9` exceed declared `W*H` by `+2,589,705` (`7796`) to `+14,553,808` (`7801`), with residual bits `0..6` and a total 24-bit guard difference of exactly `21` words across the nine files (`2..3` per file).
   - `tools/motif_block_walk.py` completes `H/H` candidate `W`-word blocks on all nine with `0` blocks matching the `6W+12` reference length, `99.6%..99.97%` of body blocks having no six-field motif in columns `0..24`, and post-`W*H` tails of `17,593,004` (`7796`) to `100,598,799` (`7801`) bits.
3. **Extension: full nine-file public OM-1 Mark II panel (`7262..7270`):**
   - `9/9` exceed declared `W*H` by `+3,044,106` (`7262`) to `+15,701,942` (`7267`), with residual bits `0..7` (`7269` exact `0`, `7266` `7`) and a total 24-bit guard difference of `20` words across the nine files (`1..3` per file).
   - `tools/motif_block_walk.py` completes `H/H` blocks on all nine with `0` blocks at reference `6W+12`, `99.6%..99.90%` of body blocks showing no motif in columns `0..24`, and post-`W*H` tails of `21,430,886` (`7262`) to `111,365,537` (`7267`) bits.

Across all 26 busy public files, fixed capped-prefix `k=5` over-counts declared `W*H` on `26/26` files (`+4,455` to `+15,701,942` words), confirming that lead #951's near-`W*H` flat-frame count does not carry over to busy captures and leaves code-length adaptation, physical row framing, escape semantics and decoding open.

## Original evidence

Lead #951 (opened 2026-11-24 by @Hrt-Htk) noted in its Claim and Next step 5 that the fixed capped-prefix `k=5` grammar over-counts on busy files. Follow-up comments 34 and 36 (2026-12-11 by @radialmonster) ran unchanged `tools/capped_prefix_counts.py` (`b5a0b5d`) on eight High Res controls (`1994`, `1996`, `3801`, `3803`, `5284`, `5285`, `6344`, `6346`) and both `tools/capped_prefix_counts.py` and `tools/motif_block_walk.py` (`b94f74c`) on all nine public OM-3 files (`7796..7804`), reporting the exact excesses, `0..4` High Res residuals, and `21`-word OM-3 guard difference.

## Verification

Independent verification was run on 2026-12-14 UTC by @ruedbi using `tools/capped_prefix_counts.py` (`b5a0b5d`) and `tools/motif_block_walk.py` (`b94f74c`, HEAD `bf662fe`, Python 3.8.10, `python -I -B`, stdlib only). `python -I -B tools/test_capped_prefix_counts.py` passed all 6 tests, `python -I -B tools/test_motif_block_walk.py` passed all 22 tests, and `python -I -B tools/capped_prefix_counts.py --controls` returned `{"head_end": 252, "non6_group_only": true, "pitch": 252, "plain_end": 252, "width": 40}`.

All 26 public CC0 raw.pixls.us inputs were matched by full SHA-256 against `samples/manifest.csv` (and enforced internally by `capped_prefix_counts.py --records`):
- `1994` (Olympus - E-M1MarkII - 16bit (4:3).ORF, 10400x7792) `f8d04ca777b3cd4d1eed4c2971d713d6ac7397bf1254929b4097c4b619f49c23`
- `1996` (Olympus - E-M1MarkII - 16bit (4:3).ORF, 10400x7792) `eeb589558062114c1f4db00c2341eac6741fb345be871a40f3428600f84a95a2`
- `3801` (Olympus - E-M1MarkIII - 16bit (4:3).ORF, 8200x6132) `e9a21175493e9d9e5653aa91f1bd6fbf421aba42b59b4ffe7cd1f7cac2de385c`
- `3803` (Olympus - E-M1MarkIII - 16bit (4:3).ORF, 10400x7792) `4ad47518e3766fae6b98f8b18f3aae3c277e5966028e3f2e0d2702bb0f17a3cd`
- `5284` (OM System - OM-1 - 16bit (4:3).ORF, 8180x6132) `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf`
- `5285` (OM System - OM-1 - 16bit (4:3).ORF, 10400x7792) `862dda54644400335633578ea3a37912fbe56429f755499fdbcab9e993543874`
- `6344` (OM System - OM-5 - 16bit (4:3).ORF, 8200x6132) `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512`
- `6346` (OM System - OM-5 - 16bit (4:3).ORF, 10400x7792) `ffd47d5924b65abdd8af761665d67705fe028cfd08e5efbc264b64a20830d9f4`
- `7796` (OM System - OM-3 - 16bit (4:3).ORF, 5220x3912) `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176`
- `7797` (OM System - OM-3 - 16bit (4:3).ORF, 8180x6132) `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f`
- `7798` (OM System - OM-3 - 16bit (4:3).ORI, 5220x3912) `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43`
- `7799` (OM System - OM-3 - 16bit (4:3).ORF, 10400x7792) `9da7407d27007320c5bcf4e4d0b8c5c7bb533669cf4fabdf4e6a4b567cf318cc`
- `7800` (OM System - OM-3 - 16bit (4:3).ORI, 5220x3912) `5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58`
- `7801` (OM System - OM-3 - 16bit (4:3).ORF, 10386x7792) `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82`
- `7802` (OM System - OM-3 - 16bit (4:3).ORI, 5220x3912) `2f8c0363376fe1c4f669f1c6c881611e8a71e39320bbac3c691405583b671cf2`
- `7803` (OM System - OM-3 - 16bit (4:3).ORF, 8172x6132) `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0`
- `7804` (OM System - OM-3 - 16bit (4:3).ORI, 5220x3912) `bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0`
- `7262` (OM System - OM-1 Mark II - 16bit (4:3).orf, 5220x3912) `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd`
- `7263` (OM System - OM-1 Mark II - 16bit (4:3).orf, 8180x6132) `780fa6a22ecd272cf3e86c04114439953b95fbc1bba8a05b4c99595a22e36bba`
- `7264` (OM System - OM-1 Mark II - 16bit (4:3).ori, 5220x3912) `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df`
- `7265` (OM System - OM-1 Mark II - 16bit (4:3).orf, 10400x7792) `c7bd43b29ed89542058534b867fa894b8550d1960503cf4b4cb9f5912fd242b3`
- `7266` (OM System - OM-1 Mark II - 16bit (4:3).ori, 5220x3912) `1c994e4bf5aa4e48d6ec97a1f83558184a866f71bca2b5b1bf914a159927e199`
- `7267` (OM System - OM-1 Mark II - 16bit (4:3).orf, 10386x7792) `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756`
- `7268` (OM System - OM-1 Mark II - 16bit (4:3).ori, 5220x3912) `a5ee1e874d7aa357192173e12695627f90a8800a272b6c6e4959f029afb59837`
- `7269` (OM System - OM-1 Mark II - 16bit (4:3).orf, 8172x6132) `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec`
- `7270` (OM System - OM-1 Mark II - 16bit (4:3).ori, 5220x3912) `e4f3583f0bfb1efb0f40b201c5bb0cb1c30ace875a7f96d93fa7dddcc6966f5f`

### Panel 1: Comment 34 eight High Res controls (`capped_prefix_counts.py`)

| id | Payload | Marker | Complete words | Excess over W*H | Guard24 diff | Residual bits | Escapes (raw < 384) |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1994 | 10400x7792 | 40 | 81064844 | +28044 | 2 | 4 | 7525 (6268) |
| 1996 | 10400x7792 | 40 | 81067703 | +30903 | 2 | 3 | 8621 (7048) |
| 3801 | 8200x6132 | 40 | 50286855 | +4455 | 3 | 1 | 7 (6) |
| 3803 | 10400x7792 | 40 | 81063723 | +26923 | 3 | 3 | 995 (685) |
| 5284 | 8180x6132 | 40 | 52640321 | +2480561 | 3 | 4 | 15178 (12373) |
| 5285 | 10400x7792 | 40 | 81571075 | +534275 | 3 | 2 | 9993 (8562) |
| 6344 | 8200x6132 | 40 | 51294329 | +1011929 | 3 | 0 | 1989 (1520) |
| 6346 | 10400x7792 | 40 | 82381403 | +1344603 | 3 | 0 | 5957 (5175) |

### Panel 2: Comment 36 nine OM-3 files (`capped_prefix_counts.py` + `motif_block_walk.py`)

| id | Payload | Marker | Complete words | Excess over W*H | Guard24 diff | Res bits | Escapes (raw < 384) | Walk tail bits (at_ref=0) | Body motif=none |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |
| 7796 | 5220x3912 | 40 | 23010345 | +2589705 | 2 | 6 | 46468 (37551) | 17593004 | 3905/3910 |
| 7797 | 8180x6132 | 40 | 52998591 | +2838831 | 3 | 3 | 11732 (9410) | 18389407 | 6121/6130 |
| 7798 | 5220x3912 | 40 | 23381780 | +2961140 | 2 | 6 | 59177 (45935) | 20253764 | 3905/3910 |
| 7799 | 10400x7792 | 40 | 83900380 | +2863580 | 2 | 4 | 11153 (8927) | 18139026 | 7786/7790 |
| 7800 | 5220x3912 | 40 | 23186880 | +2766240 | 2 | 2 | 51831 (41412) | 18847311 | 3904/3910 |
| 7801 | 10386x7792 | 48 | 95481520 | +14553808 | 2 | 6 | 129421 (88218) | 100598799 | 7788/7790 |
| 7802 | 5220x3912 | 40 | 23189496 | +2768856 | 3 | 5 | 51967 (41503) | 18859920 | 3896/3910 |
| 7803 | 8172x6132 | 48 | 60256171 | +10145467 | 2 | 5 | 197570 (116260) | 70677745 | 6127/6130 |
| 7804 | 5220x3912 | 40 | 23324556 | +2903916 | 3 | 0 | 56309 (44232) | 19843215 | 3907/3910 |

### Panel 3: Extension nine OM-1 Mark II files (`capped_prefix_counts.py` + `motif_block_walk.py`)

| id | Payload | Marker | Complete words | Excess over W*H | Guard24 diff | Res bits | Escapes (raw < 384) | Walk tail bits (at_ref=0) | Body motif=none |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |
| 7262 | 5220x3912 | 40 | 23464746 | +3044106 | 2 | 3 | 244614 (152624) | 21430886 | 3901/3910 |
| 7263 | 8180x6132 | 40 | 54400562 | +4240802 | 3 | 5 | 88417 (60566) | 28460294 | 6106/6130 |
| 7264 | 5220x3912 | 40 | 23500986 | +3080346 | 2 | 3 | 259128 (162405) | 21719836 | 3899/3910 |
| 7265 | 10400x7792 | 40 | 86529615 | +5492815 | 3 | 4 | 40725 (31860) | 36263719 | 7773/7790 |
| 7266 | 5220x3912 | 40 | 23537914 | +3117274 | 1 | 7 | 275154 (171215) | 21969054 | 3898/3910 |
| 7267 | 10386x7792 | 48 | 96629654 | +15701942 | 2 | 5 | 756781 (421662) | 111365537 | 7781/7790 |
| 7268 | 5220x3912 | 40 | 23518820 | +3098180 | 1 | 5 | 274581 (171548) | 21836787 | 3894/3910 |
| 7269 | 8172x6132 | 48 | 61193731 | +11083027 | 3 | 0 | 778341 (419668) | 80138771 | 6124/6130 |
| 7270 | 5220x3912 | 40 | 23489184 | +3068544 | 3 | 3 | 265141 (165448) | 21624556 | 3897/3910 |

## Reproduce

Run from the repository root with `tools/capped_prefix_counts.py` (`b5a0b5d`) and `tools/motif_block_walk.py` (`b94f74c`, HEAD `bf662fe`), passing a JSON index (`INDEX`) built from `samples/manifest.csv` (`{id, name, sha256, licence}`) and verified CC0 files matched by SHA-256:

```sh
python -I -B tools/test_capped_prefix_counts.py
python -I -B tools/test_motif_block_walk.py
python -I -B tools/capped_prefix_counts.py --controls
python -I -B tools/capped_prefix_counts.py --records INDEX --sample 1994 FILE1994 ... --sample 6346 FILE6346
python -I -B tools/capped_prefix_counts.py --records INDEX --sample 7796 FILE7796 ... --sample 7804 FILE7804
python -I -B tools/capped_prefix_counts.py --records INDEX --sample 7262 FILE7262 ... --sample 7270 FILE7270
python -I -B tools/motif_block_walk.py FILE7796 ... FILE7804 FILE7262 ... FILE7270
```
