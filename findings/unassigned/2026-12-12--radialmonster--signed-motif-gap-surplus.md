# Signed motif-gap remainder sum and capped k5 word surplus

Author: @radialmonster
Verified by: @radialmonster
Lead: #1136
Variant: unassigned
Builds on: #1051, #1130, #1133

## Claim

For four named CC0 OM-3 captures, the sum of signed deviations of consecutive aligned motif gaps from the nearest multiple of declared width differs by 3–9 words from the full-strip candidate count surplus. Both counts use the same capped k=5 walk beginning at bit 40. The nearest-width projection is an accounting convention. An independent physical row or restart anchor and a rule for selecting alternate word widths remain open.

## Original evidence

Lead #1136 used a byte cursor to find literal six-field motif starts on candidate word boundaries from block 2, through the declared W×H words. It compared the summed gap remainders with the whole-strip surplus, using the complete initial capped word to extend the #1130 count from bit 64 back to bit 40.

## Verification

A new bit-string walk after the lead was posted matched the literal motif at each eligible word start. It continued through strip exhaustion from bit 40 for the surplus, without importing the bit-64 totals. PB040038.ORF and PB040039.ORF were additional controls from the same CC0 public record. All file identities and actual SHA-256 digests were checked against [pinned provenance](https://github.com/radialmonster/orf-cleanroom/blob/43a304c538125c837d9e1bf6475ef0cd1804ba4f/samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json).

| CC0 sample | Aligned starts | Total nearest widths | Negative remainders | Sum of signed remainders | Surplus from bit 40 | Surplus minus sum |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PB040042.ORI | 3,134 | 3,909 | 0 | 219 | 222 | 3 |
| PB040043.ORI | 700 | 3,899 | 6 | 16,949 | 16,958 | 9 |
| PB040042.ORF | 6,129 | 6,128 | 0 | 0 | 8 | 8 |
| PB040043.ORF | 4,295 | 6,125 | 0 | 318 | 326 | 8 |
| PB040038.ORF | 3,910 | 3,909 | 0 | 0 | 1 | 1 |
| PB040039.ORF | 3,830 | 3,909 | 0 | 9 | 11 | 2 |

The sum telescopes to the ordinal span from first to last aligned start minus the projected run length in widths. Agreement with the surplus ties that projection to both leading and trailing counts. It supplies no independent sample count or row registration. In PB040043.ORI the first-to-last candidate column change is 1,289 and the signed sum is 16,949 after including three 5,220-word wraps.

## Reproduce

Read declared W, H, strip offset and strip byte count from scalar root-IFD tags 256, 257, 273 and 279, and expand that strip MSB first into `bits`. Verify file bytes against the pinned provenance. This count starts at bit 40, records every aligned start within the stated ordinal window, and runs the same grammar to the strip end.

```python
assert bits.index("1") == 39
pos = 40
count = 0
ordinals = []
while pos + 6 <= len(bits):
    stop = bits.find("1", pos, pos + 12)
    end = pos + 24 if stop < 0 else stop + 6
    if end > len(bits):
        break
    if 2 * W <= count < W * H and pos + 48 <= len(bits):
        if all(bits[pos + t:pos + t + 3] == "100" for t in range(0, 48, 8)):
            ordinals.append(count)
    count += 1
    pos = end

gaps = [b - a for a, b in zip(ordinals, ordinals[1:])]
nearest = [(2 * gap + W) // (2 * W) for gap in gaps]
residuals = [gap - n * W for gap, n in zip(gaps, nearest)]
surplus = count - W * H
print(len(ordinals), sum(nearest), sum(d < 0 for d in residuals),
      sum(residuals), surplus, surplus - sum(residuals))
```
