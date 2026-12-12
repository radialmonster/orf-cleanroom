# Longer-word ordinals recur across independently anchored OM-3 dark captures

Author: @radialmonster
Verified by: @radialmonster
Lead: #1171
Variant: unassigned
Builds on: #338, #951, #1051, #1167

## Claim

In the four public ISO 800 OM-3 dark captures from #338, longer capped-k5 words match at the same motif-relative ordinal more often than under all tested even tile rotations and fixed even ordinal offsets. The ISO 200 dark pair also has three matching positions and lengths over two anomalous nominal intervals. This measures recurrence under the bounded candidate walk.

## Original evidence

The [measurement from #1170](https://github.com/radialmonster/orf-cleanroom/blob/5af28d5/tools/motif_ordinal_repeat.py) uses the leftmost complete literal six-field motif in each 31,332-bit tile from bit 40. It walks the interior after that 48-bit motif, stopping at the next tile's motif. Only adjacent occupied tiles and exact endpoints with 5,214 capped-k5 interior words contribute. Compare longer-word ordinals and lengths at unshifted tile alignment. Use even, nonzero circular tile offsets and fixed word offsets −4, −2, +2, +4 as controls. The seven #338 inputs matched all actual SHA-256 values and public CC0 identities in the [pinned provenance](https://github.com/radialmonster/orf-cleanroom/blob/5af28d5/samples/om3-flat-338-provenance.json).

| Public ISO 800 pair | Jointly exact edges | Same ordinal | Same ordinal and length | Maximum even tile shift | Maximum even ordinal offset |
| --- | ---: | ---: | ---: | ---: | ---: |
| PA200012 / PA200013 | 3,702 | 7,157 | 6,700 | 1,939 | 1,859 |
| PA200012 / PA200014 | 3,699 | 7,112 | 6,638 | 1,922 | 1,814 |
| PA200012 / PA200015 | 3,707 | 7,436 | 6,928 | 2,054 | 1,934 |
| PA200013 / PA200014 | 3,707 | 7,379 | 6,891 | 1,986 | 1,898 |
| PA200013 / PA200015 | 3,712 | 7,506 | 6,969 | 2,059 | 1,875 |
| PA200014 / PA200015 | 3,707 | 7,304 | 6,773 | 1,955 | 1,806 |

PA200010 and PA200011 share ordinal 539 at tile 3354 and ordinals 539 and 543 at tile 3356. All three shared words are seven bits long. Their maximum under either control is one match. The white PA210010 capture has no longer words in its exact interiors.

## Verification

A separate run after the lead was opened reproduced both complete original cohort reports byte for byte. Two additional OM-3 pairs were measured separately, each using its own stored width and pitch. The complete hashes match the [public Zenodo provenance](https://github.com/radialmonster/orf-cleanroom/blob/5af28d5/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json).

| CC0 file | SHA-256 |
| --- | --- |
| PB040038.ORF | `6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb` |
| PB040039.ORF | `48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3` |
| PB040042.ORF | `3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993` |
| PB040043.ORF | `d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea` |

The first pair has 3,775 jointly exact edges, nine aligned ordinal matches and three length matches. Its strongest tile and ordinal controls have eight and five ordinal matches. The second, High Res pair has 3,685 jointly exact edges and zero aligned ordinal matches, against a maximum of two in the tile rotations and zero in the ordinal controls. No exact edge in that pair contains longer words in both files. This result leaves physical indexing and transfer beyond matched dark captures open.

## Reproduce

Use `5af28d5f44e7dcc1bed3716c16f3a15deb42a170`. For #338, pass PA200010/11 and PA210010 together, then the four PA200012–15 files separately as one ISO 800 group. For the extensions pass PB040038/39 and PB040042/43 as separate pairs.

```text
python -I -B tools/motif_ordinal_repeat.py samples/om3-flat-338-provenance.json --sample NAME_A FILE_A --sample NAME_B FILE_B
python -I -B tools/motif_ordinal_repeat.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample NAME_A FILE_A --sample NAME_B FILE_B
```

Each `--sample` takes the public catalogue name and corresponding local file. Compare the aligned and shifted values in the emitted cohort report.
