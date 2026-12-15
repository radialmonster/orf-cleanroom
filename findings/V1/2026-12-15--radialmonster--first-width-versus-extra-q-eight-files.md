# First-width versus extra-token capped-q profiles across eight above-width public CC0 files

Author: @radialmonster
Verified by: @ruedbi
Lead: #144
Variant: V1
Partial: fixed-stride first-W versus extra S-W capped-q band profiles across rows 0-299, 1000-1299 and 2000-2299 on eight public CC0 files (plus head-32 fixed-phase bands on 6345 and 6347); not stride search, phase refits, physical rows or extra-token semantics
Builds on: #11, #218, #222

## Claim

Using unchanged `tools/token_band_profile.py` (`--head W`, fixed historical prefix strides `S > W`, three 300-row bands starting at nominal rows `0`, `1000`, and `2000`, `q` capped at `40`, zero extra escape bits):

1. Both files of `stats/lead144-first-width-versus-extra-q.json` (`6343` OM-5 at `S = 5472`, `6345` OM-5 ORI at `S = 5533`) reproduce identically across all six band cells (`-0.118941 / -0.003715 / -0.036501`, `z = -16.2400 / -0.3699 / -4.5465` on `6343`; `-0.205803 / -0.004804 / -0.027696`, `z = -29.9323 / -0.6221 / -3.7447` on `6345`), and both files of `stats/lead144-om5-fixed-phase-bands.json` (`6345` and `6347` at `--head 32`) reproduce identically across all twelve band cells.
2. Extending the exact `--head W` comparison to six additional above-width public CC0 files across four bodies and both normal and High Res modes (`6347` OM-5, `6344` OM-5 High Res, `8549` OM-5 Mark II, `5283` OM-1, `7262` OM-1 Mark II, `7796` OM-3; 24 band cells total) shows:
   - In band `0` (rows `0–299`), `7/8` files — every file with a strong prefix head-32 peak — have a strongly higher capped-`q` mean in the extra `[W, S)` tail than in the first `[0, W)` positions (`mean_head_minus_rest` from `-0.240108` to `-0.061707`, `z` from `-29.9323` to `-4.4233`, largest magnitude on OM-1 Mark II `7262` at `-0.240108`, `z = -10.3926`), while low-peak OM-3 `7796` is near zero (`+0.003706`, `z = +0.5417`).
   - In later fixed-phase bands (`1000–1299` and `2000–2299`), the negative `[0, W) - [W, S)` contrast collapses toward zero and reverses sign on `8/16` later cells (`15/24` negative cells overall across the eight files), consistent with fixed-phase drift diluting the band-0 alignment.

Positive tail `q` sums in all 24 cells exclude an all-`q=0` extra-token region under this candidate parse, while leaving suffix values, constant-byte padding, header/field semantics, and physical row boundaries unresolved.

## Original evidence

Lead `#144` (by `@radialmonster`, 2026-10-21) reported file-specific above-width candidate strides `S > W` on busy bodies and asked what distinguishes the extra `S - W` tokens from the first `W` tokens. Two subsequent unverified `stats/` reports measured `tools/token_band_profile.py` at `f3ab6f0d7247cc4f4be6daa84cc0b69b92c0c750`:
- `stats/lead144-first-width-versus-extra-q.md` / `.json`: `--head 5240` on `6343` (`S = 5472`) and `6345` (`S = 5533`), finding the extra `[W, S)` tail has a higher capped-`q` mean than `[0, W)` in all six cells (`z = -16.24` and `-29.93` in band `0`).
- `stats/lead144-om5-fixed-phase-bands.md` / `.json`: `--head 32` on `6345` (`S = 5240, 5533`) and `6347` (`S = 5240, 5540`), showing strong band-0 above-width contrasts (`z = +14.30` and `+12.94`) weakening sharply in bands `1000` and `2000`.

## Verification

Independent run by `@ruedbi` on 2026-12-15 UTC (Windows, Python 3.8, `python -I -B`, repo `main` HEAD `b18bb9f`, `tools/token_band_profile.py` unchanged since `f3ab6f0d7247cc4f4be6daa84cc0b69b92c0c750`). All eight public CC0 files matched their `samples/manifest.csv` SHA-256 digests before running. `python -I -B tools/test_token_band_profile.py` passed (`rc = 0`). All 24 `--head W` cells and all 12 `--head 32` cells completed `300/300` rows with `0` shortfall and finite scores.

### Complete eight-file `[0, W)` versus `[W, S)` table (`tools/token_band_profile.py --head W`)

Each band cell reports `first-W mean / tail mean (contrast, signed mean/SE, escapes)`:

| Group | Public ID and name | SHA-256 | `W`, `S` (`S-W`) | Band `0` (`0–299`) | Band `1000` (`1000–1299`) | Band `2000` (`2000–2299`) |
| --- | --- | --- | --- | --- | --- | --- |
| orig | 6343, OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | 5240, 5472 (232) | `0.562812 / 0.681753 (-0.118941, z=-16.2400, esc=211)` | `0.625509 / 0.629224 (-0.003715, z=-0.3699, esc=166)` | `0.632206 / 0.668707 (-0.036501, z=-4.5465, esc=150)` |
| orig | 6345, OM System - OM-5 - 16bit (4:3).ORI | `c8277d133c7ac86c7e4af5787fa06515fef8fe044c1b22209c62704537c48e02` | 5240, 5533 (293) | `0.630841 / 0.836644 (-0.205803, z=-29.9323, esc=792)` | `0.719349 / 0.724152 (-0.004804, z=-0.6221, esc=689)` | `0.740723 / 0.768419 (-0.027696, z=-3.7447, esc=805)` |
| ext | 6347, OM System - OM-5 - 16bit (4:3).ORI | `062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9` | 5240, 5540 (300) | `0.638410 / 0.822978 (-0.184567, z=-22.4479, esc=894)` | `0.729440 / 0.739267 (-0.009827, z=-1.1126, esc=744)` | `0.753706 / 0.755133 (-0.001427, z=-0.1859, esc=789)` |
| ext | 6344, OM System - OM-5 - 16bit (4:3).ORF | `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512` | 8200, 8365 (165) | `0.305138 / 0.434020 (-0.128882, z=-17.5729, esc=70)` | `0.369485 / 0.378545 (-0.009061, z=-0.6217, esc=77)` | `0.350443 / 0.350040 (+0.000403, z=+0.0376, esc=54)` |
| ext | 8549, OM System - OM-5 Mark II - 16bit (4:3).ORF | `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` | 5240, 5327 (87) | `0.523006 / 0.584713 (-0.061707, z=-4.4233, esc=128)` | `0.679593 / 0.675747 (+0.003846, z=+0.2711, esc=575)` | `0.791950 / 0.792452 (-0.000502, z=-0.0371, esc=917)` |
| ext | 5283, OM System - OM-1 - 16bit (4:3).ORF | `bf2eef6becc0851e48231617c3e2eac27a2cdb44c75b93035c561d837952c18b` | 5220, 6010 (790) | `0.950728 / 1.034696 (-0.083968, z=-5.1814, esc=2212)` | `0.908749 / 0.908160 (+0.000589, z=+0.0626, esc=1706)` | `1.025936 / 1.009409 (+0.016526, z=+1.9028, esc=2688)` |
| ext | 7262, OM System - OM-1 Mark II - 16bit (4:3).orf | `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` | 5220, 5566 (346) | `0.721106 / 0.961214 (-0.240108, z=-10.3926, esc=6317)` | `1.028400 / 1.027206 (+0.001194, z=+0.0351, esc=11880)` | `1.159577 / 1.159355 (+0.000223, z=+0.0076, esc=11626)` |
| ext | 7796, OM System - OM-3 - 16bit (4:3).ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | 5220, 5581 (361) | `1.048868 / 1.045162 (+0.003706, z=+0.5417, esc=3460)` | `0.917629 / 0.913287 (+0.004342, z=+0.2797, esc=2834)` | `0.780436 / 0.778892 (+0.001544, z=+0.0912, esc=1313)` |

### Exact reproduction of `stats/lead144-om5-fixed-phase-bands.json` (`--head 32`, `6345` and `6347`)

All twelve cells matched `stats/lead144-om5-fixed-phase-bands.md` to every printed decimal (`band 0 / band 1000 / band 2000`):
- `6345` `S = 5240`: contrast `+0.025127528 / -0.033417179 / +0.009812308`, `z = +0.993294208 / -1.616187272 / +0.549599515`, escapes `743 / 695 / 703`.
- `6345` `S = 5533`: contrast `+0.237551279 / -0.011125667 / +0.022105223`, `z = +14.295562871 / -0.595266612 / +1.161438587`, escapes `792 / 689 / 805`.
- `6347` `S = 5240`: contrast `-0.001207277 / +0.023912890 / +0.014485727`, `z = -0.048721789 / +1.233694095 / +0.811921694`, escapes `846 / 728 / 720`.
- `6347` `S = 5540`: contrast `+0.239122110 / +0.034498381 / +0.028778670`, `z = +12.943125414 / +1.717435427 / +1.501046608`, escapes `894 / 744 / 789`.

Limitations: `q` is capped at 40 and suffix bits are not examined; `S` values are historical prefix candidates rather than independently established row lengths; fixed-phase bands can suffer phase drift; all eight files are previously studied public CC0 captures; and signed mean/SE is descriptive without calibrated significance.

## Reproduce

At repo commit `b18bb9f` (`tools/token_band_profile.py` unchanged since `f3ab6f0d7247cc4f4be6daa84cc0b69b92c0c750`), run the unit tests and CLI on the eight hash-verified public CC0 files listed above:

```sh
python -I -B tools/test_token_band_profile.py
python -I -B tools/token_band_profile.py --sample ID PUBLIC_NAME SHA256 FILE --stride S --head W
python -I -B tools/token_band_profile.py --sample 6345 "OM System - OM-5 - 16bit (4:3).ORI" c8277d133c7ac86c7e4af5787fa06515fef8fe044c1b22209c62704537c48e02 FILE6345 --stride 5240 --stride 5533
python -I -B tools/token_band_profile.py --sample 6347 "OM System - OM-5 - 16bit (4:3).ORI" 062c4934ae9ab7595a45b56e2ad36a5ca05d75a8bed64f6d18cc88f9006ac9a9 FILE6347 --stride 5240 --stride 5540
```
