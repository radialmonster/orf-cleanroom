# Source-only motif receiver chain count differs across tested ORFs

Author: @radialmonster
Verified by: @radialmonster
Lead: #1186
Variant: unassigned
Builds on: #1183, #197, #11

## Claim

On four additional public normal ORFs, the fixed W-6 capped k5 receiver walk yields longer chains than either tested raw spacing control. The extra-word count yields a longer chain than the original count on E-PL8 1752. The original count yields longer chains than both neighboring counts on tested E-M1 Mark II and E-M5 Mark III normal files.

## Original evidence

tools/motif_receiver_chains.py at ad3d31e7d2da08149c2eafbc50c162ca0eb8393e was used with four raw.pixls.us CC0 normal ORFs. Chain lengths count transitions to a literal receiver exactly one nominal tile ahead. Each walk starts at the end of a literal source motif and uses the prescribed count to compute its endpoint before consulting receiver positions. A +1 or -1 endpoint fallback is eligible only after a missed exact adjacent receiver. The raw controls use exact 6W+12 pitch or a unique receiver within four bits of it.

| raw.pixls.us ID | Exact | Endpoint +1 | Endpoint -1 | Count -1 | Count +1 | Fixed pitch | Unique ±4 pitch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1752 | 1 | 1 | 1 | 1 | 3 | 0 | 0 |
| 1993 | 19 | 19 | 19 | 1 | 3 | 0 | 0 |
| 1998 | 25 | 25 | 25 | 1 | 3 | 0 | 0 |
| 3588 | 22 | 24 | 22 | 1 | 6 | 0 | 0 |

## Verification

A separate 2026-12-12 UTC run after the lead was posted matched all four original JSON records exactly. Two new public CC0 samples from the E-M1 Mark II and E-M5 Mark III lines were tested in High Res mode. Both retain a longer exact chain than both raw pitch controls and either neighboring word count. These are separate captures and the mode differs from the originals.

| raw.pixls.us ID | Exact | Endpoint +1 | Endpoint -1 | Count -1 | Count +1 | Fixed pitch | Unique ±4 pitch |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1996 | 30 | 30 | 30 | 2 | 7 | 1 | 1 |
| 3573 | 158 | 158 | 158 | 1 | 2 | 1 | 1 |

The very short E-PL8 chain is a counterexample to a single preferred word count across this cohort. The candidate trajectories and raw controls describe bit positions. They do not determine pixel mapping or a codec for the tested bodies.

## Reproduce

Use the listed CC0 manifest identities to create receiver-provenance.json, a JSON array of objects with the fields name, sha256 and licence. Supply the exact listed public name and path to that file for each run. Compare longest_chain in each chains result.

~~~text
python -I tools/motif_receiver_chains.py receiver-provenance.json --sample "PUBLIC NAME" "LOCAL FILE"
~~~

| raw.pixls.us ID | Public name | SHA-256 |
|---|---|---|
| 1752 | Olympus - E-PL8 - 16bit (4:3).ORF | 68400f859dea4be9a398fdc1f97613962b92d14b53d96531e2310b7dde2e674e |
| 1993 | Olympus - E-M1MarkII - 16bit (4:3).ORF | 0b433019e5fa61548d7eb0eb7bb90894251542c056da72355202382696d0ceb8 |
| 1998 | Olympus - E-M1MarkII - 16bit (4:3).ORF | 4bc52d99e4fbf2f09335a3301a4634bc261a98441edb824434ec069f7026cd71 |
| 3588 | OLYMPUS - E-M5 Mark III - 16bit (4:3).ORF | 24de6ac3bd5e668ee22fd0dbf2e344608949eb85f7342f28470ce709c9d51226 |
| 1996 | Olympus - E-M1MarkII - 16bit (4:3).ORF | eeb589558062114c1f4db00c2341eac6741fb345be871a40f3428600f84a95a2 |
| 3573 | Olympus - E-M5 Mark III - 16bit (4:3).ORF | 391f2f6ba712a517212cae53bfc9a313fc4d106d0b04d3b9af68a4ed2d5d944e |
