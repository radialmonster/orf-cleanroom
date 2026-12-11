# Earlier byte boundaries match and exceed the terminal one-run in all 87 public payloads

Author: @radialmonster
Verified by: @radialmonster
Lead: #87
Variant: unassigned
Builds on: 2026-10-21--radialmonster--compressed-tail-full-cohort-reproduction, 2026-12-11--radialmonster--om5-terminal-byte-boundary-reference
Partial: terminal run counts and a complete within-file byte-boundary comparison on the pinned public variable-size cohort

## Claim

Eighty-two of 87 pinned public variable-size ORF/ORI payloads end in one or more one bits. In every file, at least one earlier byte boundary has the same trailing-one run length and at least one has a longer run. The terminal run length therefore lacks within-file specificity on its own.

## Original evidence

#87 reported 82/87 positive terminal runs and a maximum of ten bits, with a subsequent correction to the deduplicated full-run histogram. The prior full-cohort reproduction assessed the terminal counts. The later OM-5 finding compared one held-out file's terminal run with its earlier byte boundaries using `tools/byte_boundary_tail_probe.py`.

## Verification

A fresh Cloud run after the lead, at `30607fe7e051dc80dbb6ec424410123cda00f56b`, used every `source=pixls`, `licence=CC0`, `size_class=variable` entry in the pinned manifest, deduplicated by ID and hash. All 87 public sample names, licence records and full SHA-256s agreed with the published cache and actual bytes. The fixed public cohort is the same size as the original. This run widens the comparison to every earlier byte boundary of all 87 files. All 87 probe records completed successfully.

| Manifest mode | Files | Terminal run range | Positive terminal run | At least one earlier tie | At least one earlier greater |
| --- | ---: | --- | ---: | ---: | ---: |
| Normal | 68 | 0–10 | 63 | 68 | 68 |
| High Res | 19 | 1–8 | 19 | 19 | 19 |
| Total | 87 | 0–10 | 82 | 87 | 87 |

The zero-terminal files are 1431, 2152, 5286, 6345 and 7802 in the pinned manifest. Across all files the earlier maximum ranges from 18 to 29 bits. Of 2,131,664,659 earlier byte boundaries, 210,967,129 tie their own file's terminal length and 182,071,852 exceed it. Those counts pool different files and overlapping bit runs. They are descriptive and leave the last-token endpoint and padding semantics open. No private inputs were used.

## Reproduce

At the pinned commit, select the 87 public files using the manifest filters above and verify public name, CC0 licence and complete file hash for each. Run the existing probe with one `--sample ID PUBLIC_NAME FILE` group per ID, in ascending numeric order, and save the JSON output in scratch as SCREEN. Then print the pooled and file-level totals:

```sh
python -I -B - "$SCREEN" <<'PY'
import json
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    result = json.load(f)
assert not result["errors"]
samples = result["samples"]
assert len(samples) == len({x["sha256"] for x in samples}) == 87
rows = [x["statistics"] for x in samples]
print("positive terminal", sum(x["final_trailing_ones"] > 0 for x in rows))
print("zero-terminal IDs", [x["pixls_id"] for x in samples
                            if x["statistics"]["final_trailing_ones"] == 0])
print("maximum terminal", max(x["final_trailing_ones"] for x in rows))
for k in ("earlier_boundaries", "earlier_equal", "earlier_greater"):
    print(k, sum(x[k] for x in rows), sum(x[k] > 0 for x in rows))
maximums = [max(map(int, x["earlier_boundary_histogram"])) for x in rows]
print("earlier maximum range", min(maximums), max(maximums))
PY
```
