# The fixed OM-3 tail tests repeat on six ORFs and two ORI companions

Author: @radialmonster
Verified by: @radialmonster
Lead: #1083
Variant: unassigned
Builds on: #1051, #951, #87

## Claim

On the six original public OM-3 ORFs, no literal or capped k4/k5
reading closes at the start of the maximal terminal-one run. Only
PB040038.ORF closes at the declared strip end, with two words under
either k4 reading. The unchanged test on two predeclared ORI companions
also finds no exact closure after trimming terminal ones. At the full
strip end, PB040043.ORI closes under either k5 reading instead.

## Original evidence

Lead #1083 used tools/motif_tail_boundary_probe.py from PR #1082 at
b0d997a7b7f132685b66d04a42d5dd331ebe3e6c. The candidate W*H walk from
#1051 fixes the tail start. The two cuts are the declared strip end and
the start of the maximal terminal-one run. The lead reports the listed
six ORFs and predeclares the two ORI companions for a new run.

## Verification

A fresh post-publication run used the same commit and verified all eight
public file identities and SHA-256 against the retained CC0 provenance.
The official Zenodo catalogue for record 23923547 still declared CC0.
The six original measurements were compared before the companion files
were measured. All six matched the published tail start, tail length,
one-count, maximal terminal-one run, endpoint decisions, complete word
counts and remaining bits. The error stage of every nonzero original
remainder was suffix overrun. Four synthetic tests passed. The finder
and verifier are the same person.

Complete words / unconsumed bits are shown below. Literal and capped
readings agree for each width at both cuts on all eight files, and no
capped escape completes at either cut.

| File | Tail start bit | Tail bits | Tail ones | Terminal ones | Full k4 | Full k5 | Before-run k4 | Before-run k5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| PB040037.ORF | 125143235 | 1325 | 634 | 6 | 222/4 | 218/3 | 221/4 | 217/3 |
| PB040038.ORF | 122570909 | 11 | 5 | 3 | 2/0 | 1/5 | 1/3 | 1/2 |
| PB040039.ORF | 122620237 | 67 | 35 | 5 | 11/4 | 11/1 | 10/5 | 10/2 |
| PB040041.ORF | 124590320 | 1176 | 578 | 1 | 194/7 | 194/3 | 194/6 | 194/2 |
| PB040042.ORF | 301032309 | 51 | 18 | 1 | 8/4 | 8/3 | 8/3 | 8/2 |
| PB040043.ORF | 301638632 | 1960 | 847 | 2 | 326/5 | 326/4 | 326/3 | 326/2 |
| PB040042.ORI | 124812999 | 1345 | 654 | 4 | 229/3 | 222/1 | 228/5 | 221/3 |
| PB040043.ORI | 129164946 | 105590 | 53391 | 4 | 17781/2 | 16958/0 | 17780/3 | 16957/2 |

Both companions have 3912 complete candidate blocks and nonempty
shortened tails. Their nonzero remainders are also suffix overruns.
The differing exact full-end hits do not identify a common tail
reading. The cut before terminal ones is descriptive, not a proof of
padding. These are related captures, not independent scenes, and
nothing here identifies physical framing or an actual tail grammar.

| Zenodo 23923547 filename | Full SHA-256 |
| --- | --- |
| PB040037.ORF | 101a4ea0f441f9a7d8e2ec4ad1f1cd2ef6db6d94591514b45e114f42732b7d0d |
| PB040038.ORF | 6f1c8b303ab79f451b77794680d06c3fcb3fde8c4e653152e1e9383259cfdbdb |
| PB040039.ORF | 48775195def2ce068e5446ef7304a889c696eb51b7de49104848e9ee8f475aa3 |
| PB040041.ORF | 49fe546414c5d7f940a8d9f5a0f59d4d2cb931981c79efaa014d6acb49e2d28f |
| PB040042.ORF | 3e882c41da14e270e8ae3520d0912918eade461b350e40fa77909e50e8ecb993 |
| PB040043.ORF | d9ce9fa84d04f9771b6bccd3f6e593184f7705d44db1d4fb88d1b4f9f039d5ea |
| PB040042.ORI | 739aba0cd4722517f7e08a3e00ab558b6ac8d06127960831ed03ae82af10106a |
| PB040043.ORI | 479e26df0901c13ee02543182db337015a2d7037f92aa0aa881f9477935fc24f |

## Reproduce

Use the exact verified CC0 downloads from [Zenodo
23923547](https://doi.org/10.5281/zenodo.23923547), retained in
samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json.
Keep files outside the checkout and compare the SHA-256 above.
From the pinned revision:

    python -I -B tools/test_motif_tail_boundary_probe.py
    python -I -B tools/motif_tail_boundary_probe.py --sample PUBLIC_NAME SHA256 FILE
    python -I -B tools/orf_signature.py FILE

Run the endpoint command for all six ORFs before scoring the
two ORIs. Compare exact per-reading status, word count, escape
count and remainder. No private inputs are required.
