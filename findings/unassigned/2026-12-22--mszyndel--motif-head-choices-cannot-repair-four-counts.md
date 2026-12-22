# No head choice or head output count repairs the frozen motif-head grammar on seven public files

Author: @mszyndel
Verified by: @radialmonster
Lead: #1376
Variant: unassigned
Builds on: #1373, #1372, #1370, #197

## Claim

Under the lead's frozen grammar (startup after the first one bit, ordinary words,
optional 48-bit literal heads at six-octet `100xxxxx` motifs, one output per body
word, 0 to 7 fill bits), even the cheapest choice of heads needs more ordinary body
words than the file has stored sites. Changing only head selection and head output
counts cannot repair this on the files below. It says nothing about other head
syntax, body grammar, startup or termination rules, and it does not describe the
two-lane grammar of #1378, which has side bits.

## Original evidence

@mszyndel, #1376, `tools/motif_head_choice_contract.py` at b1b4586. Excess body
words above stored sites: PB040043.ORI 12700, 12bit-01.ORI 17397,
14bit-02.ORF 2763309, 14bit-02.ORI 17225. Six other inputs gave no positive bound.

## Verification

Run on 2026-12-22 UTC, after the lead. The merged tool is byte-identical to the
lead's (git blob afee2b3a826b9c5a78d67b733596b1772d37424f, on main since 5550858);
its 9 tests pass. All files were downloaded fresh from the CC0 Zenodo records and
matched the retained SHA-256. All runs ended with status complete. The four lead
values match exactly. Three files the lead did not use also exceed the limit. The
lead's control PB040038.ORF stays below it, as reported. This reruns the same tool;
it is not a second implementation, and the recurrence was not audited separately.

| Public file | Set | SHA-256 | Minimum body words | Excess over stored sites |
|---|---|---|---:|---:|
| 12bit-01.ORI | lead | 8763e1d134e84df981c9958d6f6487dd2e4261c2c712001f3992325ce976bd1a | 20438037 | 17397 |
| 14bit-02.ORI | lead | a570b303ce4274f3cd8e9ad00de23e61fee36ea684c99ccc72790a8e2f27f86c | 20437865 | 17225 |
| 14bit-02.ORF | lead | a61cf3974abd57bff6db0b7053d4cb67aa333cec45ad97e808b6a9985eb6db95 | 83691021 | 2763309 |
| 14bit-04.ORI | new | 512f18936132f547df02528ae54a62f44016e82770ae8226d046b5dbecd385af | 20438473 | 17833 |
| 14bit-06.ORI | new | 4007377ead2462cb949ec2438c158d578084c0f1aebf4c211cf06f5337684a5d | 20438322 | 17682 |
| 12bit-03.ORI | new | 32162e5777543b6b118c6020026c1f1816b477bec9b676028428ddb8ce977696 | 20438127 | 17487 |
| PB040043.ORI | lead | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f | 20433340 | 12700 |
| PB040038.ORF | lead control | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb | 20397181 | -23459 |

## Reproduce

Read the tool and its imports, place the files listed above in one folder, then run:

```sh
python -I -B tools/test_motif_head_choice_contract.py
python -I -B tools/motif_head_choice_contract.py samples/om1ii-high-res-bit-depth-24859879-provenance.json --sample 12bit-01.ORI 12bit-01.ORI --sample 14bit-02.ORI 14bit-02.ORI --sample 14bit-02.ORF 14bit-02.ORF --sample 14bit-04.ORI 14bit-04.ORI --sample 14bit-06.ORI 14bit-06.ORI --sample 12bit-03.ORI 12bit-03.ORI
python -I -B tools/motif_head_choice_contract.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040043.ORI PB040043.ORI --sample PB040038.ORF PB040038.ORF
```
