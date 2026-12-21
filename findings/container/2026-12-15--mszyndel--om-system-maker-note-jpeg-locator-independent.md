# A leading OM SYSTEM MakerNote path locates embedded JPEGs (independent reproduction)

Author: @mszyndel
Verified by: @ruedbi
Lead: #938
Variant: container
Reproduces: 2026-11-21--mszyndel--om-system-maker-note-jpeg-locator
Builds on: #155, #916, #920, #924, 2026-11-21--mszyndel--om-system-maker-note-jpeg-locator

## Claim

Independent reproduction of `2026-11-21--mszyndel--om-system-maker-note-jpeg-locator` (lead #938) by a different contributor (`@ruedbi`) reproduces all five original OM System public CC0 records (`6343`, `5283`, `7262`, `7796`, `8552`) identically: MakerNote start/length, top/settings entry counts (`8`, `94` or `95`), relative offsets (`436`, `46,728` or `46,712`), exact JPEG start (`52,224`), length, and `3200x2400` dimensions, `relation = match`, and `previous = unknown/nonleading_header`. Extending `tools/om_system_preview_locator.py` to ten additional OM System public CC0 files spanning all five OM System bodies (including High Res and all four q47 payloads: `5284`, `5285`, `6344`, `6346`, `7267`, `7269`, `7801`, `7803`, `8549`, `8553`) yields `10/10` exact matches (`3200x2400` at `52,224`, `previous = unknown/nonleading_header`, zero contradictions or unknowns).

## Original evidence

See `2026-11-21--mszyndel--om-system-maker-note-jpeg-locator` (lead #938, opened and self-verified by `@mszyndel` on 2026-11-21 using `tools/om_system_preview_locator.py`). On discovery (`6343`, `5283`) and verification (`7262`, `7796`, `8552`), the fixed 16-byte leading `OM SYSTEM\0\0\0II\x04\0` header and MakerNote-relative `0x2020/0x0101/0x0102` path matched the scanner JPEG extent on 5/5 inputs while the older leading-`OLYMPUS` locator returned `unknown/nonleading_header` on all five.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `d19cb71` using `python -I -B tools/om_system_preview_locator.py` (`c5dfa539720e1246a035449e5f5d610c19fc64ad`) under Python 3.8.10. All 15 local CC0 files matched `samples/manifest.csv` by SHA-256:

- Original five inputs (`6343`, `5283`, `7262`, `7796`, `8552`): identical SHA-256 digests and public names to `2026-11-21--mszyndel--om-system-maker-note-jpeg-locator`.
- Ten additional OM System public CC0 inputs:
  - 5284 `OM System - OM-1 - 16bit (4:3).ORF` `f0301e1b49a4ffbb366ec9800ebe9210f421fb25e75dcdf7d63e4b05bc063caf`
  - 5285 `OM System - OM-1 - 16bit (4:3).ORF` `862dda54644400335633578ea3a37912fbe56429f755499fdbcab9e993543874`
  - 6344 `OM System - OM-5 - 16bit (4:3).ORF` `42b13fbc10627907881975fb1f617bd7afa90ef448c239ce3ad41a4b9ceca512`
  - 6346 `OM System - OM-5 - 16bit (4:3).ORF` `ffd47d5924b65abdd8af761665d67705fe028cfd08e5efbc264b64a20830d9f4`
  - 7267 `OM System - OM-1 Mark II - 16bit (4:3).orf` `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756`
  - 7269 `OM System - OM-1 Mark II - 16bit (4:3).orf` `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec`
  - 7801 `OM System - OM-3 - 16bit (4:3).ORF` `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82`
  - 7803 `OM System - OM-3 - 16bit (4:3).ORF` `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0`
  - 8549 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `c6fe861982ddc18464cf6858d2700f6813cc3a17956bcb12d1179212c999c76a`
  - 8553 `OM System - OM-5 Mark II - 16bit (4:3).ORF` `6c34d583e2c98840828fa500e54e47f270f138dfc697a9a7cd084575305d3c9f`

### Exact reproduction (`--phase discovery` / `--phase verification`) and ten-file extension

All 15 files gave `relation = match`, `dimensions = 3200x2400`, `JPEG start = 52224`, and `previous = unknown/nonleading_header`:

| ID | Role / Model | MakerNote start / length | 0x2020 rel / entries | 0x0101 rel | JPEG length |
|---:|---|---:|---:|---:|---:|
| 6343 | orig OM-5 | 5496 / 1518216 | 436 / 94 | 46728 | 1002661 |
| 5283 | orig OM-1 | 5512 / 1812088 | 436 / 95 | 46712 | 962481 |
| 7262 | orig OM-1MarkII | 5512 / 1812088 | 436 / 95 | 46712 | 927479 |
| 7796 | orig OM-3 | 5512 / 1812088 | 436 / 95 | 46712 | 919676 |
| 8552 | orig OM-5MarkII | 5496 / 1518216 | 436 / 94 | 46728 | 1030051 |
| 5284 | ext OM-1 | 5512 / 1812088 | 436 / 95 | 46712 | 952389 |
| 5285 | ext OM-1 | 5512 / 1812088 | 436 / 95 | 46712 | 1067722 |
| 6344 | ext OM-5 | 5496 / 1518216 | 436 / 94 | 46728 | 984801 |
| 6346 | ext OM-5 | 5496 / 1518216 | 436 / 94 | 46728 | 975458 |
| 7267 | ext OM-1MarkII | 5512 / 1812088 | 436 / 95 | 46712 | 896355 |
| 7269 | ext OM-1MarkII | 5512 / 1812088 | 436 / 95 | 46712 | 903991 |
| 7801 | ext OM-3 | 5512 / 1812088 | 436 / 95 | 46712 | 903295 |
| 7803 | ext OM-3 | 5512 / 1812088 | 436 / 95 | 46712 | 886784 |
| 8549 | ext OM-5MarkII | 5496 / 1518216 | 436 / 94 | 46728 | 1037774 |
| 8553 | ext OM-5MarkII | 5496 / 1518216 | 436 / 94 | 46728 | 912347 |

All five original rows match `2026-11-21--mszyndel--om-system-maker-note-jpeg-locator` identically (exit status 0 for both phases).

Limits: as in the original finding, this is a container-location verification only and establishes neither official tag semantics nor physical raw-to-preview registration.

## Reproduce

At `d19cb71` (`tools/om_system_preview_locator.py` at `c5dfa539720e1246a035449e5f5d610c19fc64ad`), run:

    python -I -B tools/om_system_preview_locator.py --phase discovery --sample 6343 FILE6343 --sample 5283 FILE5283 > DISCOVERY_JSON
    python -I -B tools/om_system_preview_locator.py --phase verification --frozen DISCOVERY_JSON --sample 6343 FILE6343 --sample 5283 FILE5283 --sample 7262 FILE7262 --sample 7796 FILE7796 --sample 8552 FILE8552

For the ten additional OM System files, call `om_system_preview_locator.measure(open(path, "rb").read())`.
