# Controlled High Res files exclude fixed k6 one-word-per-site coding

Author: @mszyndel
Verified by: @mszyndel
Lead: #1060
Variant: unassigned
Builds on: #949, #951, #1051, 2026-12-05--Hrt-Htk--controlled-highres-bit-depth-prefix

## Claim

The three public controlled 14-bit-menu OM-1 Mark II High Res ORFs cannot
supply one candidate word per reported active site with fixed suffix width
k=6, q<12 ordinary prefix coding, and twelve-zero escapes followed by either
12 or 14 raw bits. The entire declared payload, even before deductions for
borders or other fields, lacks the seven bits per active site required by
that model. A fresh self-verification reproduces all three original budgets;
nine additional-to-lead 12-bit ORF/ORI controls also have negative budgets.

This is a conditional exclusion, not a decoder or a physical word/site map.
It does not interpret 0x0653 as a suffix width, identify actual k, infer a
parameter change between the settings, or rule out adaptive parameters,
multi-site/run coding or other mappings. A nonnegative budget would be a
necessary condition only and would not validate a grammar.

## Original evidence

Lead #1060 was posted by @mszyndel on 2026-12-05 UTC, after the fixed protocol
was posted on #949. Tool PR #1059, source
`d7530fa2976d3ba123cd2903d0fae0fd7d0de265`, adds
`tools/bit_depth_grammar_probe.py`. The initial three numerical inputs to the
lead were 14bit-02.ORF, 14bit-04.ORF and 14bit-06.ORF. Their signed active
budgets were -529728, -639960 and -877232 bits respectively, all reproduced
below.

All inputs are the named CC0 raw files in
[Zenodo record 24859879](https://zenodo.org/records/24859879). Their complete
SHA-256 identities are listed below. Retained public provenance and manifest
rows are in PR #1057. The earlier merged container finding above reports
the stored/active dimensions, literal startup and paired capture context.
The six High Res ORFs report active 10368x7776 and their six ORIs 5184x3888;
these are declared metadata dimensions, not independently established sensor
coordinates. Active dimensions are explicit tool arguments, not guessed
from bit depth or fitted to close a budget.

The owner records one OM-1 Mark II, firmware 1.3, tripod High Res, fixed
focus/light/settings, remote release, ISO 200, 1/160 s and f/2.8, alternating
12/14-bit menu selections. This is one previously examined scene/session,
not six independent scenes, blind capture validation or a different observer.

## Verification

Fresh run by @mszyndel on 2026-12-05 UTC after the lead was posted and its
current text scanned clean. This is explicitly self-verification using the
unchanged source, not an independent person's reproduction.

First, all three original 1 MiB-prefix reports were rerun and matched exactly,
including every fixed grammar's counts and full-payload budgets. Next, the
unchanged predeclared 2 MiB run repeated those three and added the three
paired 12-bit High Res ORFs plus all six ORIs. Those nine were not numerical
inputs to the published lead, but were previously examined privately in the
parent investigation and are not blind holdouts. Full hashes match retained
CC0 provenance before and after each run. All twelve select one strip.

A separate TIFF reader recomputed declared payload sizes and freshly read
MakerNote 0x2040/0x0614 and 0x0615 through `makernote_prefix_audit.metadata`.
Every active dimension, literal startup count and exact integer budget agrees
with the probe. The TIFF readers share the unique-largest-declared-strip
selection rule; this does not establish coded-sample origins or semantics.
All five synthetic grammar tests pass, including every truncation of
constructed ordinary/escape words, the strict floor boundary and the
distinction between parsed-prefix counts and whole-payload budgets.

### Fixed assumptions and proof

The start is immediately after the literal leading zero-run and one: 48 bits
on the three 14-bit ORFs, 40 bits on the other nine. An ordinary word costs
q+1+k bits with q>=0, hence at least seven when k=6. An escape costs 12+D,
24 or 26 bits, also at least seven. The two fixed escape widths therefore
share the same minimum budget. No codeword value or pixel is decoded.

For declared payload P bits, startup M bits, and reported dimensions w by h,
the signed budget is B=P-M-7*w*h. If B<0, one such word for every reported
site cannot fit in the payload. This is exact integer arithmetic, with no
statistical threshold. All three original files have 80621568 reported
active sites, requiring 564350976 bits before startup. Even omitting the
startup deduction leaves each below that requirement; spending any further
bits on headers or borders cannot rescue the model.

### Reproduced originals and additional-file controls

"Original" marks the three numerical inputs to #1060. Other rows are the
new-to-lead verification controls. Each 2 MiB run has the same budgets as its
1 MiB report; only the descriptive prefix candidate counts grow. The budget
uses the entire declared payload, not the parsed prefix.

| Public file | SHA-256 | Scope | Stored dimensions | Reported active dimensions | Payload bits | Stored budget B | Active budget B |
|---|---|---|---|---|---:|---:|---:|
| 12bit-01.ORF | `7f4bc59cf7fccb6f501dea3602cbf1704be49354cc8531aa875cdcecb3931682` | Added control | 10400x7792 | 10368x7776 | 489944360 | -77313280 | -74406656 |
| 12bit-01.ORI | `8763e1d134e84df981c9958d6f6487dd2e4261c2c712001f3992325ce976bd1a` | Added control | 5220x3912 | 5184x3888 | 128527168 | -14417352 | -12560616 |
| 14bit-02.ORF | `a61cf3974abd57bff6db0b7053d4cb67aa333cec45ad97e808b6a9985eb6db95` | Original | 10386x7792 | 10368x7776 | 563821296 | -2672736 | -529728 |
| 14bit-02.ORI | `a570b303ce4274f3cd8e9ad00de23e61fee36ea684c99ccc72790a8e2f27f86c` | Added control | 5220x3912 | 5184x3888 | 128521040 | -14423480 | -12566744 |
| 12bit-03.ORF | `3257af0fdbac7cde4a3163e82c83131efd62b14d1fcfa6b8f163bf33dfa851a6` | Added control | 10400x7792 | 10368x7776 | 490861512 | -76396128 | -73489504 |
| 12bit-03.ORI | `32162e5777543b6b118c6020026c1f1816b477bec9b676028428ddb8ce977696` | Added control | 5220x3912 | 5184x3888 | 128527824 | -14416696 | -12559960 |
| 14bit-04.ORF | `e2da88a480ef7d7a2531c46c009072dd89592c093437828cfb29d6a54f80cdea` | Original | 10386x7792 | 10368x7776 | 563711064 | -2782968 | -639960 |
| 14bit-04.ORI | `512f18936132f547df02528ae54a62f44016e82770ae8226d046b5dbecd385af` | Added control | 5220x3912 | 5184x3888 | 128536824 | -14407696 | -12550960 |
| 12bit-05.ORF | `235e57966fbbf0975cea4563acc5e30c072a6313e735eb0ff2ee088a22af1b54` | Added control | 10400x7792 | 10368x7776 | 490950336 | -76307304 | -73400680 |
| 12bit-05.ORI | `8a6cd5799806e6ab3906b2fe24e2c51b9fc8426a782c59fb10d6f7025be235fd` | Added control | 5220x3912 | 5184x3888 | 128535808 | -14408712 | -12551976 |
| 14bit-06.ORF | `342e8b348c4f83b178bfa5fb6d483f0312793dd0f8b8b68dc1a2dc3251f430bd` | Original | 10386x7792 | 10368x7776 | 563473792 | -3020240 | -877232 |
| 14bit-06.ORI | `4007377ead2462cb949ec2438c158d578084c0f1aebf4c211cf06f5337684a5d` | Added control | 5220x3912 | 5184x3888 | 128531000 | -14413520 | -12556784 |

The exclusion also holds on all nine added controls, so it is broader than
the 14-bit-menu subset and does not establish a setting-specific rule. The
k=5 minimum budgets are positive on all twelve, but this does not demonstrate
that any fixed k=5 candidate grammar is correct. The probe's unrestricted
prefix counts and separately recorded strict escape-floor failures are
auxiliary diagnostics; no framing or escape syntax is verified from them.

Remaining questions from #1060 are carried into V2 G1/G3/G4 and V1 G6 by the
follow-up documentation PR: test other publicly documented captures/scenes
and resolutions, and separately justify any adaptive-width, multi-site or
changed-origin alternative. These are open questions, not solutions inferred
from a passed count or this arithmetic exclusion.

## Reproduce

At tool source `d7530fa2976d3ba123cd2903d0fae0fd7d0de265` (PR #1059), match
the public CC0 file by its full hash above. For each High Res ORF use:

```sh
python -I -B tools/bit_depth_grammar_probe.py --prefix-bytes 1048576 --active 10368 7776 --sample PUBLIC_NAME SHA256 FILE
python -I -B tools/bit_depth_grammar_probe.py --prefix-bytes 2097152 --active 10368 7776 --sample PUBLIC_NAME SHA256 FILE
```

For each ORI substitute `--active 5184 3888`. The arguments are the reported
metadata dimensions from the earlier container finding, not fitted geometry.
Read `payload_bits`, `marker_bits`, `stored_dimensions`,
`caller_active_dimensions` and both k=6 hypotheses' signed budgets.
Both escape widths must give the same budgets at both prefix lengths.
The following one-off check reads a JSON line from the tool on stdin and
recomputes those integers without using its budget function:

```python
import json,sys
r=json.loads(sys.stdin.readline())
for h in r['hypotheses']:
    if h['k'] != 6:
        continue
    for dims,key in ((r['stored_dimensions'],'stored_minimum_budget_bits'),
                     (r['caller_active_dimensions'],'active_minimum_budget_bits')):
        exact=r['payload_bits']-r['marker_bits']-7*dims[0]*dims[1]
        assert exact==h[key]
        print(r['name'],h['escape_raw_bits'],key,exact)
```

All numbers use public CC0 files. No raw files, images, pixel arrays or
unavailable-input measurements are part of this finding.
