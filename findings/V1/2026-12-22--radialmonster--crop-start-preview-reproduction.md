# Camera previews favour the declared crop start on 13 models and four further files

Author: @radialmonster
Verified by: @mszyndel
Lead: #1414
Variant: V1
Builds on: #1414, 2026-12-22--radialmonster--state-and-switching-predictor-decode-compressed-files
Partial: Preview agreement with the declared horizontal crop start on selected files. No claim of exact alignment or decoder provenance.

## Claim

For each of 13 original files and four additional files, the fitted horizontal start is closer to the first value of MakerNote ImageProcessing 0x0612 than to either zero or the centred start. The median absolute horizontal error is 0.5 raw pixels in each group. The original maximum horizontal error is 2.5 pixels.

## Original evidence

The [decision recorded on #1414](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7962137330) applies where declared and centred horizontal starts differ by at least 16 raw pixels. It requires at least eight files with correlation at least 0.5, at least 80% of usable files nearest the declared start horizontally, median absolute error at most four pixels and mismatched correlations below 0.2. The [13-model table](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7962978330) used `tools/crop_start_probe.py` at `dc90d9c`.

## Verification

A new run on 2026-12-22 at `b49d759` reproduced every displayed correlation, coordinate and available control in the original table. All 13 passed the usability cutoff and all 13 favoured the declared start. The largest control was 0.082. The summary in the comment says the horizontal errors were at most 1.5 pixels. The E-M1X row in both runs gives 14.5 against 12, an error of 2.5. The maximum vertical error was also 2.5. This discrepancy leaves the recorded horizontal decision unchanged.

The last four rows are an extension, assessed separately. All four have a 16-pixel separation, pass the correlation cutoff and favour the declared start. The largest of three controls is 0.019. Four files alone cannot meet the eight-file minimum.

| Input | Correlation | Fitted x,y | Declared x,y | Centred x,y | Control |
|---|---:|---|---|---|---:|
| 1079 | +0.946 | 8.5,8.5 | 8,8 | 24,8 | - |
| 1173 | +0.989 | 52.0,43.5 | 52,44 | 36,32 | +0.019 |
| 1330 | +0.740 | 8.0,8.5 | 8,8 | 24,8 | +0.011 |
| 1803 | +0.986 | 54.0,22.0 | 54,22 | 36,32 | +0.044 |
| 1993 | +0.982 | 13.0,12.5 | 12,12 | 28,12 | +0.058 |
| 241 | +0.920 | 8.5,8.5 | 8,8 | 24,8 | +0.008 |
| 2856 | +0.989 | 10.5,10.5 | 10,10 | 32,10 | +0.082 |
| 3041 | +0.628 | 14.5,12.0 | 12,12 | 28,12 | +0.012 |
| 3588 | +0.959 | 12.5,12.5 | 12,12 | 28,12 | +0.026 |
| 3800 | +0.981 | 12.0,12.5 | 12,12 | 28,12 | +0.019 |
| 5449 | +0.986 | 16.0,23.5 | 16,24 | 36,32 | +0.022 |
| 6343 | +0.909 | 12.5,12.0 | 12,12 | 28,12 | +0.016 |
| 8549 | +0.531 | 13.5,14.5 | 12,12 | 28,12 | +0.024 |
| 1998 | +0.989 | 12.5,12.5 | 12,12 | 28,12 | - |
| PB030009.ORF | +0.513 | 13.0,14.0 | 12,12 | 28,12 | +0.015 |
| PB030054.ORF | +0.553 | 12.5,12.0 | 12,12 | 28,12 | +0.019 |
| PB030017.ORF | +0.758 | 12.0,13.0 | 12,12 | 28,12 | +0.006 |

The probe fits centre and scale using neighbouring luma-block differences over the centre 60% of the camera preview. It subtracts half the declared picture size from the fitted centre. Coordinates use stored pixels. The horizontal comparison tests the declared start against two alternatives. The vertical fit is descriptive. The preview is the camera's rendering. These fits cannot prove pixel equality or establish the [provenance](../../PROVENANCE.md) of the compressed value rules.

### Public CC0 files

| Source | File | SHA-256 |
|---|---|---|
| raw.pixls.us 1079 | Olympus - E-PM1 - 16bit (4:3).ORF | `db8a564def35efaadf72cf74de92fa3959b2ab44bee4e0ec7876305830c59765` |
| raw.pixls.us 1173 | Olympus - E-410 - 16bit (4:3).ORF | `b545f3d831275d7febb1d02bfa22b03078eeff27fcb4c5be6806e89857bb1ed7` |
| raw.pixls.us 1330 | Olympus - E-PL3 - 16bit (4:3).ORF | `ce90f016fc6ddb14e407071c5a035b68039c5aec5a801e4152a88d2c2388f0d4` |
| raw.pixls.us 1803 | Olympus - E-3 - 16bit (4:3).ORF | `ba4605bbd9fe9b77971da444bcdb1698904c0ad4ebdf9dd42dd45ab255f3f6d4` |
| raw.pixls.us 1993 | Olympus - E-M1MarkII - 16bit (4:3).ORF | `0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8` |
| raw.pixls.us 241 | Olympus - E-P3 - 16bit (4:3).ORF | `540edabdd9d4e6ef8602f56443730cc3133d714dc4d3d2c607e2f0aa6be5cbcd` |
| raw.pixls.us 2856 | Olympus - E-M5 Mark II - 16bit 16bit "high-res" (4:3).ORF | `5c42fa75d6b549514b722e2c50726c03e34fac4909ec3640e147ea7fa825fc8d` |
| raw.pixls.us 3041 | Olympus - E-M1X - 16bit (4:3).ORF | `ab171cedfe3a65438dd47c2df704a7d3001f45f5ab43e67b7f96cfe30b6ebbcf` |
| raw.pixls.us 3588 | OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | `24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226` |
| raw.pixls.us 3800 | Olympus - E-M1MarkIII - 16bit (4:3).ORF | `1e7a256eff14df75055dd7fe7a68aabefb4d8ed475317e80ebf7ff77d5bcfd3f` |
| raw.pixls.us 5449 | Olympus - E-510 - 16bit (4:3).ORF | `efab3d91a4f52ce65a428c15af5a54a170ef5961fb7765265c432faf19d6744c` |
| raw.pixls.us 6343 | OM System - OM-5 - 16bit (4:3).ORF | `ee0213ee4899d677d9bd538d8cfa4d0f69bdbacd462c1cf3ca3901036cf2fce7` |
| raw.pixls.us 8549 | OM System - OM-5 Mark II - 16bit (4:3).ORF | `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a` |
| raw.pixls.us 1998 | Olympus - E-M1MarkII - 16bit (4:3).ORF | `4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71` |
| Zenodo 23923637 | PB030009.ORF | `d95afd7b8574efc72ac961931d0ce312ddbbb0b44e6d6272a1654ddaa24b89ad` |
| Zenodo 23923604 | PB030054.ORF | `74004242d132e917cdbbbcea292428b393ee9b3d33c72fcab0286f6dfdb362e3` |
| Zenodo 23923637 | PB030017.ORF | `eea25ac640e14a0d50f74caba4386ef9d3076d15a6a923ae0ead211df9dfba1c` |

## Reproduce

From the repository root at `b49d759`, place the listed files in `inputs` using the downloader's numeric prefixes for raw.pixls.us. The control uses the previous file's raw values, so preserve order. Adjacent runs overlap by one file to preserve each control pair. Discard the first result of runs two through four, which repeats the preceding endpoint without its control. Run five begins a separate group.

```sh
python -I -B tools/crop_start_probe.py inputs/1079_* inputs/1173_* inputs/1330_*
python -I -B tools/crop_start_probe.py inputs/1330_* inputs/1803_* inputs/1993_* inputs/241_*
python -I -B tools/crop_start_probe.py inputs/241_* inputs/2856_* inputs/3041_* inputs/3588_*
python -I -B tools/crop_start_probe.py inputs/3588_* inputs/3800_* inputs/5449_* inputs/6343_* inputs/8549_*
python -I -B tools/crop_start_probe.py inputs/1998_* inputs/PB030009.ORF inputs/PB030054.ORF inputs/PB030017.ORF
```

For each usable row subtract the declared x from the fitted x and take the absolute value. Sort those errors within each group and take the middle value, averaging the middle two for the even-sized group.
