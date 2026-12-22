# Two-lane adaptive framing consumes exactly W x H words on public compressed payloads

Author: @mszyndel
Verified by: @radialmonster
Lead: #1378
Variant: unassigned
Builds on: #197, #951, #1375, #1376

## Claim

The candidate grammar in lead #1378 (start after the first one bit plus 16 bits; per row, two alternating states reset to k = 4 and run = 0; three side bits per word; a long form with a required marker one; the stated next-k rule) reads exactly stored width times height words from the declared single strip and leaves 0 to 7 one-bits. It holds on the lead's 55 public files and on 87 further public CC0 compressed files the lead did not use. With one or three lanes instead of two it fails on all four comparison files.

This is a framing and count result. It does not give sample values, the meaning of the three side bits, physical rows, a predictor or a variant.

## Original evidence

tools/adaptive_framing_probe.py at 8c1b1ed. 55 of 55 public files pass (43 ORF, 12 ORI): 249,120 rows, 1,640,975,136 words, 61,702 long forms, 29,486 ones below and 28,945 above the marker, 2 long-form magnitudes above 1023. File names, SHA-256 and public sources are in samples/e-m5-mk-ii-dark-338-provenance.json, samples/om3-flat-338-provenance.json, samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json and samples/om1ii-high-res-bit-depth-24859879-provenance.json.

## Verification

Run on 2026-12-22 UTC with Python 3.13 and the same tool as merged at 06263b2 (unchanged from 8c1b1ed). The fresh cohort and pass rule were posted on the lead before the run.

Fresh cohort: every row of samples/manifest.csv at f2464f8 with source pixls, licence CC0 and size class variable, whose SHA-256 is not among the lead's 55. That is 87 files (68 normal, 19 High Res; 48 model names). Every local input matched its manifest SHA-256. raw.pixls.us ids:

241, 1051, 1079, 1084, 1090, 1135, 1173, 1233, 1330, 1331, 1430, 1431, 1723, 1752, 1754, 1759, 1776, 1787, 1788, 1803, 1805, 1993, 1994, 1995, 1996, 1997, 1998, 2150, 2152, 2430, 2533, 2602, 2857, 2978, 3041, 3210, 3331, 3573, 3588, 3800, 3801, 3802, 3803, 3804, 3970, 4126, 4132, 4927, 5099, 5283, 5284, 5285, 5286, 5287, 5449, 5782, 5915, 5980, 6343, 6344, 6345, 6346, 6347, 6946, 7262, 7263, 7264, 7265, 7266, 7267, 7268, 7269, 7270, 7796, 7797, 7798, 7799, 7800, 7801, 7802, 7803, 7804, 8549, 8550, 8552, 8553, 8554

| Measurement | Fresh 87 files | Lead's 55 files, rerun |
|---|---:|---:|
| Files passing | 87 | 55 |
| Candidate rows | 374,888 | 249,120 |
| Words | 2,440,453,232 | 1,640,975,136 |
| Long forms | 3,870,866 | 61,702 |
| Ones one position below the marker | 1,833,694 | 29,486 |
| Ones one position above the marker | 1,733,579 | 28,945 |
| Long-form magnitudes above 1023 | 4,653 | 2 |

The rerun totals equal the lead's totals. Lane controls (1 and 3 lanes) on PA200014.ORF, PB040038.ORF, PB040039.ORF and PB040041.ORF: 0 of 8 pass, each ending in insufficient_budget.

A second integer bit reader written from the lead's grammar text agreed with the tool on pass or fail for all 87 fresh, 55 original and 8 control runs, and on words, end position, fill, long forms and large magnitudes for every passing file. It was written after reading the tool, so it is not a blind implementation, and both use the same strip reader. Its code is in a comment on the lead.

## Reproduce

For the lead's 55 files, put them in one folder with their listed names:

    python -I -B tools/adaptive_framing_probe.py --cohort samples-cc0

For the lane controls add --lanes 1 or --lanes 3 and give the four paths. For the fresh cohort, run from the repository root with the 87 downloaded file paths as arguments:

    import csv, hashlib, sys
    from pathlib import Path
    sys.path.insert(0, "tools")
    from adaptive_framing_probe import measure
    from strip_start_audit import independent_strips
    rows = {r["sha256"]: r for r in csv.DictReader(Path("samples/manifest.csv").read_text(encoding="utf-8").splitlines()) if r["licence"] == "CC0"}
    total = dict(files=0, passed=0, words=0, height=0, escapes=0, ones_below=0, ones_above=0, over_ten_bits=0)
    for name in sys.argv[1:]:
        data = Path(name).read_bytes()
        row = rows[hashlib.sha256(data).hexdigest()]
        geometry, payload = independent_strips(data)
        result = measure(payload, geometry["width"], geometry["height"])
        total["files"] += 1
        if result["status"] == "pass":
            total["passed"] += 1
            for key in ("words", "height", "escapes", "ones_below", "ones_above", "over_ten_bits"):
                total[key] += result[key]
        print(row["pixls_id"], result["status"])
    print(total)
