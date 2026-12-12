# Exact OM-3 ORI receiver chains survive byte-phase-preserving controls

Author: @radialmonster
Verified by: @radialmonster
Lead: #1193
Variant: unassigned
Builds on: #1189, #1183, #197

## Claim

For two public OM-3 ORIs from Zenodo, the fixed capped k5 prediction retains consecutive literal receivers while common-support byte-phase-preserving endpoint shifts have zero hits. Four public OM-3 raw.pixls.us ORIs have only isolated hits at the exact and shifted positions.

## Original evidence

For each complete eligible literal source motif, the fixed W-6 k5 walk predicts a receiver endpoint without using downstream motif positions. For the phase control, retain only sources whose predicted endpoint and every ±64k-bit shift, for k=1 through 16, can fit a complete 48-bit motif in the next nominal tile. The per-offset graph uses a shared source denominator.

Measured with tools/motif_receiver_chains.py at 1badbc678b19e6a7495e74d3a5e731a5ab068d89, merged in 3fdc1507908fadbc8f0a80b848905cc6f3fe87ab.

| Sample | Common eligible sources | Exact edges | Exact longest chain | Max shifted edges | Max shifted chain |
|---|---:|---:|---:|---:|---:|
| 7798 | 9363 | 1 | 1 | 3 | 1 |
| 7800 | 9448 | 2 | 1 | 3 | 1 |
| 7802 | 9598 | 2 | 1 | 4 | 1 |
| 7804 | 9608 | 2 | 1 | 3 | 1 |
| PB040042.ORI | 4599 | 2474 | 33 | 0 | 0 |
| PB040043.ORI | 1253 | 75 | 3 | 0 | 0 |

Every raw.pixls.us file in this cohort has a shifted condition with more edges than its exact condition. Pooling edge counts by offset gives seven at zero and a maximum of six for any nonzero shift. The fixed shifts overlap source neighborhoods and have no exchangeable null interpretation.

## Verification

A new run on 2026-12-12 UTC after opening the lead reproduced all six original JSON records exactly. A separate public raw.pixls.us E-M5 Mark II ORI and two Zenodo High Res OM-3 ORFs extend the comparison. The E-M5 Mark II ORI has more edges and a longer chain at a shifted condition. The PB040043.ORF holdout retains 3,584 exact hits and a 77-transition chain, while all shifted conditions have zero hits. PB040042.ORF has zero common-support opportunities, so the shifted control is uninformative there.

| Sample | Common eligible sources | Exact edges | Exact longest chain | Max shifted edges | Max shifted chain |
|---|---:|---:|---:|---:|---:|
| 2857 | 7953 | 8 | 1 | 52 | 2 |
| PB040042.ORF | 0 | 0 | 0 | 0 | 0 |
| PB040043.ORF | 7199 | 3584 | 77 | 0 | 0 |

PB040042 and PB040043 each have a High Res ORF and a normal-sized ORI with an identical public filename stem and matching nonempty EXIF DateTimeOriginal to the second. Crossed stems have unequal timestamps. This meets the project's metadata-based companion convention. It leaves physical pixel correspondence open.

All inputs were checked against public CC0 provenance and actual SHA-256.

| Input | Public name | SHA-256 |
|---|---|---|
| 7798 | OM System - OM-3 - 16bit (4:3).ORI | 6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43 |
| 7800 | OM System - OM-3 - 16bit (4:3).ORI | 5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58 |
| 7802 | OM System - OM-3 - 16bit (4:3).ORI | 2f8c0363376fe1c4f669f1c6c881611e8a71e39320bbac3c691405583b671cf2 |
| 7804 | OM System - OM-3 - 16bit (4:3).ORI | bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0 |
| PB040042.ORI | PB040042.ORI | 739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a |
| PB040043.ORI | PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |
| 2857 | Olympus - E-M5 Mark II - 16bit 16bit "normal" (4:3).ORI | f2c7a1dfbfcc6093b28373a1616569b8bd9c2d91cb708480b8312d510c57fbd6 |
| PB040042.ORF | PB040042.ORF | 3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993 |
| PB040043.ORF | PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |

## Reproduce

For each raw.pixls.us file, create its own one-element provenance JSON array with the public name, SHA-256 and licence CC0. OM-3 raw.pixls.us files have identical names, so give them separate provenance files. For Zenodo use the checked-in provenance, then compare each per-offset report in shifted_control.

~~~text
python -I tools/motif_receiver_chains.py receiver-provenance.json --shifted-control --sample "PUBLIC NAME" "LOCAL FILE"
python -I tools/motif_receiver_chains.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --shifted-control --sample PB040042.ORI PB040042.ORI --sample PB040043.ORI PB040043.ORI --sample PB040042.ORF PB040042.ORF --sample PB040043.ORF PB040043.ORF
~~~

Compare capture timestamp equality using date_time_original from tools/capture_pair_calibration.py on the verified Zenodo bytes, with matching and crossed stems.
