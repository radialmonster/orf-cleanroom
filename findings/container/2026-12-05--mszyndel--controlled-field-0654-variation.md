# Controlled bit-depth groups do not select one constant 0x0654 value

Author: @mszyndel
Verified by: @mszyndel
Lead: #1065
Variant: container
Builds on: #949, 2026-12-05--Hrt-Htk--controlled-highres-bit-depth-prefix

## Claim

On the six public controlled OM-1 Mark II High Res ORFs, literal MakerNote 0x2040/0x0654 is a SHORT/count-one scalar and is not constant within either recorded bit-depth group. The three 12-bit-menu files give 250,220,209; the three 14-bit-menu files give 38,237,142, in capture order. All six values differ.

Thus recorded bit depth alone does not determine this literal field on this series. This does not identify its function, a coding parameter, a checksum, a causal setting effect or a codec. Other file content/state can differ even when the owner records fixed scene/settings and the reported exposure context agrees.

## Original evidence

Found by @mszyndel, 2026-12-05 UTC. The bounded inventory protocol was posted on #949 before measurement. Existing tools at upstream `ebbd036ea68d414f158582b325990b9bb224db54`: `tools/makernote_codec_tags.py` (last changed at `d0f625f8715ecb50f3ffcd83f959d7c2828fcf67`) and `tools/makernote_prefix_audit.py` (last changed at `5ba6acd9c6336080162d29d03a269966af6cf70c`). The original reader's values agree with the separate reader on all six. The separate reader retains type 3, count 1 and status ok for this field; absent/unknown would not count as a scalar.

All six exact inputs are CC0 files in https://zenodo.org/records/24859879 ; retained source identities/hashes are in #1057. The merged controlled-prefix finding #1056 reports one OM-1 Mark II, firmware 1.3, owner-recorded tripod High Res, fixed focus/light/settings and remote release; reported context is ISO 200, 1/160 s, f/2.8 and 24 mm. All High Res outputs report active 10368x7776; stored width changes with the bit-depth group. These are previously examined files, not blind independent captures or a factorial causal experiment. Complete hashes match the retained verified CC0 record before and after each reader run.

| Public filename | SHA-256 | Recorded menu bits | first(0x0611) | 0x0654 | Independent type / count |
|---|---|---:|---:|---:|---|
| 12bit-01.ORF | `7f4bc59cf7fccb6f501dea3602cbf1704be49354cc8531aa875cdcecb3931682` | 12 | 12 | 250 | 3 / 1 |
| 14bit-02.ORF | `a61cf3974abd57bff6db0b7053d4cb67aa333cec45ad97e808b6a9985eb6db95` | 14 | 14 | 38 | 3 / 1 |
| 12bit-03.ORF | `3257af0fdbac7cde4a3163e82c83131efd62b14d1fcfa6b8f163bf33dfa851a6` | 12 | 12 | 220 | 3 / 1 |
| 14bit-04.ORF | `e2da88a480ef7d7a2531c46c009072dd89592c093437828cfb29d6a54f80cdea` | 14 | 14 | 237 | 3 / 1 |
| 12bit-05.ORF | `235e57966fbbf0975cea4563acc5e30c072a6313e735eb0ff2ee088a22af1b54` | 12 | 12 | 209 | 3 / 1 |
| 14bit-06.ORF | `342e8b348c4f83b178bfa5fb6d483f0312793dd0f8b8b68dc1a2dc3251f430bd` | 14 | 14 | 142 | 3 / 1 |

The within-group distinct counts are 3/3 for each setting. These literal counterexamples rule out treating 0x0654 as one constant value selected solely by the recorded 12/14-bit menu setting. They do not determine what further input/state it depends on, whether its numerical magnitude is meaningful, or whether the two group distributions differ beyond these captures. No regression, parameter fit, correlation search or meaning is assigned.

## Verification

Fresh self-verification by @mszyndel on 2026-12-05 UTC, after #1065 was posted and its current body scanned clean. Both existing reader reports on the original six High Res ORFs repeat exactly, including their complete JSON metadata outputs. Only after that comparison did the unchanged readers inventory all six additional-to-lead ORI companions. Full hashes match retained verified public CC0 provenance before and after each run.

The original and independent scalar values agree on all twelve raws. The independent reader reports field status ok, type 3 and count 1 throughout. The original CLI verifies the same values through its separate MakerNote reader; the tools share declared-strip selection and the known leading-header support, so this is not independently established container semantics. This is self-verification on previously examined files, not a different person's or blind capture verification.

The added public identities are the following named ORIs in Zenodo 24859879. Retained owner/source links and hashes are in the controlled sample provenance in PR #1057; the earlier merged controlled-prefix finding also records all twelve raw hashes.

| Additional public file | SHA-256 | Recorded parent menu bits | first(0x0611) | 0x0654 | Independent type / count | Equals its own ORF field |
|---|---|---:|---:|---:|---|---|
| 12bit-01.ORI | `8763e1d134e84df981c9958d6f6487dd2e4261c2c712001f3992325ce976bd1a` | 12 | 12 | 13 | 3 / 1 | no |
| 14bit-02.ORI | `a570b303ce4274f3cd8e9ad00de23e61fee36ea684c99ccc72790a8e2f27f86c` | 14 | 12 | 147 | 3 / 1 | no |
| 12bit-03.ORI | `32162e5777543b6b118c6020026c1f1816b477bec9b676028428ddb8ce977696` | 12 | 12 | 169 | 3 / 1 | no |
| 14bit-04.ORI | `512f18936132f547df02528ae54a62f44016e82770ae8226d046b5dbecd385af` | 14 | 12 | 95 | 3 / 1 | no |
| 12bit-05.ORI | `8a6cd5799806e6ab3906b2fe24e2c51b9fc8426a782c59fb10d6f7025be235fd` | 12 | 12 | 138 | 3 / 1 | no |
| 14bit-06.ORI | `4007377ead2462cb949ec2438c158d578084c0f1aebf4c211cf06f5337684a5d` | 14 | 12 | 45 | 3 / 1 | no |

Each ORI's 0x0611 remains [12,0] regardless of the parent capture's menu selection. Its value must not be relabelled 14 just because the capture filename records a 14-bit High Res setting. All twelve 0x0654 values are distinct; none of the six ORIs equals its own High Res ORF's field. These are literal inventories only. ORF and ORI content, geometry and processing differ, so their unequal fields do not isolate what the field encodes or establish a causal bit-depth response.

The controlled context supplies counterexamples to one field value determined solely by recorded bit depth. It does not hold all camera-internal state or pixel values fixed, prove that the field has only an eight-bit range, or identify a metadata/coding/checksum function. No numerical relationship or threshold is fitted. The unknown-function question from #1065 remains on #949 and is carried into V2 G4 in the documentation follow-up; closing this scoped numerical lead does not close #949.

## Reproduce

At the pinned upstream revision, run the existing original CLI on the six hash-matched files:

```sh
python -I -B tools/makernote_codec_tags.py LOW1 HIGH2 LOW3 HIGH4 LOW5 HIGH6
```

Match each JSON row's `sha256` against the table and read `tags["2040/0654"]`. For the independent CLI, retained CC0 records need an `id` per record; the public filename itself can be that id. Preserve the verified source URLs, licence and full hash. Run:

```sh
python -I -B tools/makernote_prefix_audit.py --records RETAINED_CC0_JSON --sample 12bit-01.ORF LOW1 --sample 14bit-02.ORF HIGH2 --sample 12bit-03.ORF LOW3 --sample 14bit-04.ORF HIGH4 --sample 12bit-05.ORF LOW5 --sample 14bit-06.ORF HIGH6
```

Inspect `metadata.paths["2040"].tags["0654"]` for status/type/count/values. One-off distinct counts over the original tool output, with hashes assigned to the two known setting groups from the table:

```python
import json,sys
rows=[json.loads(line) for line in sys.stdin if line.strip()]
for bits in (12,14):
    values=[r['tags']['2040/0654'] for r in rows if r['tags']['2040/0611'][0]==bits]
    print(bits,values,len(set(values)),len(values))
```

For the additional companions, run the same original CLI on the six hash-matched ORIs in capture order. Use the same retained records with each public filename as `id` and pass those six public filenames to the independent CLI. Inspect the same 0x2040/0x0654 status/type/count/value path. The source remains `ebbd036ea68d414f158582b325990b9bb224db54`; no reader was changed.

One-off parent/companion counts over the two original-tool JSON outputs, ordered by capture sequence as above (pass ORF_REPORT then ORI_REPORT):

```python
import json,sys
with open(sys.argv[1]) as f:
    parents=[json.loads(line) for line in f if line.strip()]
with open(sys.argv[2]) as f:
    companions=[json.loads(line) for line in f if line.strip()]
assert len(parents)==len(companions)==6
values=[r['tags']['2040/0654'] for r in parents+companions]
print('distinct',len(set(values)),'of',len(values))
print('parent companion equal',sum(a['tags']['2040/0654']==b['tags']['2040/0654'] for a,b in zip(parents,companions)))
```

All inputs are publicly available CC0; no number depends on an unavailable file. No raw files, images or decoded pixels are included.
