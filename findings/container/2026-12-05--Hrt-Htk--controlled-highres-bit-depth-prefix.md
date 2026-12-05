# Controlled OM-1 II High Res captures repeat the metadata/prefix relation

Author: @Hrt-Htk
Verified by: @mszyndel
Lead: #949
Variant: container
Builds on: 2026-11-24--Hrt-Htk--literal-makernote-prefix-correlation, #829, #302
Partial: claims 1-3 on twelve new public controlled ORF/ORI inputs, including lower-bpp 47-zero High Res examples. Original-cohort counts, universal tag meanings, coded-sample boundaries, legacy layouts and causal separation from stored width/bpp are not verified here.

## Claim

On six alternating 12/14-bit menu-setting OM-1 Mark II tripod High Res
captures and their six ORI companions, the literal #949 metadata/prefix
relations hold on all twelve raws. The three 14-bit High Res ORFs have
47 initial zero bits at 6.962680 to 6.966974 bits per stored site. The three
12-bit High Res ORFs and all six ORIs have 39 initial zero bits.
The recorded setting comparison controls body, active output dimensions and
reported exposure context, but stored width and compressed size also change.
No decoder, framing or causal meaning of an individual field is established.

## Original evidence

Lead #949 reports ImageProcessing 0x0620=3, a fixed thirteen-value block,
first(0x0611)=12/14 with 0x0653=5/6 and literal prefix lengths 39/47.
The original tool is `tools/makernote_codec_tags.py`; this fresh run uses main
at `3daebd4` (tool last changed by #948). The previous partial finding above
records the earlier cohort. Its historical 41 rows are not replayed here.

The new owner-released CC0 dataset is
[Zenodo record 24859879](https://zenodo.org/records/24859879), titled
OM-1 mk II High Res test shots with alternating 12/14 bit-depth.
Its public capture record specifies tripod, tripod High Res, remote release,
constant lighting, manual focus, fixed settings, 80M Fine JPEG and alternating
12/14-bit selection. The owner is the verifier. On 2026-12-05 the public API
licence is cc-zero; all eighteen published file sizes and MD5 checksums match
the retained originals. The twelve raw SHA-256 identities are listed below.
JPEG files are published companions but are not inputs to this measurement.

## Verification

New run by @mszyndel on 2026-12-05 after the release, current issue safety scan
and complete source/import review. The original CLI runs freshly on all twelve
new-to-lead raws. A separate MakerNote reader agrees on every supported field;
a second TIFF reader extracts exactly the same entire payload on every input.
The readers share the unique-largest-declared-strip selection rule. Initial
zeros are counted as literal bits, without assuming any token grammar.

The paired audit at `3bf61b96e4e22d0bf1ea2e68cecd04e74e435da5` (tool PR
#1055) checks complete input hashes against retained CC0 records before
measurement. Its complete fresh report matches the earlier local analysis
exactly, as do the original tool's supported fields, geometry and prefixes.
The files were already examined during intake/private analysis, so this is
not blind validation, an independent session or a new observer of the scene.
It is a different-person reproduction of the lead's literal relations using
new controlled public captures.

All twelve have 0x0620=3 and the fixed block
`0 5 0 2 5 4 3 2 3 4 7 15 12` at 0x0640..0x0649/0x0650..0x0652.
Every input satisfies literal initial zeros = 8*0x0653-1. The 0x0611 fields
are [12,0] or [14,0]; the table prints the first value. The High Res ORFs have
FocusInfo 0x1800=3072/3584 respectively; all ORIs have zero there.

| Public filename | SHA-256 | Payload bytes | Stored dimensions | Bits/stored site | Initial zeros | first(0611) / 0653 |
| --- | --- | ---: | --- | ---: | ---: | --- |
| 12bit-01.ORF | `7f4bc59cf7fccb6f501dea3602cbf1704be49354cc8531aa875cdcecb3931682` | 61243045 | 10400x7792 | 6.045949 | 39 | 12 / 5 |
| 14bit-02.ORF | `a61cf3974abd57bff6db0b7053d4cb67aa333cec45ad97e808b6a9985eb6db95` | 70477662 | 10386x7792 | 6.966974 | 47 | 14 / 6 |
| 12bit-01.ORI | `8763e1d134e84df981c9958d6f6487dd2e4261c2c712001f3992325ce976bd1a` | 16065896 | 5220x3912 | 6.293983 | 39 | 12 / 5 |
| 14bit-02.ORI | `a570b303ce4274f3cd8e9ad00de23e61fee36ea684c99ccc72790a8e2f27f86c` | 16065130 | 5220x3912 | 6.293683 | 39 | 12 / 5 |
| 12bit-03.ORF | `3257af0fdbac7cde4a3163e82c83131efd62b14d1fcfa6b8f163bf33dfa851a6` | 61357689 | 10400x7792 | 6.057267 | 39 | 12 / 5 |
| 14bit-04.ORF | `e2da88a480ef7d7a2531c46c009072dd89592c093437828cfb29d6a54f80cdea` | 70463883 | 10386x7792 | 6.965612 | 47 | 14 / 6 |
| 12bit-03.ORI | `32162e5777543b6b118c6020026c1f1816b477bec9b676028428ddb8ce977696` | 16065978 | 5220x3912 | 6.294015 | 39 | 12 / 5 |
| 14bit-04.ORI | `512f18936132f547df02528ae54a62f44016e82770ae8226d046b5dbecd385af` | 16067103 | 5220x3912 | 6.294456 | 39 | 12 / 5 |
| 12bit-05.ORF | `235e57966fbbf0975cea4563acc5e30c072a6313e735eb0ff2ee088a22af1b54` | 61368792 | 10400x7792 | 6.058363 | 39 | 12 / 5 |
| 14bit-06.ORF | `342e8b348c4f83b178bfa5fb6d483f0312793dd0f8b8b68dc1a2dc3251f430bd` | 70434224 | 10386x7792 | 6.962680 | 47 | 14 / 6 |
| 12bit-05.ORI | `8a6cd5799806e6ab3906b2fe24e2c51b9fc8426a782c59fb10d6f7025be235fd` | 16066976 | 5220x3912 | 6.294406 | 39 | 12 / 5 |
| 14bit-06.ORI | `4007377ead2462cb949ec2438c158d578084c0f1aebf4c211cf06f5337684a5d` | 16066375 | 5220x3912 | 6.294171 | 39 | 12 / 5 |

The six High Res ORFs all report active dimensions 10368x7776; all ORIs
report 5184x3888. All twelve select one strip at 1817600 ending at EOF.
The contexts agree: OM-1 Mark II firmware 1.3, ISO 200, 1/160 s, f/2.8,
24 mm, manual exposure, zero exposure compensation and the same automatic
white-balance selection. Focus, lighting and remote/tripod operation are
owner declarations, not independent measurements of these metadata.

In sequence pairs 01/02, 03/04 and 05/06, High Res payload sizes increase
by 15.078638%, 14.841162% and 14.772055%. The full six-ORI payload range
is only 0.012281% of its minimum; their metadata stays in the 12/5/39 group.
This size stability does not establish identical sensor arrays or illumination.
Among the audited fields, the ORF pairs differ at 0x0611, 0x0653, 0x0654 and
FocusInfo 0x1800; their ORIs differ only at 0x0654. This does not isolate a
meaning for 0x0654 or enumerate every changing field in the files.

The committed manifest reports 8.208 to 8.794 bits/stored site for the four
earlier 47-zero examples 7267/7269/7801/7803. Those entries were read, not
remeasured here. The new lower-bpp examples address that #949 capture gap.
They do not eliminate every bpp-only explanation or separate the stored-width
change from the bit-depth setting. Startup/header/padding semantics, physical
rows, codec parameters and variant membership remain open.

All identities are checked again after measurement. No private-only inputs,
serials, GPS or capture timestamps are included in this finding. No images or
decoded pixel data are committed.
Twenty-seven generated tests pass before the public replay (3 pair/prefix/hash
controls, 7 independent metadata controls and 17 original-reader controls),
including rejection of altered bytes before measurement.

## Reproduce

Use the exact public hashes above. The original tool is on main at `3daebd4`:

```
python -I -B tools/makernote_codec_tags.py LOW1 HIGH2 LOW3 HIGH4 LOW5 HIGH6 ORI1 ORI2 ORI3 ORI4 ORI5 ORI6
```

LOW1/LOW3/LOW5 are the 12bit ORFs, HIGH2/HIGH4/HIGH6 the 14bit ORFs;
ORI1..ORI6 are the matching ORIs in sequence order. At tool commit
`3bf61b96e4e22d0bf1ea2e68cecd04e74e435da5`:

```
python -I -B tools/test_high_res_bit_depth_audit.py
python -I -B tools/high_res_bit_depth_audit.py --pair pair1 LOW1 HIGH2 ORI1 ORI2 --pair pair2 LOW3 HIGH4 ORI3 ORI4 --pair pair3 LOW5 HIGH6 ORI5 ORI6
```

The optional `--records PROVENANCE_JSON` verifies full input hashes using
caller-verified CC0 records; the measured run used this option. Source URLs,
public checksums, SHA-256 records and manifest rows are in the separate sample
and documentation follow-up; this table also makes the finding self-contained.
Only aggregate metadata, geometry, prefix and size comparisons are reproduced.
The existing #949 next steps retain the untested semantics and legacy work.
