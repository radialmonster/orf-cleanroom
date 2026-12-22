# Both frozen motif-head count contracts fail on the lead's seven Zenodo files and two more

Author: @mszyndel
Verified by: @radialmonster
Lead: #1372
Variant: unassigned
Partial: seven of the lead's ten files (those on Zenodo); the three PA files are not rerun
Builds on: #1369, #1370, #197, #951

## Claim

On the files below, neither the ordinary capped-k5 contract nor the literal-priority
contract, as frozen in #1372, ends within 0 to 7 bits of the strip end at the
declared stored site count: both leave more bits. This rejects the full stated
contracts, not either local head reading alone, and says nothing about the two-lane
grammar of #1378, which has side bits.

## Original evidence

@mszyndel, #1372, `tools/motif_head_file_contract.py` at 87dd00c, ten public files,
no compatible outcome in twenty file and contract checks.

## Verification

Run on 2026-12-22 UTC, after the lead. The merged tool is byte-identical to the
lead's (git blob 42707be5ccf1f326ad1cb78f3a09de6e3ad398aa); its 6 tests pass. Files
were downloaded fresh from the CC0 Zenodo records and matched the retained SHA-256.
All five figures per file match the lead on its seven Zenodo files. Two files the
lead did not use also fail both contracts. PA200010, PA200012 and PA210010 are
hosted where this session has no access. This reruns the same tool; it is not a
second implementation.

| Public file | Set | SHA-256 | Ordinary excess units | Ordinary bits after N | Priority excess units | Priority bits after N | Heads selected |
|---|---|---|---:|---:|---:|---:|---:|
| 12bit-01.ORF | lead | 7f4bc59cf7fccb6f501dea3602cbf1704be49354cc8531aa875cdcecb3931682 | 13347 | 80579 | 13342 | 80549 | 7677 |
| 12bit-01.ORI | lead | 8763e1d134e84df981c9958d6f6487dd2e4261c2c712001f3992325ce976bd1a | 29509 | 184272 | 29427 | 183728 | 2005 |
| 14bit-02.ORF | lead | a61cf3974abd57bff6db0b7053d4cb67aa333cec45ad97e808b6a9985eb6db95 | 2766510 | 18278015 | 2766249 | 18276264 | 490 |
| 14bit-02.ORI | lead | a570b303ce4274f3cd8e9ad00de23e61fee36ea684c99ccc72790a8e2f27f86c | 29638 | 185342 | 29549 | 184761 | 2054 |
| 14bit-04.ORI | new | 512f18936132f547df02528ae54a62f44016e82770ae8226d046b5dbecd385af | 29876 | 186499 | 29797 | 186022 | 1994 |
| 12bit-03.ORF | new | 3257af0fdbac7cde4a3163e82c83131efd62b14d1fcfa6b8f163bf33dfa851a6 | 69763 | 422858 | 69759 | 422834 | 671 |
| PB040038.ORF | lead | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb | 1 | 11 | 1 | 11 | 3910 |
| PB040043.ORF | lead | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea | 326 | 1960 | 324 | 1948 | 4295 |
| PB040043.ORI | lead | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f | 16958 | 105590 | 16907 | 105270 | 701 |

## Reproduce

Read the tool and its imports, place the files in one folder, then run:

```sh
python -I -B tools/test_motif_head_file_contract.py
python -I -B tools/motif_head_file_contract.py samples/om1ii-high-res-bit-depth-24859879-provenance.json --sample 12bit-01.ORF 12bit-01.ORF --sample 12bit-01.ORI 12bit-01.ORI --sample 14bit-02.ORF 14bit-02.ORF --sample 14bit-02.ORI 14bit-02.ORI --sample 14bit-04.ORI 14bit-04.ORI --sample 12bit-03.ORF 12bit-03.ORF
python -I -B tools/motif_head_file_contract.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF PB040038.ORF --sample PB040043.ORF PB040043.ORF --sample PB040043.ORI PB040043.ORI
```
