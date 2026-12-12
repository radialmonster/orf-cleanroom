# PB040042.ORI motif persists beyond candidate column 23

Author: @radialmonster
Verified by: @radialmonster
Lead: #1133
Variant: unassigned
Builds on: #951, #1051, #1083, #1130

## Claim

On the marker-excluded capped k=5 walk of PB040042.ORI, the literal six-field motif persists at candidate word starts after it leaves columns 0–23. It occurs in later columns in 2,618 of the last 3,283 candidate blocks. The modal aligned column rises from 14 to 211 across the eight consecutive row bands, and 2,478 of the 3,133 consecutive aligned pairs are exactly 5,220 candidate words apart. There are 452 distinct bit pitches among these exact-width pairs. These are candidate word coordinates. The physical row and the cause of the drift remain open.

## Original evidence

Lead #1133 counted all columns using `tools/motif_wide_alignment.py` at `5136d3f7d05f2cf3bcb6a0cf07cf0008d5c0d863` and a bit-string ordinal aggregation. It used public CC0 Zenodo record 23923547 captures PB040042.ORI, PB040043.ORI and PB040042.ORF. The original lead also reports the block-byte shuffle, which ended before the declared count and was a descriptive comparison.

## Verification

After the lead was posted, a separate capped word walk used byte lookahead and masked six-octet motif matching at candidate starts. It reproduced the real-input totals and band modes. PB040043.ORF was added as a reserved High Res comparison from the same public record. Full local digests matched the [pinned CC0 provenance](https://github.com/radialmonster/orf-cleanroom/blob/43a304c538125c837d9e1bf6475ef0cd1804ba4f/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json). The byte-cursor pass measured real inputs and did not rerun the descriptive shuffle.

| File | W | Aligned occurrences from block 2 | Consecutive pairs separated by W | Late blocks at or after cutoff | Band modes |
| --- | ---: | ---: | ---: | ---: | --- |
| PB040042.ORI | 5,220 | 3,134 | 2,478/3,133 | 2,618/3,283, from 629 | 14, 30, 66, 98, 162, 174, 205, 211 |
| PB040043.ORI | 5,220 | 700 | 57/699 | 697/3,907, from 5 | 102, 1269, 38, 59, 131, 71, 683, 1237 |
| PB040042.ORF | 8,180 | 6,129 | 6,128/6,128 | 0/6,130, from 2 | 9 in each band |
| PB040043.ORF | 8,180 | 4,295 | 3,707/4,294 | 3,979/5,638, from 494 | 20, 33, 43, 246, 314, 321, 326, 326 |

On PB040042.ORI, there were zero starts in candidate columns 0–23 from block 629. The most common exact-width bit pitch was 31,925 bits, present on 18 pairs. An exact width in words therefore does not imply a fixed bit pitch.

## Reproduce

Verify the four files using the pinned provenance. Read W, H, strip offset and strip byte count from scalar root-IFD tags 256, 257, 273 and 279. Use the declared strip as `payload`. The file-specific cutoffs are given in the table. This count reproduces aligned occurrences, exact-width gaps, late blocks and band modes.

```python
from collections import Counter

def count_aligned(payload, W, H, cut):
    assert payload[:5] == bytes([0, 0, 0, 0, 1])
    end = len(payload) * 8
    data = payload + bytes(7)
    pos = 40
    columns = [Counter() for _ in range(8)]
    pitches = Counter()
    previous = None
    late = set()
    for ordinal in range(W * H):
        row, col = divmod(ordinal, W)
        byte, shift = divmod(pos, 8)
        prefix = (int.from_bytes(data[byte:byte + 3], "big") >> (12 - shift)) & 4095
        if row >= 2 and prefix >> 9 == 4 and pos + 48 <= end:
            six = int.from_bytes(data[byte:byte + 7], "big") >> (8 - shift)
            if six & 0xE0E0E0E0E0E0 == 0x808080808080:
                columns[row * 8 // H][col] += 1
                if previous is not None and ordinal - previous[0] == W:
                    pitches[pos - previous[1]] += 1
                previous = ordinal, pos
                if row >= cut and col >= 24:
                    late.add(row)
        pos += 18 - prefix.bit_length() if prefix else 24
        assert pos <= end
    modes = [min(c, key=lambda k: (-c[k], k)) if c else None for c in columns]
    return sum(sum(c.values()) for c in columns), sum(pitches.values()), len(late), modes, pitches.most_common(1), len(pitches)
```
