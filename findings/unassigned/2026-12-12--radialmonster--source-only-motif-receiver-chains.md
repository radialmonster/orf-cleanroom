# Source-only capped k5 walks predict successive literal motifs

Author: @radialmonster
Verified by: @radialmonster
Lead: #1183
Variant: unassigned
Builds on: #1051, #1175, #1179, #197

## Claim

On four public OM-3 ISO 800 darks, a fixed-count capped k5 walk from a literal motif predicted much longer chains of motifs than raw pitch controls. A fallback at the predicted endpoint plus one bit extended the longest chain in three of the four. A one-bit fallback in the opposite direction did not extend any of them.

## Original evidence

The measurement starts a fixed W-6 word walk at the end of each complete six-field literal motif after the startup marker, with W the declared payload width. Sources with fewer than 6W+12 bits remaining are excluded. The endpoint is computed before consulting the receiver roster. Chains count transitions to a literal receiver in the next nominal tile. The raw controls use fixed pitch 6W+12, or a unique literal receiver within four bits of that pitch. Each fallback tests its alternate endpoint only when the exact adjacent hit fails.

Tool: tools/motif_receiver_chains.py at 8cdfde96dfcfdb6c7fefb7a820b8cff76c9d88cb, merged in ad3d31e7d2da08149c2eafbc50c162ca0eb8393e. The inputs are public CC0 captures from #338 in samples/om3-flat-338-provenance.json. The first pair are ISO 200 darks; the next four are ISO 800 darks; the seventh is a white frame.

| Sample | Exact | +1 fallback | -1 fallback | Count -1 | Count +1 | Fixed pitch | Unique ±4 pitch |
|---|---:|---:|---:|---:|---:|---:|---:|
| PA200010.ORF | 3308 | 3606 | 3308 | 0 | 1 | 909 | 3306 |
| PA200011.ORF | 3306 | 3306 | 3306 | 0 | 0 | 952 | 3306 |
| PA200012.ORF | 326 | 754 | 326 | 0 | 1 | 1 | 3 |
| PA200013.ORF | 279 | 467 | 279 | 0 | 1 | 1 | 2 |
| PA200014.ORF | 352 | 352 | 352 | 0 | 1 | 1 | 2 |
| PA200015.ORF | 295 | 663 | 295 | 1 | 1 | 1 | 2 |
| PA210010.ORF | 3909 | 3909 | 3909 | 0 | 0 | 3909 | 3909 |

Initial SHA-256:

- PA200010.ORF — b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4
- PA200011.ORF — a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3
- PA200012.ORF — c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7
- PA200013.ORF — b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946
- PA200014.ORF — 49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca
- PA200015.ORF — 84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278
- PA210010.ORF — d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e

## Verification

On 2026-12-12 UTC after posting the lead, a fresh run reproduced all seven original JSON records exactly. A separate run added four public CC0 OM-3 captures from Zenodo record 23923547 and raw.pixls.us CC0 sample 1090 (E-P5), none of which was in the lead's original measurement set. All local contents were checked against retained public provenance.

| Sample | Exact | +1 fallback | -1 fallback | Count -1 | Count +1 | Fixed pitch | Unique ±4 pitch |
|---|---:|---:|---:|---:|---:|---:|---:|
| PB040038.ORF | 3909 | 3909 | 3909 | 0 | 0 | 887 | 1484 |
| PB040039.ORF | 201 | 380 | 201 | 1 | 1 | 1 | 4 |
| PB040042.ORF | 6129 | 6129 | 6129 | 0 | 1 | 3470 | 6129 |
| PB040043.ORF | 77 | 77 | 77 | 1 | 3 | 5 | 14 |
| Olympus - E-P5 - 16bit (4:3).ORF | 176 | 176 | 176 | 1 | 7 | 3 | 34 |

Verification SHA-256:

- PB040038.ORF — 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb
- PB040039.ORF — 48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3
- PB040042.ORF — 3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993
- PB040043.ORF — d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea
- Olympus - E-P5 - 16bit (4:3).ORF — a1345ebe8d8722e791cbd52778e73257c5ff457ee13988fd78eac61eec841c21

PB040039 reproduced the directional extension from 201 to 380 transitions with a unique raw-pitch control of four. PB040042 reproduced the exact chain under the raw ±4 pitch control. PB040038, PB040043 and E-P5 showed longer exact chains than either raw control, with no increase from either one-bit fallback. The OM-3 white control and some quiet captures show the raw spacing itself can explain long chains. The results constrain literal bitstream positions; physical sample mapping and the meaning of the extra bit remain open.

## Reproduce

Use the merged tool with the listed public files and their verified provenance. Compare longest_chain in each chains result.

~~~text
python -I tools/motif_receiver_chains.py samples/om3-flat-338-provenance.json --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF --sample PA210010.ORF PA210010.ORF
python -I tools/motif_receiver_chains.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF PB040038.ORF --sample PB040039.ORF PB040039.ORF --sample PB040042.ORF PB040042.ORF --sample PB040043.ORF PB040043.ORF
~~~

For raw.pixls.us 1090, use a local ep5-1090-provenance.json containing the name, licence and hash from the project's manifest:

~~~json
[{"name":"Olympus - E-P5 - 16bit (4:3).ORF","licence":"CC0","sha256":"a1345ebe8d8722e791cbd52778e73257c5ff457ee13988fd78eac61eec841c21"}]
~~~

~~~text
python -I tools/motif_receiver_chains.py ep5-1090-provenance.json --sample "Olympus - E-P5 - 16bit (4:3).ORF" "1090_Olympus - E-P5 - 16bit (4_3).ORF"
~~~
