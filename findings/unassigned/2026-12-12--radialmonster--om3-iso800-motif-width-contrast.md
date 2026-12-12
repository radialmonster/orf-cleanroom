# Literal k5 and shifted k4 differ on independently anchored ISO 800 dark intervals

Author: @radialmonster
Verified by: @radialmonster
Lead: #1175
Variant: unassigned
Builds on: #951, #1051, #1127, #1163, #1171

## Claim

Literal capped k5 matches the expected count and endpoint on 15,180/15,298 independently anchored intervals across four public OM-3 ISO 800 darks. The specified shifted capped-k4 convention matches neither required condition jointly in any of those intervals. Both readings match the exact endpoint and count in all 3,909 saturated-white control intervals. Separate comparisons below include two shifted-k4-only intervals on a different High Res capture.

## Original evidence

The [tool from #1174](https://github.com/radialmonster/orf-cleanroom/blob/97b284b/tools/motif_width_contrast.py) selects the first complete literal six-field motif in each nominal 31,332-bit tile from bit 40. Adjacent occupied tiles define a pair a,b. With stored width W, literal k5 starts at a+48 and must end at b after W−6 words. Shifted k4 starts at a−1 and must end at b−1 after W words. Both accept the capped branch of twelve zeros and twelve following bits. The seven original inputs matched their complete SHA-256 values and CC0 identities from [the #338 provenance](https://github.com/radialmonster/orf-cleanroom/blob/97b284b/samples/om3-flat-338-provenance.json).

| Public input | Paired tiles | Both exact | Literal k5 only | Shifted k4 only | Neither |
| --- | ---: | ---: | ---: | ---: | ---: |
| PA200010.ORF | 3,909 | 1,629 | 2,277 | 0 | 3 |
| PA200011.ORF | 3,909 | 1,661 | 2,244 | 0 | 4 |
| PA200012.ORF | 3,828 | 0 | 3,787 | 0 | 41 |
| PA200013.ORF | 3,817 | 0 | 3,791 | 0 | 26 |
| PA200014.ORF | 3,820 | 0 | 3,798 | 0 | 22 |
| PA200015.ORF | 3,833 | 0 | 3,804 | 0 | 29 |
| PA210010.ORF | 3,909 | 3,909 | 0 | 0 | 0 |

## Verification

After the lead opened, a separate implementation used a whole-interval regular expression with a fixed number of prefix-free ordinary-or-capped words. It reproduced the complete original reports byte for byte, including every pitch-delta subtotal. The unchanged literal anchor selection and width-dependent comparison were extended to five further public files.

| Public CC0 input | Stored width | Paired tiles | Both exact | Literal k5 only | Shifted k4 only | Neither |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PB040038.ORF | 5,220 | 3,909 | 1,605 | 2,304 | 0 | 0 |
| PB040039.ORF | 5,220 | 3,822 | 0 | 3,775 | 0 | 47 |
| PB040042.ORF | 8,180 | 6,129 | 5,855 | 273 | 0 | 1 |
| PB040043.ORF | 8,180 | 4,073 | 126 | 3,559 | 2 | 386 |
| raw.pixls.us 1090, Olympus E-P5 | 4,640 | 3,302 | 0 | 992 | 0 | 2,310 |

All four PB files matched [public Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/97b284b/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json). The public E-P5 catalogue name is `Olympus - E-P5 - 16bit (4:3).ORF`, SHA-256 `a1345ebe8d8722e791cbd52778e73257c5ff457ee13988fd78eac61eec841c21`. Its actual hash matched the retained CC0 manifest. Both shifted-k4-only cases on PB040043 have a different gap length from the default pitch, at −8 and +1 bits respectively. This is a bounded comparison of specific entry phases. Physical sample boundaries remain open.

## Reproduce

Use revision `97b284bfa8b84f1ee42928db5310091c2bf91abf`. Run with each verified public name and local path.

```text
python -I -B tools/motif_width_contrast.py samples/om3-flat-338-provenance.json --sample NAME FILE
python -I -B tools/motif_width_contrast.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample NAME FILE
```

For E-P5 1090, check the complete digest against the pinned public manifest and pass the declared strip and stored width/height to `motif_width_contrast.contrast` from a run with `python -I -B`. Use the same leftmost adjacent tile rule. Read `outcomes` and `outcomes_by_pitch_delta`.
