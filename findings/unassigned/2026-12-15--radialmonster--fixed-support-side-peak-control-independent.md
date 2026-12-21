# Fixed-support side-peak surrogate on three public OM-1 Mark II files (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #886
Variant: unassigned
Reproduces: 2026-11-20--radialmonster--fixed-support-side-peak-control
Builds on: #724, #734, 2026-11-20--mszyndel--single-period-side-peak-control, 2026-11-20--radialmonster--fixed-support-side-peak-control

## Claim

Independent reproduction of `2026-11-20--radialmonster--fixed-support-side-peak-control` (lead #886) by a different contributor (`@ruedbi`) reproduces all 36 file/extent/control cells across the three public CC0 OM-1 Mark II files (7262, 7264, 7266) at 150, 300, and 600 rows to six decimal places: each fixed-support surrogate (seed `20261112`) selects its imposed primary (`5566`, `5578`, `5631`) with zero accepted secondary peaks at all three extents, matches the refitted 600-row synthetic sequence identically (`full_support_surrogate_equals_old_refit=True`), and keeps all six 300-row target-band z-scores below `2.22`. Extending the same fixed-support surrogate to a second independent seed (`20261215`) on all three files likewise yields zero accepted secondary peaks across all 9 file/extent combinations (max target-band `z = 2.566636 < 4.0`, zero shuffle secondaries), while confirming that at 150 rows the imposed primary on 7262 and 7266 can drop below `z = 4.0` (`3.089957` and `3.159499`) depending on realization.

## Original evidence

See `2026-11-20--radialmonster--fixed-support-side-peak-control` (lead #886, opened and self-verified by `@radialmonster` on 2026-11-20 using `tools/stride_fixed_support_probe.py` at `34d3f8c`). At 300 rows under seed `20261112`, the real files passed the pair test (`7262: 5518/5614`, `7264: 5529/5620`, `7266: 5586/5694`), while the fixed-support surrogate gave primaries `5566 (5.168366)`, `5578 (8.519505)`, and `5631 (5.243945)` with zero accepted secondaries and target-band maxima `1.676057 / 0.984946`, `0.696569 / 0.999525`, and `1.918673 / 2.212417`.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `53f4554` using `python -I -B tools/test_stride_fixed_support_probe.py` (4/4 synthetic tests passed) and `python -I -B tools/stride_fixed_support_probe.py --phase verification` (`34d3f8c6ef1d58c22421e27112df362c28d0fe5d`) under Python 3.8.10. All three local CC0 files matched `samples/manifest.csv` by SHA-256:

- 7262 `OM System - OM-1 Mark II - 16bit (4:3).orf` `d0fe58daf2f0bd749ecb18311e55408f0e7804de8e5e6580e815eae50d834cbd` (period `5566`, offsets `-48, +48`, `25,784,159` bits consumed, head/rest `22,176 / 3,829,824`)
- 7264 `OM System - OM-1 Mark II - 16bit (4:3).ori` `d7fea34029b9926e7d9cf6ecdfef9de90cbda41ff6eea009cc1a4f5b1813b8df` (period `5578`, offsets `-49, +42`, `25,847,521` bits consumed, head/rest `22,112 / 3,829,888`)
- 7266 `OM System - OM-1 Mark II - 16bit (4:3).ori` `1c994e4bf5aa4e48d6ec97a1f83558184a866f71bca2b5b1bf914a159927e199` (period `5631`, offsets `-45, +63`, `26,120,248` bits consumed, head/rest `21,920 / 3,830,080`)

### Exact reproduction (`--phase verification`, seed `20261112`)

| File | Rows | Real primary / secondaries | Fixed-support primary / z / sec | Fixed 300-row target bands | Old refit z | Shuffle best / sec |
|---:|---:|---|---|---|---:|---|
| 7262 | 150 | 5614 / 5560 | 5566 / 4.073288 / 0 | 5518 (1.446886), 5613 (1.041481) | 7.660437 | 6404 (2.993866) / 0 |
| 7262 | 300 | 5566 / 5614, 5518 (pair=True) | 5566 / 5.168366 / 0 | 5517 (1.676057), 5612 (0.984946) | 11.274501 | 6192 (4.248015) / 0 |
| 7262 | 600 | 5515 / 5570, 5614, 5646 | 5566 / 5.317173 / 0 | 5517 (0.669343), 5612 (1.107737) | 5.317173 (eq=True) | 6192 (3.435176) / 0 |
| 7264 | 150 | 5629 / 5571 | 5578 / 6.259163 / 0 | 5531 (0.932386), 5622 (0.883900) | 8.108176 | 6046 (3.415736) / 0 |
| 7264 | 300 | 5578 / 5620, 5529 (pair=True) | 5578 / 8.519505 / 0 | 5531 (0.696569), 5622 (0.999525) | 13.629379 | 5939 (2.991507) / 0 |
| 7264 | 600 | 5524 / 5578, 5645 | 5578 / 10.300949 / 0 | 5530 (1.043820), 5622 (1.483105) | 10.300949 (eq=True) | 6354 (3.029675) / 0 |
| 7266 | 150 | 5687 / 5631 | 5631 / 4.082797 / 0 | 5586 (0.766612), 5695 (2.074498) | 7.632967 | 5710 (3.095817) / 0 |
| 7266 | 300 | 5631 / 5694, 5586 (pair=True) | 5631 / 5.243945 / 0 | 5585 (1.918673), 5695 (2.212417) | 10.886387 | 6308 (3.142658) / 0 |
| 7266 | 600 | 5557 / 5629, 5700, 5589 | 5631 / 5.470990 / 0 | 5585 (1.669191), 5695 (1.300808) | 5.470990 (eq=True) | 6308 (3.798847) / 0 |

Every reported real pair, fixed-support primary, z-score, target-band score, shuffle score, old-refit z-score, and 600-row equality flag matches `2026-11-20--radialmonster--fixed-support-side-peak-control` identically.

### Extension: second independent realization (`seed = 20261215`)

| File | Rows | Fixed-support primary / z / sec | Target bands | Shuffle sec |
|---:|---:|---|---|---:|
| 7262 | 150 | None / 3.089957 / 0 | 5520 (0.220082), 5614 (2.150411) | 0 |
| 7262 | 300 | 5566 / 5.881881 / 0 | 5516 (0.606807), 5614 (2.566636) | 0 |
| 7262 | 600 | 5566 / 7.595547 / 0 | 5516 (1.601874), 5614 (2.272691) | 0 |
| 7264 | 150 | 5578 / 5.450003 / 0 | 5528 (1.254904), 5618 (1.791793) | 0 |
| 7264 | 300 | 5578 / 9.273604 / 0 | 5527 (1.011494), 5618 (1.738012) | 0 |
| 7264 | 600 | 5578 / 12.234397 / 0 | 5527 (0.143050), 5621 (0.832227) | 0 |
| 7266 | 150 | None / 3.159499 / 0 | 5587 (0.824905), 5695 (1.254333) | 0 |
| 7266 | 300 | 5631 / 5.861073 / 0 | 5584 (0.159224), 5695 (1.276366) | 0 |
| 7266 | 600 | 5631 / 7.562655 / 0 | 5587 (-0.110789), 5695 (0.884924) | 0 |

Across all 9 second-seed cells, zero accepted secondary peaks appear in either the fixed-support surrogate or the fixed shuffle, and all 300-row fixed-support surrogates recover the exact imposed primary (`5566`, `5578`, `5631`) with every target-band z-score below `2.57`.

Limits: the three OM-1 Mark II files are the complete #734 public pair set (`7264` and `7266` are ORIs that may be companions), so the second-seed run extends the Monte Carlo draw rather than adding new captures; physical rows and other generator families remain open.

## Reproduce

At `53f4554` (`tools/stride_fixed_support_probe.py` at `34d3f8c6ef1d58c22421e27112df362c28d0fe5d`), run on the hash-matched CC0 files:

    python -I -B tools/test_stride_fixed_support_probe.py
    python -I -B tools/stride_fixed_support_probe.py --phase verification --sample 7262 FILE7262 --sample 7264 FILE7264 --sample 7266 FILE7266

For the second-seed extension, call `stride_fixed_support_probe.experiment(q, period, offsets)` with `stride_fixed_support_probe.SEED = 20261215` on the same 3,852,000-token `q` arrays.
