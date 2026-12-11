# Frozen order-8 transfer differs between two further OM-5 files

Author: @mszyndel
Verified by: @radialmonster
Lead: #362
Variant: unassigned
Builds on: 2026-10-27--mszyndel--frozen-context-om5-transfer
Partial: the original OM-5 control window and its unchanged two-window transfer to two more public OM-5 files

## Claim

On the original 6343 window, the frozen order-8 model again loses to order 0
and beats its shuffled control. With no refitting, the same signs hold on
both tested windows of 6345, whereas on 6346 order 8 beats both comparators
at both offsets. That difference is not a model-wide or causal claim.

## Original evidence

Lead #362 used tools/frozen_bit_context.py at 4aa4d806, training on 1993 and
1995 and scoring one 65536-byte validation window at byte 65536 on 6343.
It reports order-8, order-0 and shuffled order-8 costs of 540436.532,
524344.853 and 581747.144 bits, respectively.

## Verification

Fresh Codex Cloud run at 8446845d154c4c0ae6e584ee44b2584a4ae6b4a0 after
publication, using the files and offsets recorded on the lead before work.
The same scores were independently repeated on another cloud checkout
at bbd1d04 with unchanged measurement sources. Discovery never used
validation data. The order-8 discovery table SHA-256 was
1f395ec3446c96b3c7415e2ff5e6d11ad79684695410315132a1e19584bbdc71
in every run. Five separate 65536-byte validation windows scored with
shuffle seed 298. Each row includes the per-run cost (3076 bits for
order 8, 16 for order 0). Lower scores are better.

| ID | Offset | Order 8 | Order 0 | Shuffled order 8 |
| --- | ---: | ---: | ---: | ---: |
| 6343 | 65536 | 540436.5321 | 524344.8534 | 581747.1437 |
| 6345 | 65536 | 546482.6534 | 524199.7606 | 582873.0503 |
| 6345 | 131072 | 547765.8276 | 524213.4222 | 583305.0430 |
| 6346 | 65536 | 500352.0347 | 524034.6487 | 584321.2187 |
| 6346 | 131072 | 500876.9861 | 524034.5585 | 584459.9006 |

All inputs are public raw.pixls.us CC0, matched to the catalogue and
manifest by full SHA-256. Their newly measured payloads are all
variable-size with TIFF compression tag 1.

| ID and catalogue filename | SHA-256 | Payload | bpp |
| --- | --- | --- | ---: |
| 1993 Olympus - E-M1MarkII - 16bit (4:3).ORF | 0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8 | 5240x3912 | 6.151 |
| 1995 Olympus - E-M1MarkII - 16bit (4:3).ORI | 8af918366ed969c6dddf5a48b8810fec1024858d22c75c5f1ac1a5c750a57a1f | 5240x3912 | 6.154 |
| 6343 OM System - OM-5 - 16bit (4:3).ORF | ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7 | 5240x3912 | 6.936 |
| 6345 OM System - OM-5 - 16bit (4:3).ORI | c8277d133c7ac86c7e4af5787fa06515fef8fe044c1b22209c62704537c48e02 | 5240x3912 | 7.149 |
| 6346 OM System - OM-5 - 16bit (4:3).ORF | ffd47d5924b65abdd8af761665d67705fe028cfd08e5efbc264b64a20830d9f4 | 10400x7792 | 6.445 |

6345 and 6346 were not used in the original lead. They have prior
project exposure. The geometry differs on 6346, and the windows
are not independent captures. Scores are predictive costs, not serialized
sizes, significance estimates, or evidence of a grammar or codec.

## Reproduce

At the pinned revision, let S be a new external scratch directory.
For each FILE identity below use the matching SHA-256 from the table.
The two download commands can acquire additional CC0 files that are
not selected for the measurement.

    python -I -B tools/pixls_samples.py download "$S" --model E-M1MarkII --max 3
    python -I -B tools/pixls_samples.py download "$S" --model OM-5 --max 4
    sha256sum "$S"/1993_* "$S"/1995_* "$S"/6343_* "$S"/6345_* "$S"/6346_*
    python -I -B tools/frozen_bit_context.py --manifest samples/manifest.csv --offset 65536 --bytes 65536 --discovery FILE1993 FILE1995 --validation-offset OFFSET --validation FILE
    python -I -B tools/orf_signature.py FILE1993 FILE1995 FILE6343 FILE6345 FILE6346

Run the scoring command separately for the five file/offset rows above.
