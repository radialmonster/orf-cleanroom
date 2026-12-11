# Frozen E-M1 Mark II contexts transfer across two E-M1 Mark III High Res depth grids

Author: @radialmonster
Verified by: @radialmonster
Lead: #332
Variant: unassigned
Builds on: 2026-10-26--radialmonster--frozen-context-cohort-reproduction
Partial: predeclared two-file High Res transfer grid with three normal-size regression windows

## Claim

An order-8 binary context model trained on two fixed E-M1 Mark II windows beats charged order 0 and literal storage in all 22 prescribed validation windows from two public High Res E-M1 Mark III files. Every exact-count shuffled control loses to both baselines.

## Original evidence

#332 measured frozen model transfer on public E-M1 Mark II inputs using `tools/frozen_bit_context.py`. A subsequent fixed-model depth grid found that normal-size E-M1 Mark III windows could change sign across depths. The present verification fixes the discovery inputs and adds a High Res depth grid.

## Verification

A fresh Cloud run after publication used commit `30607fe7e051dc80dbb6ec424410123cda00f56b`. All seven public raw.pixls.us IDs, names and full SHA-256s matched the pinned CC0 manifest records and actual bytes. Discovery used 65,536 bytes each from IDs 1993 and 1995 at logical payload offset 65,536. The discovery fit selected order 8 in every invocation. Its bit denominator was 1,048,576.

The two High Res inputs use 11 offsets per file. Each window contains 524,288 bits, with a separate 3,076-bit order-8 model charge and 16-bit order-0 charge. Each exact-count shuffle restarts at seed 298. Negative differences favor order 8.

| ID | Geometry | Validation windows | Real O8−O0 range (bits) | Real O8−literal range (bits) | Shuffled O8 loses to both |
| ---: | --- | ---: | ---: | ---: | ---: |
| 3801 | 8200 × 6132 | 11 | −43294.327 to −26756.073 | −43621.532 to −26591.820 | 11/11 |
| 3803 | 10400 × 7792 | 11 | −15431.703 to −10811.953 | −15327.373 to −10628.898 | 11/11 |

The three original normal-size regression windows at 2 MiB also beat both baselines, with O8−O0 of −44527.671 on 3800, −44199.925 on 3802 and −34308.474 on 3804. The shuffled comparison reverses both preferences in all three controls. The grid covers eleven depths in the two High Res files and a single depth in each normal-size control. The result is a charged score comparison on named files. Physical bitstream syntax and performance of a serialized model remain open.

## Reproduce

Verify each input by the public ID and SHA-256 in the pinned manifest. For each of the two High Res files and for each offset 0, 1048576, 1310720, 1572864, 1835008, 2097152, 2359296, 2621440, 2883584, 3145728 and 4194304, run one separate invocation:

```sh
python -I -B tools/frozen_bit_context.py --manifest samples/manifest.csv --offset 65536 --bytes 65536 --discovery FILE1993 FILE1995 --validation FILE --validation-offset OFFSET
```

Use FILE3801 and FILE3803 for the full grid, and FILE3800, FILE3802 and FILE3804 at OFFSET=2097152. Compare the charged order-8 score to charged order 0 and 524,288 literal bits, separately in the real and default seed-298 shuffled results. All inputs are public.
