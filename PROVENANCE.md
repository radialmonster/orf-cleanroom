# Provenance of the compressed ORF decoder

**In plain words:** the compressed decoder works on the sample files, but we cannot show that its rules were found independently of other decoders. Treat it as a clean-room effort, not as verified clean-room.

## A second run by the other vendor's model did not find them either (2026-12-25)

DeepSeek, isolated and told nothing about images or formats, was given a fingerprint of one correct grid so it could not claim a false success. It did **not** solve the puzzle in about two days ([record](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-8081019819)). It is one open-weights model, so it does not show how hard the rules are to find: a more capable one might. It says nothing about how our own rules were learned.

## An outside comparison found no verbatim copying (2026-12-24)

As relayed by the owner: another agent compared our Python directly with the published dcraw source and found **no verbatim copying in the sections it reviewed**. It found the core equations and some branch logic closely corresponding, and the surrounding implementation different. It does not show how the rules were learned. Its author has read dcraw and must not write or change this decoder.

## Another model recalled these rules as dcraw's (2026-12-24)

A stronger OpenAI model was given the compressed data as an abstract number puzzle. It stated from memory that it looked like the Olympus coding in dcraw (GPL), and its output is **identical to our decoder** on all 8 files compared ([record](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-8016207215)). No dcraw code was opened here, so the attribution rests on that model's statement and on the earlier outside review.

Identical output is what any correct decoder of one format must give, so the match itself is not evidence of copying; it supports that the values are right. The concern is how the rules were obtained: at least one model can recall them from that GPL code. **Treat our compressed decoder as computing the same thing as that GPL decoder.** No code was copied, and the search program shows the rules can be re-derived from the files, but neither makes this a clean-room result. Anyone who needs certainty about using it, especially outside GPL terms, should get legal advice.

## A fresh session recalled the rules (2026-12-22)

A second session running the **same model and version** as the one that derived the rules (so not an independent mind), with no repository and none of this work, was given the word unpacker and 14 CC0 files. Within about nine minutes it produced a decoder identical to ours on those files and on 12 files held back from it ([record](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7964047977)). **It reported that the predictor form, the threshold 32 and the state rule came to mind from training before the files had shown them.**

This is a self-report, not proof, but it makes recall from training the likeliest explanation for the step the original log leaves unexplained. **A clean-room claim for the compressed decoder is not supported.** What can be said: no session was given, or seen to open, another decoder or its code; the compressed rules fit the files; and they were probably recalled by the model and then checked against the files.

## A search program found the same rules (2026-12-23)

A further session of the same model and version wrote a program that searches for the rules in the files. What it printed gives identical values to our decoder on 26 compressed files, 12 of them held back from it, including the threshold of 32 ([record](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7979885115)).

No final rule is typed into the program, as far as the parts read show. **The AI that wrote it chose what could be searched, and it logged a memory of this format before searching.** The result shows the rules follow from the files by a procedure that can be rerun; it does not show that nobody remembered them, so it is not a clean-room proof. The program is in [research/program-search](research/program-search/README.md) and has not yet been rerun by anyone else.

## A different vendor's model did not find them (2026-12-23)

A low-tier OpenAI model, run through Codex with no decoding hints, worked through one night and produced no decoder ([record](https://github.com/radialmonster/orf-cleanroom/issues/1414#issuecomment-7993767951)). It did not record its ideas early enough to meet the pass rule. One weak model failing says little either way.

## Status
The compressed decoder is a **clean-room effort whose provenance is unverified**. It should not be presented as verified clean-room.

## What an outside review found
A reviewer reviewed `main` at commit `c2e6bf9cad15219684abfd80e6892ac47d02a487` and reports, having confirmed it independently, that the compressed decoder closely matches dcraw: the same two alternating lanes, the same adaptive-width cutoffs, the same signed residual and state update `(3*h + state) >> 5`, and the same predictor switch at 32. The agent that made the rules has not opened dcraw and has not checked this. The reviewer's source link is deliberately not repeated here.

The match warrants disclosure. It does not show whether the rules came from the file experiments, from AI model training, or from another source. A correct decoder can reach the same rules independently.

## How the rules were made
- An AI coding agent, working for @radialmonster, proposed and tested the value rules (side bits, state, predictor) on 2026-12-22. The two-lane word framing is earlier work by @mszyndel (lead #1378), who attested to using no other decoder sources or outputs.
- The agent's training data may include other raw decoders or descriptions of them. This cannot be inspected or ruled out.
- The averaging branch has no derivation from first principles. A test plan [recorded at 07:06](https://github.com/radialmonster/orf-cleanroom/issues/1411#issuecomment-7940699187) already listed the rounded-down average and a condition that both differences be within a limit (1, 2, 4 or 8) among its candidates. The log shows the lead-up: in trial decodes of dark frames (06:57 to 06:59) the plain average kept every value in range while left + above - upper-left did not; fixed weightings of the neighbours then fitted the measured correlations equally well and none gave clean noise (07:00 to 07:01); the plan for a family of rules that switch by case followed. The split into "between" and "outside" matches the median edge detector already in use; no reason is recorded for the split by a difference limit.
- The state constants and the threshold 32 were chosen by searches over candidates on the sample files. See the timeline below.
- Tests of nearby alternatives, exactness evidence and the test of the specification all came after the winning rules were known. They bear on whether the rules are correct, not on where the ideas came from.
- A second decoder written from the specification matched all 87 output fingerprints. Its author was a fresh session of the same kind of AI model, told to stay isolated, with no technical restriction. Its four tool calls stayed inside its test folder. This shows the specification is complete, not that it is independent.
- All value rules are self-verified.

## Tool access
The log of the deriving session (2026-12-22, from 03:41 UTC) has no tool call that fetched, imported or ran another decoder. The LibRaw library is preinstalled in that machine's system image; no call used it. The log does not cover earlier sessions or anything done outside it.

## @radialmonster's earlier testing of another decoder
Before starting this repository, @radialmonster publicly reported running LightCraft pull request #360 on 104 Olympus files and reproducing its 13 pinned results. The reviewer reports that LightCraft rejected that decoder on provenance grounds, because its authoring process used implementation-derived text and LibRaw as a reference.
Report: https://github.com/storytold/lightcraft/pull/360#issuecomment-6072823092 (not opened by the agent that wrote this draft).

## The agent and LightCraft #360
- **Implementation:** the deriving session's log shows no call that opened or fetched it. Earlier sessions and training data are not covered.
- **Output:** the log mentions LightCraft only where repository documents name it as a user of this work. No LightCraft output appears in it. Whether anything from @radialmonster's test reached the repository earlier, for example through leads or prompts written before this session, the agent cannot tell.

## The owner's answer
@radialmonster was asked on 2026-12-22 whether they read the implementation in LightCraft #360, and whether any of its output informed this repository's hypotheses, code or tests. They answered neither with yes or no and left the handling to the agent. **Both questions remain open.** The public test report above is under their account, but it does not establish who read the code.

## What @radialmonster's LightCraft session reports
On 2026-12-22 a separate AI session that worked on LightCraft, for the same owner, was asked what reached this repository. It was asked to leave out all decoder details, and @radialmonster passed its answer on. The points below are its report; the agent that keeps this file has not opened its records.

- **Exposure in LightCraft work:** its session logs from 2026-11-17 onwards show no fetch or read of LightCraft #360's code, description or changes. Draft files dated 2026-10-09 and 2026-10-10 show that an earlier LightCraft session drafted a pull request using material from #360, and a comment for it. Logs from then no longer exist, so how the material was obtained is not on record. Whether the drafts were posted was not checked.
- **Running it:** it found no record of #360 being run on photos. It has no logs from before 2026-11-17. A later review of this file notes that the logs do not cover when the test in the public report took place, so the two are compatible.
- **Carried into this repository:** no record. The drafts are older than this repository (created 2026-10-18). It found no record of #360 material being used to develop this decoder: apart from this file, which links to #360, it saw no reference to it in the files, commits, issues or pull requests. The owner's two other local sessions on this project (2026-12-21 and 2026-12-22) never mention it and touched no LightCraft path.
- **Not covered:** prompts given to cloud sessions, cloud session logs, and whether LibRaw, rawspeed or dcraw were ever read by LightCraft sessions.

So no transfer is on record, but the exposure was real in the owner's earlier work and part of the period has no logs. The status above does not change.

## Source trail by part
A later review traced the "Builds on" links behind the merged decoder, and @radialmonster passed it on. It found no link in those chains that uses LightCraft #360 as a source.

| Part | What the public trail shows | How strong |
| --- | --- | --- |
| Word boundaries and adaptive widths | Token measurements in [#11](https://github.com/radialmonster/orf-cleanroom/issues/11), the framing question in [#197](https://github.com/radialmonster/orf-cleanroom/issues/197), a fixed-width candidate ([#951](https://github.com/radialmonster/orf-cleanroom/issues/951)) that failed whole-file tests ([#1375](https://github.com/radialmonster/orf-cleanroom/issues/1375), [#1376](https://github.com/radialmonster/orf-cleanroom/issues/1376)), then the two-lane rule from @mszyndel in [#1378](https://github.com/radialmonster/orf-cleanroom/issues/1378), with two earlier failed versions disclosed and an attestation of no other decoder material. Reproduced on the 55 original files and tested unchanged on 87 more ([#1384](https://github.com/radialmonster/orf-cleanroom/pull/1384)) | Strongest |
| Low bits and same-colour neighbours | A same-colour pattern seen by another contributor in October ([#338](https://github.com/radialmonster/orf-cleanroom/issues/338)); predictions [recorded before opening three reserved dark frames](https://github.com/radialmonster/orf-cleanroom/issues/1404#issuecomment-7940318591), which all held ([#1411](https://github.com/radialmonster/orf-cleanroom/issues/1411)) | Strong, from files |
| State update and predictor | Carried state found in the files ([comment](https://github.com/radialmonster/orf-cleanroom/issues/1411#issuecomment-7941522337)); constants and limit chosen by searches; the average and a both-differences condition were candidates in a [plan recorded at 07:06](https://github.com/radialmonster/orf-cleanroom/issues/1411#issuecomment-7940699187), with smaller limits; alternatives to the final rule tested afterwards ([#1421](https://github.com/radialmonster/orf-cleanroom/pull/1421)) | Thinnest: this is where "unverified" rests |

The verification in #1384 was run from @radialmonster's account by an AI agent, so it is a second contributor to the lead but not a person independent of this project.

## Public precedent for the average and the switch
Checked after a later review asked where the branch came from.

- **Olympus patent [US7715639B2](https://patentimages.storage.googleapis.com/6a/bb/61/08080c12803cd9/US7715639.pdf), Formula 8** (checked in the patent): the average of the left and upper pixels, "when the image is comparatively flat". Formula 1 is the median edge predictor. The patent says predictors may be combined. Its flatness thresholds are 3 and 15 and serve a different purpose. It gives no switch at 32.
- **Olympus patent [US7333035B2](https://patentimages.storage.googleapis.com/6b/b4/8d/022f2a5826dcae/US7333035.pdf) and its Japanese version [JP4427003B2](https://patentimages.storage.googleapis.com/e0/76/bf/1ca89a4b3c0c8d/JP4427003B2.pdf)** (checked on the page images): the same Formula 8 average. Their flatness thresholds are **15 and 31**, "no greater than", read from FIG. 13 in both. They are compared with the size of the preceding prediction errors to choose the code parameter k, not with neighbour differences to choose a predictor. The decoder's switch is "both differences at most 32"; on the samples 31 fails for that switch ([#1421](https://github.com/radialmonster/orf-cleanroom/pull/1421)). The closeness of 31 to 32 is noted; no link is established. The deriving session's log shows no read of these two documents.
- **Japanese patents linked in [PATENTS.md](PATENTS.md)** (read in Japanese): [JP4500213B2](https://patentimages.storage.googleapis.com/de/e8/23/21fc50ecf36616/JP4500213B2.pdf) and [JP4493551B2](https://patentimages.storage.googleapis.com/c2/26/72/4767bd56c305cc/JP4493551B2.pdf) give the same average formula; JP4500213B2 sets its flatness thresholds to 3 and 15. JP4468858B2 and JP4869149B2 do not mention an average. A search of the four texts found no limit of 32 for a predictor switch. The pages PATENTS.md links were later downloaded; a text search found no predictor switch at 32 in them. Text extraction of patents can be wrong, so figures quoted here were checked on page images.
- **ITU-T T.81 and T.87** (from memory of the public standards): the left/above average is lossless predictor 7 in T.81; the median edge predictor is from JPEG-LS. Neither gives a switch at 32.
- **Lead [#1222](https://github.com/radialmonster/orf-cleanroom/issues/1222)** (2026-12-12): compared rounding of an average predictor on OM-3 files under an earlier reading of the data.
- **What the deriving session had seen:** the log shows no read of the patent's Formula 8 text. It saw #1222's title in listings. It named T.81 and T.87 predictors at 05:46.
- **The limit 32:** no older lead, patent or specification found by the review or this check prescribes it for this switch. The record attributes it to testing on the samples.

Whether the winning combination drew on any of these, or on training, is not recorded.

## What would strengthen the provenance
A person who has not seen the relevant decoders deriving the value rules from the files, and legal advice if acceptance by another project matters. Another AI session does not provide independence.

## Dated timeline of the value rules

All times 2026-12-22 UTC, taken from the session log. "First appeared" means the first time the idea occurs in the log. The log keeps only summaries of the agent's reasoning, so why an idea was first proposed is often not recorded. Framing (words and lanes) was already published: #1378, merged as a finding in #1379 at 03:32.

### Summary
| Rule | First appeared | How it was found, as recorded | Tested afterward | Not recorded |
|---|---|---|---|---|
| Number is `4*m + low` | 05:50 as a candidate | First words of files looked like four times the number plus two bits; then neighbour correlations on dark frames, predictions written before opening three further darks (06:50 to 06:53); lead #1411 opened 07:02 | Part of all later decodes and #1421 to #1435 | Why that form was first proposed, beyond the first words |
| Sign: `~m` if the top bit is set | 05:50 as one option among `m`, `-m`, `-m-1` | Dark frame histograms under the readings (06:53 to 07:01); settled once the state offset was found (07:15 to 07:22) | Dark and scene decodes | Why these options were listed |
| A carried state exists | 07:15 to 07:18 | Differences centred on 0 or 4 depending on earlier words in the same lane | Dark frame decoded without the earlier drift (07:20) | |
| State `(3*h + state) >> 5` | 08:51 (rule shape), 08:52 (constants) | The offset was about one eleventh of the first value, suggesting `(A*h + B*state) >> S`; exhaustive search S 0 to 8, A and B 0 to 2^S, keeping the longest run near black on dark frame P1010009 | Three full dark frames (08:58: drift remained); 15 constant variants (09:09 to 09:17); uniqueness test with rule recorded first (11:21 to 11:32); #1421 | |
| Predictor: median edge detector | 05:46 among public predictors (ITU-T T.87, from memory); chosen 08:50 | Compared switching rules on simulated sensor noise; it matched the real differences | Dark and scene decodes, first pictures (09:03) | The standard itself was not opened |
| Averaging case `(W + N) >> 1` | 05:46 to 05:49 as a plain predictor; 07:06 as a candidate under a both-differences condition | Candidate family written down before testing (07:06; that search did not settle it). Taken up again at 09:17, when a steady upward drift suggested averaging and rounding down | See next row | Why a difference limit was included; any derivation from first principles |
| Condition: both distances at most 32 | 09:17 to 09:23 | Search over limits 1, 2, 4, 8, 16, 32, 64, 4000; conditions both, either, sum, W against N; four averaging forms; on dark P1010011 and scene 1995. The first pass favoured 4 and 16; a second pass on whole frames found 32 clean; 31 and 33 failed | Whole frames including two not used to choose (09:34 to 09:46); all compressed files (09:55 to 11:06); #1421 | |

### Publication of the rules
- 07:02 lead #1411 (side bits)
- 09:08 lead #1414 (first decode, median predictor); updated by 09:46 with the averaging case
- 11:07 finding #1417

### Tests after the rules were known
- 11:43 #1421: close alternatives fail
- 12:08 #1423: blank margins decode to 0
- 14:05 #1430: constant edge in a wide frame
- 14:27 #1431: decoder written from the specification alone matches 87 fingerprints
- 15:52 #1435: blown highlights decode to 4095

### Correction
Earlier text (specs/V1.md S0, #1414 and replies in the session) said the searches for the state constants and the limit were not recorded step by step. They are not in the repository, but the session log records both.

### Source
Session log archive, SHA-256 `12cb79b8bb26a7978d27317fe1ec88f59a9f8c180dbbefe05b0f059dbad48832`, made at 16:31 UTC. It contains private details and is not published.
