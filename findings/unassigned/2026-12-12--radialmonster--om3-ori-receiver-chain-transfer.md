# Fixed-count receiver chain support varies among public OM-3 ORIs

Author: @radialmonster
Verified by: @radialmonster
Lead: #1189
Variant: unassigned
Builds on: #1183, #197

## Claim

On the two original public raw.pixls.us OM-3 ORIs and one normal ORF, no tested exact, one-bit, word-count or raw-pitch receiver rule produces a chain longer than one transition. Two further raw.pixls.us ORIs reproduce that limit. Two Zenodo ORIs have longer exact receiver chains and show gains from a one-bit positive fallback.

## Original evidence

The merged tools/motif_receiver_chains.py at ad3d31e7d2da08149c2eafbc50c162ca0eb8393e runs a fixed W-6 capped k5 walk from each complete eligible literal six-field motif, before comparing the predicted position with the raw receiver roster. The graph only accepts receivers exactly one nominal tile ahead. Table cells list total edges followed by longest chain length in transitions.

| Input | Eligible sources | Exact | Endpoint +1 | Endpoint -1 | Count -1 | Count +1 | Fixed pitch | Unique ±4 pitch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 7796 | 11568 | 1/1 | 1/1 | 2/1 | 1/1 | 1/1 | 5/1 | 13/1 |
| 7800 | 11607 | 2/1 | 2/1 | 4/1 | 0/0 | 1/1 | 0/0 | 3/1 |
| 7804 | 11788 | 2/1 | 2/1 | 3/1 | 1/1 | 2/1 | 1/1 | 5/1 |

7796 is a separate normal ORF comparison. The following CC0 identities and actual SHA-256 hashes were checked against the repository provenance.

- 7796, OM System - OM-3 - 16bit (4:3).ORF, SHA-256 1cee7deb661e45101ab3ca6c4240d24ed949b167ed423703fca15c09dd8ec176
- 7800, OM System - OM-3 - 16bit (4:3).ORI, SHA-256 5640fb1a2ceff83d3678f46a7acdabd9ec393d318718c9c48a9c650afe7a7c58
- 7804, OM System - OM-3 - 16bit (4:3).ORI, SHA-256 bcc05bd57e78cbbb308a596f97987975f7167b17768d8c2d536c87e0c34298e0

## Verification

On 2026-12-12 UTC, a fresh run after the lead was posted reproduced all three original JSON records exactly. Additional raw.pixls.us ORIs 7798 and 7802 reproduced the longest-chain limit. Separately, Zenodo record 23923547 supplied PB040042.ORI and PB040043.ORI. Both have declared payload width 5220, as do the five raw.pixls.us files in this test.

| Input | Eligible sources | Exact | Endpoint +1 | Endpoint -1 | Count -1 | Count +1 | Fixed pitch | Unique ±4 pitch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 7798 | 11542 | 1/1 | 1/1 | 1/1 | 1/1 | 0/0 | 0/0 | 3/1 |
| 7802 | 11880 | 2/1 | 4/1 | 4/1 | 1/1 | 0/0 | 3/1 | 10/1 |
| PB040042.ORI | 4893 | 2589/33 | 2737/38 | 2589/33 | 11/1 | 35/1 | 0/0 | 0/0 |
| PB040043.ORI | 1367 | 77/3 | 93/4 | 77/3 | 25/1 | 61/2 | 0/0 | 0/0 |

- 7798, OM System - OM-3 - 16bit (4:3).ORI, SHA-256 6fab41a21d5c8c0469619049888b0a36c7b260d893e3c35c174044b7293e9d43
- 7802, OM System - OM-3 - 16bit (4:3).ORI, SHA-256 2f8c0363376fe1c4f669f1c6c881611e8a71e39320bbac3c691405583b671cf2
- PB040042.ORI, PB040042.ORI, SHA-256 739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a
- PB040043.ORI, PB040043.ORI, SHA-256 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f

PB040042.ORI has 2,589 exact edges and a longest chain of 33. The positive fallback raises this to 2,737 edges and 38 transitions. PB040043.ORI has 77 exact edges and a longest chain of three, rising to 93 edges and four transitions. Both Zenodo ORIs have zero edges under either tested raw pitch control. Results are specific to these cohorts and rules. Acquisition conditions and independent physical sample coordinates remain open.

## Reproduce

For the numbered raw.pixls.us samples, prepare receiver-provenance.json from the listed public names and SHA-256 hashes. Use a JSON array of objects with name, sha256 and licence set to CC0. Run the merged evaluator with each public name and the original file path. For Zenodo, the manifest already contains the two inputs.

~~~text
python -I tools/motif_receiver_chains.py receiver-provenance.json --sample "PUBLIC NAME" "LOCAL FILE"
python -I tools/motif_receiver_chains.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040042.ORI PB040042.ORI --sample PB040043.ORI PB040043.ORI
~~~

Compare edges and longest_chain under chains.
