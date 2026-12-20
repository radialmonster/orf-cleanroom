# Independent reproduction of corrected candidate drift bands

Author: @radialmonster
Verified by: @mszyndel
Lead: #1225
Variant: unassigned
Builds on: #1222, #1213, #197
Reproduces: 2026-12-12--radialmonster--om3-candidate-drift-bands

## Claim

The corrected top/left-only drift bands and all published candidate rounding-drift figures reproduce independently. An additional High Res capture has negative mean drift for all three averaging conventions at both depths, limiting transfer of the sign reversal seen on the original normal/High Res holdouts.

## Original evidence

The corrected finding supersedes the band wording of the original #1222 finding. It uses the earliest longest shared exact-receiver chain, ordinary candidate word ordinals 64–127 and the adjacent-suffix diagnostic. The first 256 available chain nodes are partitioned into complete 32- or 64-row blocks. Candidate predictors have zero boundaries and two-index left/upper neighbors. No physical row origin is established.

The correction retains eight skipped rows at the top and eight skipped columns at the left. Both drift bands include the bottom and right edges: rows 8–11 versus 28–31 at depth 32, or 8–11 versus 60–63 at depth 64, always columns 8–63 and 224 values per band.

## Verification

A new run by @mszyndel on 2026-12-20 UTC uses unchanged tools/nominal_predictor_grid_probe.py at 9bdbbe2. Source inspection confirms the retained slices in summarize, including the bottom and right edges. All 48 published drift values match at six decimals, together with all displayed complete/proposed block counts. These include PA200010 at depth 64, whose three values were published in prose. The existing three grid synthetic tests pass.

Every original file was replayed at both depths. PB040043.ORF was fixed in advance as an additional High Res input absent from this finding; it was studied in other investigations and is not an untouched scene. PA200012 and PA210010 at depth 64 also broaden the displayed source table. No model, chain criterion, margin or depth was selected by these outcomes.

| Public CC0 sample | Rows | Complete/proposed blocks | Floor mean drift | Ceiling mean drift | Exact half mean drift |
|---|---:|---:|---:|---:|---:|
| PA200010.ORF | 32 | 8/8 | -3.700892857 | 3.656808036 | 0.044820930 |
| PA200010.ORF | 64 | 4/4 | -6.222098214 | 6.435267857 | 0.071484142 |
| PA200011.ORF | 32 | 8/8 | -3.718750000 | 3.674665179 | -0.042759137 |
| PA200011.ORF | 64 | 4/4 | -6.356026786 | 6.193080357 | -0.193443727 |
| PA200012.ORF | 32 | 8/8 | -12.030691964 | -4.583147321 | -8.187061056 |
| PA200012.ORF | 64 | 4/4 | -20.500000000 | -7.914062500 | -14.148514227 |
| PA200013.ORF | 32 | 8/8 | -11.952566964 | -4.540736607 | -8.287318936 |
| PA200013.ORF | 64 | 4/4 | -19.407366071 | -6.983258929 | -13.312214277 |
| PA200014.ORF | 32 | 8/8 | -11.641183036 | -4.159040179 | -7.903773796 |
| PA200014.ORF | 64 | 4/4 | -19.744419643 | -7.106026786 | -13.382890787 |
| PA200015.ORF | 32 | 8/8 | -11.962053571 | -4.476004464 | -8.325022930 |
| PA200015.ORF | 64 | 4/4 | -20.272321429 | -7.734375000 | -14.034892020 |
| PA210010.ORF | 32 | 8/8 | -59.166852679 | -51.505580357 | -56.134326250 |
| PA210010.ORF | 64 | 4/4 | -100.686383929 | -87.816964286 | -96.117474661 |
| PB040038.ORF | 32 | 8/8 | -3.633370536 | 3.787388393 | 0.030525058 |
| PB040038.ORF | 64 | 4/4 | -6.214285714 | 6.327008929 | 0.075871189 |
| PB040042.ORF | 32 | 8/8 | -3.510044643 | 3.937500000 | 0.215402125 |
| PB040042.ORF | 64 | 4/4 | -5.027901786 | 7.475446429 | 1.169630454 |
| PB040043.ORF | 32 | 2/2 | -9.828125000 | -2.270089286 | -6.000771354 |
| PB040043.ORF | 64 | 1/1 | -31.330357143 | -18.834821429 | -25.470921409 |

PB040043.ORF supplies only two 32-row blocks and one 64-row block from the fixed longest chain. All three averaging conventions have negative mean drift on that support. This limits generalization of the earlier holdout sign reversal, without contradicting the original file-specific comparisons. Regrouping the same chain nodes at two depths is not independent scene evidence. Shared candidate geometry, value assembly and predictor assumptions leave camera arithmetic and physical neighbors unresolved.

All inputs match the retained public CC0 provenance: PA samples in samples/om3-flat-338-provenance.json and PB samples in samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json. No unavailable inputs were used.

| Public sample | SHA-256 |
|---|---|
| PA200010.ORF | b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4 |
| PA200011.ORF | a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3 |
| PA200012.ORF | c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7 |
| PA200013.ORF | b714b28697a94081b83d7dd6127ed295f3ffbf6045b098a93381e373f8e3b946 |
| PA200014.ORF | 49d1719d4120da07911488060c35f8d47dd76b9fc03c328d3cea8a190e298fca |
| PA200015.ORF | 84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278 |
| PA210010.ORF | d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040042.ORF | 3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993 |
| PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |

## Reproduce

Use the unchanged tool at 9bdbbe2. Substitute verified local paths for each second filename. Run each command once with --rows 32 and once with --rows 64.

~~~text
python -I -B tools/nominal_predictor_grid_probe.py samples/om3-flat-338-provenance.json --rows 32 --sample PA200010.ORF PA200010.ORF --sample PA200011.ORF PA200011.ORF --sample PA200012.ORF PA200012.ORF --sample PA200013.ORF PA200013.ORF --sample PA200014.ORF PA200014.ORF --sample PA200015.ORF PA200015.ORF --sample PA210010.ORF PA210010.ORF
python -I -B tools/nominal_predictor_grid_probe.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --rows 32 --sample PB040038.ORF PB040038.ORF --sample PB040042.ORF PB040042.ORF --sample PB040043.ORF PB040043.ORF
~~~

For each record, arithmetic-mean the signed vertical_mean_drift over complete blocks separately for floor_mean, ceil_mean and unrounded_mean. Read complete_blocks and proposed_blocks without replacing unavailable blocks. The one-off count below reads saved aggregate tool output and prints only counts and mean drifts; source-file inspection supplies the explicit band endpoints above.

~~~python
import json
for line in open("grid-results.jsonl", encoding="utf-8"):
    r = json.loads(line)
    blocks = r["blocks"]
    values = [sum(b[m]["vertical_mean_drift"] for b in blocks) / len(blocks)
              for m in ("floor_mean", "ceil_mean", "unrounded_mean")]
    print(r["sample"], r["rows"], r["complete_blocks"], r["proposed_blocks"], values)
~~~

