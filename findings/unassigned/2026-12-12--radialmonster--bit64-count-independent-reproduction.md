# Independent bit-64 candidate counts reproduce six ORFs and extend to two ORIs

Author: @radialmonster
Verified by: @mszyndel
Lead: #1130
Variant: unassigned
Reproduces: 2026-12-12--radialmonster--pb040038-bit64-capped-count
Builds on: #197, #951, #1051, #1083, #1127

## Claim

A fresh independent-person run reproduces the four original #1130 ORFs and
the two additional High Res comparisons in the self-verified finding.
PB040038.ORF has exactly 20,420,640 complete capped-k5 words from bit 64,
ending at bit 122570915 with five bits containing four ones left. Every
comparison has excess complete words under the same frozen rule.

Two additional ORI companions have 221 and 16,957 excess words. The latter
ends exactly at the strip boundary despite the wrong candidate count.
This verifies candidate accounting, not physical samples, a non-emitting
startup word, a tail convention or a codec.

## Original evidence

Lead #1130 by @radialmonster gives a bounded bit-string count for four
ORFs. Finding `2026-12-12--radialmonster--pb040038-bit64-capped-count`
repeats it using byte lookahead and adds PB040042.ORF and PB040043.ORF.
The two ORIs were not used by that finding; their aggregate exhaustion
counts were subsequently reported in a comment on #1051 and are therefore
additional-file checks, not blind predictions.

The unchanged hypothesis excludes a 39-zero/one marker and one 24-bit
capped word. From bit 64, an ordinary word is q<12 zeros, one and five
suffix bits; twelve zeros instead consume twelve arbitrary raw bits.
Count complete words to the declared strip end and separately record the
endpoint at N=W*H. No offsets, widths or tail rules are fitted.

## Verification

Run by @mszyndel on 2026-12-12 UTC, after the lead was posted and its text
scanned clean. The six-file reproduction finished before the two-file
extension was inspected. All original target endpoints, tail bits/ones,
extra-word flags, and six finding exhaustion counts match exactly.

`tools/bit64_count_audit.py` at `3df5e02` (tool PR #1214) uses the existing
independent TIFF strip reader and a fixed byte-lookahead length table.
This is independent-person reproduction, not an independent container
implementation or a physical validation of the shared candidate grammar.
Four generated tests passed before scoring camera inputs. Known generated
boundaries cover all twelve ordinary unary lengths, two raw escape extremes,
every truncation, mixed tails, deliberately wrong target counts and invalid
startups. The exact-end/wrong-count control distinguishes the two conditions.

Every complete input SHA-256 matched retained CC0 provenance in
`samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json` at `63c2841`.
All eight are public files from Zenodo record 23923547, "OM System OM-3 test
captures". No private input contributes. Each has one declared strip.

| Public file | SHA-256 |
|---|---|
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |
| PB040037.ORF | `101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |
| PB040041.ORF | `49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f` |
| PB040042.ORF | `3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993` |
| PB040043.ORF | `d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea` |
| PB040042.ORI | `739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a` |
| PB040043.ORI | `479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f` |

| File | N | Complete words | Excess | Endpoint at N | Bits/ones left at N | Exhaustion bits/ones left | Bit-40 tail bits at N |
|---|---:|---:|---:|---:|---|---|---:|
| PB040038.ORF | 20420640 | 20420640 | 0 | 122570915 | 5/4 | 5/4 | 11 |
| PB040037.ORF | 20420640 | 20420857 | 217 | 125143241 | 1319/632 | 3/3 | 1325 |
| PB040039.ORF | 20420640 | 20420650 | 10 | 122620243 | 61/32 | 1/1 | 67 |
| PB040041.ORF | 20420640 | 20420833 | 193 | 124590327 | 1169/574 | 3/2 | 1176 |
| PB040042.ORF | 50159760 | 50159767 | 7 | 301032315 | 45/16 | 3/2 | 51 |
| PB040043.ORF | 50159760 | 50160085 | 325 | 301638638 | 1954/843 | 4/3 | 1960 |
| PB040042.ORI | 20420640 | 20420861 | 221 | 124813005 | 1339/651 | 1/1 | 1345 |
| PB040043.ORI | 20420640 | 20437597 | 16957 | 129164953 | 105583/53390 | 0/0 | 105590 |

The six original ORFs retain the published count result. The ORI extension
reinforces that a small or zero terminal fragment does not identify framing.
The bit-40 comparator counts the excluded capped word as word one and
therefore reaches N one continuation word earlier. Physical startup emission,
termination and registered predictor tests remain open under V1 G10/G11.

## Reproduce

Read `tools/bit64_count_audit.py`, its imports and its tests at `3df5e02`
from #1214. Match the public files by full hash. Run calibration first:

```text
python -I -B tools/test_bit64_count_audit.py
python -I -B tools/bit64_count_audit.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF FILE038 --sample PB040037.ORF FILE037 --sample PB040039.ORF FILE039 --sample PB040041.ORF FILE041 --sample PB040042.ORF FILE042 --sample PB040043.ORF FILE043
python -I -B tools/bit64_count_audit.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040042.ORI ORI042 --sample PB040043.ORI ORI043
```

Uppercase placeholders denote verified public input paths. Both camera runs
exited zero with empty stderr. The tool reads samples and prints aggregate
JSON without writing files or producing values or images.
