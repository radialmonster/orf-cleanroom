# Independent reproduction of combined preview locator 104-file cohort

Author: @mszyndel
Verified by: @ruedbi
Lead: #946
Variant: container
Reproduces: 2026-11-22--mszyndel--combined-preview-locator-cohort
Builds on: #155, #938, #924, #920, #438

## Claim

Independent verification by @ruedbi reproduces `2026-11-22--mszyndel--combined-preview-locator-cohort` (lead #946) across the complete frozen 104-file public CC0 roster (`efa234dec110ced00a181296cb3ac316f4aee695aa6741e1d372c29c23accbf0`): the unchanged fixed `OM SYSTEM` metadata rule adds 34 exact scanner matches (all 3200x2400 at offset 52224) to the historical Olympus rule's 55 matches, giving 89/104 combined exact matches with zero valid-result disagreements, 3 retained envelope contradictions (792, 1432, 2431), and 12 combined metadata unknowns (4 with valid scanner previews and 8 without).

## Original evidence

In `2026-11-22--mszyndel--combined-preview-locator-cohort` (self-verified by @mszyndel), `tools/om_system_preview_cohort.py` ran discovery on 96 roster files (Olympus 55/2/32/7, OM SYSTEM 28/0/61/7, Combined 83/2/4/7) and verification on all 104 files after exact 96-row replay (adding reserved 1432, 5284, 5424, 6347, 6946, 7269, 7803, 8553; Combined 89/3/4/8).

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/om_system_preview_cohort.py` at repo commit `4cb6015742b910b66143e050c93f0a9d268b92e7` (tool SHA-256 `150c98dfa997bfa752c5d2b7303ca765f34b04de7ea4787c9a5d8ff692ed1708`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 copies of all 104 files in the `#438` roster. All 96 discovery and all 104 full-cohort input gates passed (`input_counts = {'ok': 96}` and `{'ok': 104}`). (This lead already evaluates every file of the fixed 104-file `#438` cohort; the top-level stdout SHA-256 differs only because `config.manifest_sha256` embeds the current `samples/manifest.csv`, while every per-file outcome and aggregate table matches identically.)

Discovery (96 files) counts matched identically:
- Historical Olympus: 55 exact matches, 2 contradictions, 32 metadata-unknown/scanner-ok, 7 metadata-unknown/scanner-unknown.
- Fixed OM SYSTEM: 28 exact matches, 0 contradictions, 61 metadata-unknown/scanner-ok, 7 metadata-unknown/scanner-unknown.
- Combined: 83 exact matches, 2 contradictions, 4 metadata-unknown/scanner-ok, 7 metadata-unknown/scanner-unknown.

Full verification (104 files, after exact 96-row replay) matched every published count and ID set identically:

| Full-cohort method | Exact matches | Metadata contradictions | Metadata unknown, scanner valid | Metadata unknown, scanner unknown |
|---|---:|---:|---:|---:|
| Historical Olympus | 55 | 3 | 38 | 8 |
| Fixed OM SYSTEM | 34 | 0 | 62 | 8 |
| Combined | 89 | 3 | 4 | 8 |

All eight reserved inputs matched identically:

| Reserved ID | Combined result | Scanner offset | Scanner length | Scanner dimensions |
|---:|---|---:|---:|---|
| 1432 | `candidate_contradiction` (`olympus`) | 196608 | 1052054 | 3200x2400 |
| 5284 | Exact match (`om_system`) | 52224 | 952389 | 3200x2400 |
| 5424 | `no_supported_layout`; scanner `no_preview` | unavailable | unavailable | unavailable |
| 6347 | Exact match (`om_system`) | 52224 | 986721 | 3200x2400 |
| 6946 | Exact match (`om_system`) | 52224 | 973462 | 3200x2400 |
| 7269 | Exact match (`om_system`) | 52224 | 903991 | 3200x2400 |
| 7803 | Exact match (`om_system`) | 52224 | 886784 | 3200x2400 |
| 8553 | Exact match (`om_system`) | 52224 | 912347 | 3200x2400 |

All 34 OM SYSTEM matches (`5283..5287, 6343..6347, 6946, 7262..7270, 7796..7804, 8549, 8550, 8552..8554`), all 3 retained contradictions (`792, 1432, 2431`), and all 12 combined unknowns (`780, 1799, 1800, 2151, 2420, 2878, 3438, 3540, 3624, 5424, 5491, 8609`) reproduced exactly, with zero valid-result disagreements. Official tag semantics and physical preview-to-raw registration remain open.

## Reproduce

Read `tools/om_system_preview_cohort.py` at commit `4cb6015742b910b66143e050c93f0a9d268b92e7`, verify all 104 CC0 files by SHA-256 against `samples/manifest.csv` and the `#438` roster, and run:

```sh
python -I -B tools/om_system_preview_cohort.py --phase discovery --inventory RECORDS_JSON --corpus CORPUS_DIR --manifest samples/manifest.csv --roster findings/container/2026-10-27--radialmonster--capture-metadata-104-cohort.md > disc946.json
python -I -B tools/om_system_preview_cohort.py --phase verification --frozen disc946.json --inventory RECORDS_JSON --corpus CORPUS_DIR --manifest samples/manifest.csv --roster findings/container/2026-10-27--radialmonster--capture-metadata-104-cohort.md > verif946.json
```
