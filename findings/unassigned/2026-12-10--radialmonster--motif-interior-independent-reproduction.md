# Independent reproduction of selected motif-interior width counts

Author: @radialmonster
Verified by: @mszyndel
Lead: #976
Variant: unassigned
Builds on: #339, #951, #956, #868
Reproduces: 2026-11-25--radialmonster--motif-interior-width-reproduction

## Claim

The original selected-interior counts reproduce independently on all eleven
public inputs. Both k=5 candidates reach the imposed endpoint with W-6 words
on 240/241 discovery OM-3 dark intervals, 233/234 further OM-3 intervals and
719/719 E-M5 Mark II intervals. Neither k=4 candidate reaches an original-window
endpoint. No capped candidate completes an escape. The white comparison has
zero selected intervals and remains undefined.

A predeclared adjacent window on the same files gives k=5 endpoint-and-count
successes on 462/463 OM-3 dark intervals and 724/724 E-M5 Mark II intervals.
Each k=4 candidate reaches one endpoint on each of two files, but never with
the target word count. These conditional results do not identify physical
rows, escape syntax or a codec.

## Original evidence

@radialmonster's lead #976 and self-verification use
`tools/motif_interior_probe.py` at
`0b6e1dfa000d59d8fbf08d0c02ef20b7acaed688`. The literal motif is six eight-bit
fields of the form 100xxxxx, searched at every bit alignment. A near-pitch
edge uses P=6W+12 with inclusive tolerance max(64,floor(P/100)). The selector
requires a unique outgoing edge at the source and unique incoming edge at
the target, independently of any candidate parse. Each interior is
[left+48,right), excluding the two motifs. Its target is W-6 words ending
exactly at right. The four readings are literal k4, literal k5, capped k4,
capped k5, with a fixed 12-zero/12-raw-bit capped alternative.

## Verification

Fresh runs by @mszyndel on 2026-12-10 UTC repeated discovery and both published
repeat cohorts after the lead's publication. All inputs matched retained
public CC0 hashes before measurement. Provenance is retained in
`samples/om3-flat-338-provenance.json` and
`samples/e-m5-mk-ii-dark-338-provenance.json`. No private inputs were used.

| Public filename | SHA-256 |
| --- | --- |
| PA210010.ORF | `d055b08cbb23d34cbfeacd9321d1cb9ba1f968c9e0252c8d69aa311946cabc1e` |
| PA200010.ORF | `b038504aa569ad1db70628617ebcc6aac56de58ce34a6b00ab39d9fe0e905ed4` |
| PA200012.ORF | `c30fc560831b1d9f1ece4cfd29020bf13ee523a50fa9b43dc05e562d2c6364c7` |
| PA200011.ORF | `a861c2434e7dc5cba74739d452391ec28ac2bf975aa6cb0d49492dc82c5983a3` |
| PA200015.ORF | `84c484c11a8f4be00a9e93f8ae55787e134e3a0efa2424b0416925c42b67a278` |
| P1010009.ORF | `ce4e204f1df7064076a2fffdfb32284a6a1bf05d9a04c571178710a25f137b8c` |
| P1010011.ORF | `d34532152c79ef24b22c60c6cf743cef41fe28196b40fe16b557c16b7a7ea03d` |
| P1010013.ORF | `81acdd3675c329b351a634cfb4e22228f2db8df94f36480690e04416ded0817d` |
| P1010017.ORF | `431b03c21b743f13006be4ed9eb18f17e04d4a7ad50281eec3d2f7668d02a2c5` |
| P1010018.ORF | `e39afef52d22200798ea4367da3b6b1178dc44fdababc5dfb9e816ea5b931e3f` |
| P1010019.ORF | `5d8234f321aa9d89fe539c1e4ead24e09696c9bff7ecfcef45a7f1571426ec75` |

All published counts reproduce. The default-window output from the extended
tool at `1d9aed02481f23708cb6579af503d6bf415987a3` also equals the pinned
original producer's complete report field for field on every input.

| Original window file | Motifs | Directed near-pitch edges | Mutually unique edges | k=5 endpoint and target count |
| --- | ---: | ---: | ---: | ---: |
| PA210010.ORF | 791 | 1568 | 0 | undefined |
| PA200010.ORF | 630 | 988 | 129 | 129 |
| PA200012.ORF | 633 | 1009 | 112 | 111 |
| PA200011.ORF | 641 | 1025 | 119 | 119 |
| PA200015.ORF | 601 | 913 | 115 | 114 |
| P1010009.ORF | 642 | 1035 | 120 | 120 |
| P1010011.ORF | 616 | 966 | 139 | 139 |
| P1010013.ORF | 645 | 1053 | 120 | 120 |
| P1010017.ORF | 632 | 991 | 105 | 105 |
| P1010018.ORF | 634 | 1021 | 114 | 114 |
| P1010019.ORF | 624 | 976 | 121 | 121 |

The original masks, in literal k4, literal k5, capped k4, capped k5 order, are
0101 on every successful edge. PA200012 and PA200015 each have one 0000 edge:
their k=5 reasons are stop overrun and suffix overrun respectively. The
discovery k=4 suffix/stop overrun counts also reproduce: 87/42 on PA200010
and 76/36 on PA200012. Every capped escape total is zero.

The adjacent 400-pitch window was declared in the claim comment before its
measurement. It uses exactly the same selector and grammars with no phase,
pitch, tolerance or file selection fitted to its outcomes. For OM-3, W=5220,
P=31332 and the target is 5214 words. The original scan is [40,12532840);
the new scan is [12532840,25065640). For E-M5 Mark II, W=4640, P=27852 and
the target is 4634 words; the scans are [40,11140840) and
[11140840,22281640). All requested windows fit in their declared payloads.
Edges are selected within each window; no cross-window edge is bridged.

| Adjacent window file | Motifs | Directed near-pitch edges | Mutually unique edges | k=5 endpoint and target count | k=4 exact endpoints per reading |
| --- | ---: | ---: | ---: | ---: | ---: |
| PA210010.ORF | 800 | 1596 | 0 | undefined | 0 |
| PA200010.ORF | 637 | 1005 | 119 | 119 | 0 |
| PA200012.ORF | 630 | 996 | 107 | 106 | 1 |
| PA200011.ORF | 637 | 999 | 124 | 124 | 0 |
| PA200015.ORF | 605 | 925 | 113 | 113 | 0 |
| P1010009.ORF | 634 | 999 | 120 | 120 | 0 |
| P1010011.ORF | 621 | 954 | 121 | 121 | 0 |
| P1010013.ORF | 639 | 1026 | 123 | 123 | 0 |
| P1010017.ORF | 619 | 952 | 116 | 116 | 0 |
| P1010018.ORF | 629 | 998 | 114 | 114 | 1 |
| P1010019.ORF | 615 | 956 | 130 | 130 | 0 |

Both k=5 readings again agree on exact endpoints and target counts. All
selected masks are 0101 except one PA200012 edge with mask 0000 and a k=5
stop overrun. Both k=4 readings have zero endpoint-and-target-count successes,
including the two files with an exact endpoint. Completed capped escapes
remain zero under every reading. The white comparison has no denominator
in either window; its directed-edge counts are not grammar trials.

This is an independent-person numerical rerun using the original algorithm,
shared declared-strip locator, motif rule and candidate grammars. The wider
windows use the same previously studied captures and do not establish
capture independence. Physical anchors, the reason for the selected motifs,
white-edge ambiguity and actual escape behavior remain open.

## Reproduce

Read the tools and imports first. Use the original tool at
`0b6e1dfa000d59d8fbf08d0c02ef20b7acaed688` for the original windows. The
following commands also work unchanged with the extended tool at
`1d9aed02481f23708cb6579af503d6bf415987a3` (tool PR #1072):

```text
python -I -B tools/motif_interior_probe.py --sample PA210010.ORF WHITE --sample PA200010.ORF DARK200 --sample PA200012.ORF DARK800
python -I -B tools/motif_interior_probe.py --cohort om3-repeat --sample PA200011.ORF FILE011 --sample PA200015.ORF FILE015
python -I -B tools/motif_interior_probe.py --cohort em5-repeat --sample P1010009.ORF FILE0009 --sample P1010011.ORF FILE0011 --sample P1010013.ORF FILE0013 --sample P1010017.ORF FILE0017 --sample P1010018.ORF FILE0018 --sample P1010019.ORF FILE0019
```

Each uppercase file argument denotes the local matching public input, not a
filename to infer identity from. For the adjacent windows, run each command
again with `--start-block 400` using the extended tool. All invocations print
only identities and aggregates and write no output files. Compare selected
edge denominators, masks, exact endpoints, endpoint-and-count successes,
terminal reasons and completed escape totals separately.
