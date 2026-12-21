# Independent reproduction of motif escape-support audit

Author: @radialmonster
Verified by: @ruedbi
Lead: #990
Variant: unassigned
Reproduces: 2026-11-25--radialmonster--motif-escape-support-reproduction
Builds on: #197, #951, #976, #988

## Claim

Independent verification by @ruedbi reproduces `2026-11-25--radialmonster--motif-escape-support-reproduction` (lead #990) identically on both E-M1 Mark II windows `[40, 12580840)` (`pitch = 31452`, `tolerance = 314`, `target_words = 5234`): 1993 has 443 literal motifs, 147 directed near-pitch edges, and 0 flanked runs (`no_run_bearing_edge`); 1997 has 459 motifs, 33 edges, and 0 flanked runs (`no_run_bearing_edge`). Extending `measure()` to four additional 5240-wide bodies yields `no_run_bearing_edge` on E-M5 Mark III 3588 (468 motifs, 39 edges, 0 runs) and `no_motif_edge` on E-M1 Mark III 3800 (90 motifs, 0 edges, 3 runs), while OM-5 6343 (`37` run-bearing edges, `29` with completed capped escapes, `44` capped escapes) and OM-5 Mark II 8549 (`4` run-bearing edges, `4` with completed capped escapes) do reach `status = escape_support`; on all 41 supported edges across 6343 and 8549, neither literal nor capped k=5 traversal meets the combined endpoint-and-`5234`-word criterion (`joint_success = {"00": 37}` and `{"00": 4}`).

## Original evidence

In `2026-11-25--radialmonster--motif-escape-support-reproduction` (self-verified by @radialmonster), `tools/motif_escape_support.py` scanned window `[40, 12580840)` on E-M1 Mark II 1993 and 1997, finding zero flanked >=12-zero runs (`1 0{12,} 1`) in either window.

## Verification

On 2026-12-15 UTC, @ruedbi independently audited and ran `tools/test_motif_escape_support.py` (passed, exit 0) and `tools/motif_escape_support.py` at repo commit `2ace92d2c6a39f56347441e40919754b2d8bc543` (tool SHA-256 `0834a7a09c881a509f441cfb0ac56af733f0b8cdda1b9c15369d028e3f5a50de`) under Python 3.8.10 (`python -I -B`) on locally SHA-256-verified CC0 files matching `samples/manifest.csv`.

Both original E-M1 Mark II files matched identically, and four additional 5240-wide bodies were evaluated with the same `measure(payload, width=5240, em5=False)` call:

| Stage | Public ID (model) | SHA-256 | Motifs | Eligible edges | Window flanked runs | Run-bearing edges | Edges w/ capped escape | Exact endpoint (lit/cap) | Endpoint + 5234 words (lit/cap) | Status |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| original | 1993 (E-M1MarkII) | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` | 443 | 147 | 0 | 0 | 0 | - | - | `no_run_bearing_edge` |
| original | 1997 (E-M1MarkII) | `89138ccc958509ca1beb7028452400ab7f42061c0fc56e35c8a7d7a4a808dd0a` | 459 | 33 | 0 | 0 | 0 | - | - | `no_run_bearing_edge` |
| extension | 3588 (E-M5MarkIII) | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` | 468 | 39 | 0 | 0 | 0 | - | - | `no_run_bearing_edge` |
| extension | 3800 (E-M1MarkIII) | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` | 90 | 0 | 3 | 0 | 0 | - | - | `no_motif_edge` |
| extension | 6343 (OM-5) | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` | 1266 | 43 | 665 | 37 | 29 | 5 / 5 | 0 / 0 | `escape_support` |
| extension | 8549 (OM-5MarkII) | `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` | 243 | 11 | 391 | 4 | 4 | 0 / 0 | 0 / 0 | `escape_support` |

Details on the two `escape_support` extensions:
- `6343` (`OM System - OM-5 - 16bit (4:3).ORF`): `completed_escapes = 44` (`escapes_at_supported_run_start = 21`), `joint_endpoint = {"00": 32, "11": 5}` (`suffix_overrun = 27`, `stop_overrun = 5`, `exact_end = 5` on both literal and capped), `joint_success = {"00": 37}`.
- `8549` (`OM System - OM-5 Mark II - 16bit (4:3).ORF`): `completed_escapes = 4` (`escapes_at_supported_run_start = 0`), `joint_endpoint = {"00": 4}` (`suffix_overrun = 4` on both), `joint_success = {"00": 4}`.

Additional extension public names (all verified CC0 in `samples/manifest.csv`):
- 3588: `Olympus - E-M5MarkIII - 16bit (4:3).ORF`
- 3800: `Olympus - E-M1MarkIII - 16bit (4:3).ORF`

These candidate-motif comparisons do not establish physical row boundaries, word framing, variant membership, or true escape grammar.

## Reproduce

Read `tools/motif_escape_support.py` at commit `2ace92d2c6a39f56347441e40919754b2d8bc543`, verify local CC0 files by SHA-256 against `samples/manifest.csv`, and run:

```sh
python -I -B tools/test_motif_escape_support.py
python -I -B tools/motif_escape_support.py --sample FILE1993
python -I -B tools/motif_escape_support.py --repeat --sample FILE1997
```

For the four additional 5240-wide bodies, call `motif_escape_support.measure(payload, 5240, False)` on hash-verified copies of 3588, 3800, 6343, and 8549.
