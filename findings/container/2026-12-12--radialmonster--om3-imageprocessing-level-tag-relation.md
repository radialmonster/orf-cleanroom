# OM-3 ImageProcessing 0x0600 equals floor of 0x0606 divided by four

Author: @radialmonster
Verified by: @radialmonster
Lead: #1118
Variant: container
Builds on: #338, #949, #155

## Claim

On the measured OM-3 captures, the four stored SHORT components of MakerNote ImageProcessing `0x0600` equal the four corresponding components of `0x0606` after division by four and rounding down. This verifies the arithmetic in stored component order. Sample units and CFA registration remain open.

## Original evidence

The six #338 controlled public CC0 captures in #1118 match on 24/24 components. The evidence covers the ISO 200 dark pair PA200010.ORF and PA200011.ORF, ISO 800 darks PA200012.ORF, PA200013.ORF and PA200015.ORF, and saturated white PA210010.ORF. Their exact hashes are in `samples/om3-flat-338-provenance.json`. The lead includes the per-file tuple table and a reproduction using `tools/orf_active_area.py` at `30607fe7e051dc80dbb6ec424410123cda00f56b`.

## Verification

In a separate run after #1118 was posted on 2026-12-12 UTC, I used six public CC0 raw.pixls.us captures distinct from the lead inputs. I verified the exact public identity, license and actual SHA-256 against the retained sample index and repository manifest. An original local TIFF reader followed IFD0 → Exif `0x8769` → MakerNote `0x927C` → ImageProcessing `0x2040`. Both tags were present as SHORT/count four in all six files. The arithmetic reproduced on **24/24 components**. The cohort includes normal ORF and ORI and High Res ORF captures from both observed startup classes.

The exact public names are `OM System - OM-3 - 16bit (4:3)` with the extensions below.

| raw.pixls.us ID | Extension | SHA-256 | 0x0600 | 0x0606 |
|---|---|---|---|---|
| 7796 | .ORF | `1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176` | 255, 254, 255, 255 | 1020, 1019, 1020, 1020 |
| 7798 | .ORI | `6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43` | 255, 254, 254, 255 | 1020, 1019, 1019, 1020 |
| 7797 | .ORF | `318e35647d93b2c598c0fec1d0d075336d2e2f5e6930faee05f32182c9a8ac5f` | 255, 254, 254, 255 | 1020, 1019, 1019, 1020 |
| 7799 | .ORF | `9da7407d27007320c5bcf4e4d0b8c5c7bb533669cf4fabdf4e6a4b567cf318cc` | 254, 254, 254, 254 | 1018, 1018, 1018, 1018 |
| 7801 | .ORF | `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` | 254, 254, 254, 254 | 1019, 1019, 1019, 1019 |
| 7803 | .ORF | `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0` | 254, 254, 254, 254 | 1019, 1019, 1019, 1019 |

## Reproduce

Verify the local files against the public IDs and hashes above. From the repository root at `30607fe7e051dc80dbb6ec424410123cda00f56b`, run the following with the six verified paths in the listed order. The repository reader supplies a separate way to reach the same values. It should print four matches for each capture.

```bash
python -I -B - FILE7796 FILE7798 FILE7797 FILE7799 FILE7801 FILE7803 <<'PY'
from pathlib import Path
import sys

sys.path.insert(0, "tools")
from orf_active_area import maker_note, olympus_tags

for filename in sys.argv[1:]:
    tags = olympus_tags(maker_note(Path(filename).read_bytes()))["image_processing"]
    a, b = (tags[tag] for tag in (0x0600, 0x0606))
    assert a[:2] == b[:2] == (3, 4)
    print(a[3], b[3], sum(x == y // 4 for x, y in zip(a[3], b[3])))
PY
```
