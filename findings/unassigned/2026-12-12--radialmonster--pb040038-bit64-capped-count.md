# PB040038 capped k5 count closes from bit 64

Author: @radialmonster
Verified by: @radialmonster
Lead: #1130
Variant: unassigned
Builds on: #197, #951, #1051, #1083, #1127

## Claim

A capped k=5 count from strip bit 64 yields exactly the declared 20,420,640 candidate words in PB040038.ORF, followed by five bits containing four ones. Three original comparison files and two additional High Res comparisons each have more complete words than declared sites under the same count. This is a property of the candidate syntax and the named files. The five-bit fragment, role of the excluded word, and sample values remain unresolved.

## Original evidence

Lead #1130 counted capped k=5 candidate words in four CC0 OM-3 files using a bit-string walk. The first 64 bits in each file comprise the 40-bit marker and a 24-bit capped candidate. Only PB040038.ORF left fewer than eight bits at the declared count. Its exclusive endpoint was 122,570,915. Counting from bit 40 instead leaves 11 bits at the declared count on that file.

## Verification

A new full-strip run after the lead was posted used byte lookahead and counted complete words to exhaustion. The new controls were PB040042.ORF and PB040043.ORF, two High Res captures from the same CC0 record. All six local SHA-256 digests matched the [pinned public provenance](https://github.com/radialmonster/orf-cleanroom/blob/c423f344e9deb16dbe4bd7d904065aed858147b0/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json). These captures share a camera model and are not a population sample. Positions are MSB-first bit offsets from the start of the declared strip.

| File | Declared sites | Complete words from bit 64 | Excess words | Exclusive endpoint at declared count | Bits left at declared count |
| --- | ---: | ---: | ---: | ---: | ---: |
| PB040037.ORF | 20,420,640 | 20,420,857 | 217 | 125,143,241 | 1,319 |
| PB040038.ORF | 20,420,640 | 20,420,640 | 0 | 122,570,915 | 5 |
| PB040039.ORF | 20,420,640 | 20,420,650 | 10 | 122,620,243 | 61 |
| PB040041.ORF | 20,420,640 | 20,420,833 | 193 | 124,590,327 | 1,169 |
| PB040042.ORF | 50,159,760 | 50,159,767 | 7 | 301,032,315 | 45 |
| PB040043.ORF | 50,159,760 | 50,160,085 | 325 | 301,638,638 | 1,954 |

## Reproduce

Use the original CC0 files and verify SHA-256 as recorded in the provenance above. In each file read the TIFF-style scalar root IFD tags 256 (width), 257 (height), 273 (strip offset), and 279 (strip byte count), applying the recorded byte order. Extract exactly the declared strip into `payload`. Pass it and width times height to this count.

```python
def count_from_bit64(payload, sites):
    assert payload[:5] == bytes([0, 0, 0, 0, 1])
    assert int.from_bytes(payload[5:7], "big") >> 4 == 0
    stop = len(payload) * 8
    lookahead = payload + bytes(3)
    pos = 64
    count = 0
    target = None
    while stop - pos >= 6:
        byte, shift = divmod(pos, 8)
        window = (lookahead[byte] << 16) | (lookahead[byte + 1] << 8) | lookahead[byte + 2]
        first_twelve = (window >> (12 - shift)) & 4095
        length = 18 - first_twelve.bit_length() if first_twelve else 24
        if pos + length > stop:
            break
        pos += length
        count += 1
        if count == sites:
            target = pos
    assert target is not None
    terminal_ones = sum((payload[i // 8] >> (7 - i % 8)) & 1 for i in range(pos, stop))
    return count, target, stop - target, stop - pos, terminal_ones
```
