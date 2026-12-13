# A fixed OM-3 clamp saturates one nominal white class and drifts on ISO 800 darks

Author: @radialmonster
Verified by: @radialmonster
Lead: #1257
Variant: unassigned
Builds on: #961, #1229, #1232, #197

## Claim

On the declared saturated white PA210010.ORF, reversed-polarity horizontal clamping of the fixed #961 residual saturates every later equal-row/column-parity position under three tested resets. The other nominal parity class saturates rarely. The same recurrence produces large upward shifts from its seed on four public ISO 800 darks.

## Original evidence

Use the continuous capped-k5 prefix and fixed #961 adjacent-suffix formula, requiring complete ordinary candidate support. On each nominal row, reset both horizontal parity lanes to one of zero, the floored median of the literal 0x0606 array, or the floored median of the literal 0x0600 array. Apply the same candidate code to both polarities, clamping to 0–4095. The original window uses rows 20–599 and columns 20–5199. The later half uses columns 2610–5199 with the state carried through the midpoint.

On the white file every reversed-clamp seed saturates all 751,100 later class-0 positions. Class 0 is equal nominal row and column parity. Class 1 saturates 2,547, 2,554 and 2,547 positions for zero, 0x0606 and 0x0600 respectively. Forward-polarity clamping gives zero later saturations in both classes. Reversed wrap with the 0x0606 seed yields 580 and 460 later saturations. These are candidate code occupancies.

## Verification

After #1257 was posted, both original clamp and wrap runs reproduced exactly on all their measured fields. The public release contains one declared saturated-white capture. Extending its scan from row 600 through row 1199 adds 600 candidate rows. The result on rows 20–1199 is:

| Reversed-clamp seed | Later class 0 at 4095 | Later class 1 at 4095 |
|---|---:|---:|
| Zero | 1,528,100/1,528,100 | 6,294/1,528,100 |
| 0x0606 median | 1,528,100/1,528,100 | 6,306/1,528,100 |
| 0x0600 median | 1,528,100/1,528,100 | 6,296/1,528,100 |

Four further public dark controls test the same reversed clamp at the original row depth. All six darks have zero later saturations under this seed. The table includes the two original darks together with the four additional files.

| Public dark | Declared ISO | Literal 0x0606 median seed | Later class 0 mean | Later class 1 mean |
|---|---:|---:|---:|---:|
| PA200010.ORF | 200 | 1019 | 1015.651941 | 1017.525182 |
| PA200011.ORF | 200 | 1019 | 1017.134043 | 1014.973676 |
| PA200012.ORF | 800 | 1020 | 2073.950134 | 2137.347578 |
| PA200013.ORF | 800 | 1019 | 2083.337734 | 2132.690288 |
| PA200014.ORF | 800 | 1020 | 2107.154023 | 2109.789519 |
| PA200015.ORF | 800 | 1019 | 2097.862841 | 2116.134869 |

The fixed field in white class 0 is −4 over both measured bands, as verified in #961. The reversed recurrence adds four per step and therefore reaches 4095 within at most 1,024 steps from these seeds, before the later band begins. This accounts for the class-0 saturation in the model. The other white class varies, and the dark ISO 800 means are far above their initializers. Nominal class membership, tag units and physical sample values remain unresolved.

| Public CC0 input | SHA-256 |
|---|---|
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` |
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200013.ORF | `b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946` |
| PA200014.ORF | `49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |

The public release and licence records are pinned in `samples/om3-flat-338-provenance.json`. All bytes match the retained hashes.

## Reproduce

Use `tools/horizontal_predictor_control.py` at `668fff397129916ba1e0193c572ff7c3b5f102af`. Substitute local paths for the second filename in each pair. Read the `later_checkerboard` entries for each signed seed in `measurements`.

~~~text
python -I tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --sample PA210010.ORF PA210010.ORF --sample PA200010.ORF PA200010.ORF --sample PA200012.ORF PA200012.ORF
python -I tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --boundary wrap --sample PA210010.ORF PA210010.ORF
python -I tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --stop-row 1200 --sample PA210010.ORF PA210010.ORF
python -I tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --sample PA200011.ORF PA200011.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF
~~~
