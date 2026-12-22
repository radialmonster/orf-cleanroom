# Patent source notes

Reviewed 2026-10-21. Builds on [lead #196](https://github.com/radialmonster/orf-cleanroom/issues/196).
These are primary method references, not findings that any patent is implemented
in ORF. Descriptions below are paraphrases of publication text, including machine
English translations; relevance assessments are research judgments. No images,
patent drawings or decoder implementations were used in this review.
The user supplied the patent identifiers; this review consulted primary patent
publications only. The user's earlier discovery process was not audited.

## Olympus sources

For a Japanese-origin publication, check the Japanese text and printed
figures for the specific clause before using it to design a sample test.
Keep the corresponding U.S. publication for comparison and record any
conflict by figure, table, paragraph or equation.

### JP4468858B2 / US7259698B2: bounded-prefix codes and control markers

Japanese sources: [published application JP2006339990A](https://patents.google.com/patent/JP2006339990A/ja)
and [grant JP4468858B2](https://patentimages.storage.googleapis.com/1e/52/aa/0ed52d5dd6f0ba/JP4468858B2.pdf).
Grant paragraphs 0068-0069 and 0074 (p. 12) give the same respective marker
lengths and second-embodiment formula recorded below. Paragraphs 0079-0080
(p. 13) describe zero fill to a byte boundary before the second-embodiment
marker and allow one fill as an alternative. This describes pre-marker
packing and leaves the ORF strip-end rule open.

[Publication text](https://patents.google.com/patent/US7259698B2/en), read 2026-10-28; original assignee Olympus Imaging and inventor Takashi Ishikawa are as listed in the publication record. The described encoder uses a capped zero prefix and a second encoding for larger upper-part values; it retains a fixed-width lower part. In its stated example, D=15, k=5 and max_prefix=12. This is a conditional example, not an ORF specification.

The first embodiment describes 48 zero bits as a control marker, with preceding packing to a byte boundary. The second describes a 48-bit marker of 47 zero bits followed by one, followed by encoded data; it also describes packing before an inserted marker. Its general second-embodiment expression makes the zero-run length `8 * floor((max_prefix + 2*D)/8) + 7`. With the patent's D=15 and max_prefix=12 this gives 47; with the hypothetical D=12 and max_prefix=12 it gives 39. The latter parameter choice is an arithmetic illustration, not a parameter assignment stated for an ORF file.

The independently reported 87-file initial-token census in `2026-10-21--radialmonster--four-payloads-start-q47` found 39 initial zero bits followed by one on 83 files and 47 followed by one on four. These literal prefixes coincide with the two illustrated run lengths. The census used a k=5 candidate parse that consumes five suffix bits after the one; the patent's second-embodiment marker itself ends at that one and then the next encoded data begin. Therefore the existing token count does not establish a marker boundary or prove the patent grammar. Initial padding, strip placement and other bitstream explanations remain possible; inventor/assignee and a pattern match do not establish implementation. The patent does not specify that a marker must recur within each payload or fix its insertion schedule.

The observed first-word bits in `2026-10-28--radialmonster--fixed-capped-prefix-first-escape` also give a **post-hoc conditional bound**, without another sample scan. Assume the second-embodiment marker at payload bit zero, fixed k=5 and fixed D. The marker formula permits max-prefix A=10..17 for D=15/47 zeros and A=8..15 for D=12/39 zeros. Under the A=12 test, the observed word begins with twelve zeros followed by the D-bit value v. For another A, if A<12 then the candidate D-bit value is `v >> (12-A)`; if A>=12 and the extra A-12 observed bits are zero, its range is `v << (A-12)` through `(v << (A-12)) + 2**(A-12)-1`, since trailing bits beyond the measured word are unknown. The escape branch requires a value of at least `32*A`.

| D | Observed v | Files | Conditional result among marker-compatible A |
|---:|---:|---|---|
| 15 | 0 | 7267, 7269, 7801 | All A=10..17 impossible under this fixed single-block assumption. |
| 15 | 256 | 7803 | A=10..12 impossible; A=13..17 not ruled out by these bits. |
| 12 | 33 | 1995 | All A=8..15 impossible under this fixed single-block assumption. |
| 12 | 65 | 1993, 1997 | A=8..14 impossible; A=15 gives the possible interval 520..527. |
| 12 | 0 | 1998 | All A=8..15 impossible under this fixed single-block assumption. |

These bounds retain every completion of the unknown trailing bits; a permitted range is not evidence that the corresponding parameter occurs. They do not address different marker alignment, D, k, interior controls or adaptation, and do not assign decoded values or establish a camera codec. The D=12 choice and this range analysis follow already observed data, so neither is blind confirmation.

A useful next test would first freeze exact candidate parameters, initial alignment, escape branch, and expected marker scheduling from a stated source or independent metadata; preserve initial and interior marker candidates separately, use matched null controls and held-out captures, and report mismatches and undefined cases. Searching for a preferred long zero run or shifting the parse after seeing these known prefixes would not independently establish framing. No sample was newly measured in this source review.

### JP4500213B2 / US7715639B2: prediction-error filtering and adaptive k

Japanese sources: [published application JP2006325130A](https://patents.google.com/patent/JP2006325130A/ja)
and [grant JP4500213B2](https://patentimages.storage.googleapis.com/de/e8/23/21fc50ecf36616/JP4500213B2.pdf).
On p. 11 of the Japanese grant, the printed Equation 14 and paragraph 0056 both use the current index `i` for the corrected error.
The [U.S. grant](https://patentimages.storage.googleapis.com/6a/bb/61/08080c12803cd9/US7715639.pdf)
prints subscript `1` on the left of Formula 14 (col. 8, line 64), while its
accompanying prose specifies `i`. Use the current index `i`, as the synthetic
probe already does.

[Publication text](https://patents.google.com/patent/US7715639B2/en), read 2026-10-28. The described example separates the least significant bit of a prediction error before a recurrence, then uses the corrected error and flatness state to determine a Golomb-Rice parameter. These are public patent methods, not established ORF syntax.

For signed integer error `P` and previous correction `Cprev`, formulas 10, 11, 13 and 14 specify `P_even = 2*floor(P/2)`, low bit `L = P-P_even`, `C = floor(P_even/2)+floor(Cprev/2)` and corrected error `E = P_even-C`. Formulas 17 and 19 recover `P_even = 2*(E+floor(Cprev/2))` and `P = P_even+L`; the example initializes the preceding correction to zero. Mathematical floor matters for negative inputs. The stated absolute-value treatment also carries sign information separately, although an alternate folded mapping is described.

For example, starting with previous correction zero, errors `(-3,-1,0,1,3)` give corrected errors `(-2,0,1,1,2)`, low bits `(1,1,0,1,1)` and correction states `(-2,-2,-1,-1,0)`; the specified inverse restores the input sequence. Losing the low bit makes the inversion ambiguous: at previous correction zero, errors 0 and 1 have the same corrected error. This is an algebraic property of the cited formulas, not a measured image result.

The described example also derives k from the preceding absolute corrected error and two run-length thresholds, resetting the runs at line boundaries. The publication discusses sign and low-bit data separately from the Golomb-Rice magnitude; the reviewed passages do not establish their ORF byte/bit placement, an ORF initial k, or physical line boundaries. The source offers alternative predictors and mappings. A reproducible ORF hypothesis would need independently justified side-stream placement, startup and row/reset behavior and held-out controls; it must not splice this publication to US7259698B2 merely because both use Golomb-Rice terminology. No sample was newly measured in this source review.

#### Implementation coverage and the next contract gate

Audit by @mszyndel, 2026-12-21 UTC, against the publication's Figures 1–2,
7–11 and Formula 16, and the original tools below. This is a source/code
coverage review, not a new camera measurement or a verified finding.

| Existing tool and last source commit | What it implements | What it does not test |
|---|---|---|
| `tools/two_stage_residual_probe.py` at `aaf77e5` | Signed-error filtering, low-bit separation and stateful inverse on supplied synthetic errors | Entropy serialization, adaptive k, camera framing or predictor identification |
| `tools/patent_adaptive_state_probe.py` at `7c0aef4` | Previous-magnitude bit length and two flatness counters on supplied synthetic magnitudes | The error filter, sign/low-bit serialization, camera startup or physical reset lines; k=5 and line lengths 64/32 are test conventions |
| `tools/previous_value_contract.py` at `a60117c` | A frozen camera hypothesis, next k=max(5,bit_length(M)-1), with twelve-zero escapes | Formula 16's flatness-dependent lower bound or identification of M as the patent's corrected-error magnitude |
| `tools/block_serialization_probe.py` at `357830b` | Fixed-k5 interleaved versus 32-value separated quotient/suffix hypotheses | The adaptive state, error filter or the sign/low-bit channels |

The patent's next-k calculation uses the previous magnitude and flatness
counters. With that magnitude supplied, computing k does not require the
physical predictor or inverse filter. Conversely, recovering signed errors
requires sign/mapping, the retained low bit and correction history. Separating
these layers avoids requiring a predictor before testing magnitude framing,
or mistaking a magnitude-only reparse for recovered sensor values.

The failed previous-value contract is therefore not a test of the complete
patent pipeline. A useful next experiment should compose the existing filter
and adaptive-state layers on original synthetic data with explicitly separate
magnitude, sign and low-bit channels. Freeze initialization, zero-magnitude
handling, line/reset order and signed mapping as test conventions, compare an
independent reader with generator truth, and include wrong-state and missing-
channel controls. This validates a diagnostic, not camera syntax.

Before replaying any combined model on ORFs, specify the channel layout,
initial state, reset/lane schedule, code/escape syntax and termination. Each
choice needs a source, a finding or an explicit bounded hypothesis fixed before
outcomes; unknown placement stays unknown. The source does not identify those
ORF clauses, and the ordinary/literal count failures in leads #1375/#1376
(unverified) do not select replacements. A synthetic round trip alone supplies
neither an ORF layout nor a physical sample constraint.

### JP4427003B2 (JP2006332790A) / US7333035B2: predictors and flatness thresholds 15 and 31

[US7333035B2](https://patentimages.storage.googleapis.com/6b/b4/8d/022f2a5826dcae/US7333035.pdf) and [JP4427003B2](https://patentimages.storage.googleapis.com/e0/76/bf/1ca89a4b3c0c8d/JP4427003B2.pdf), read 2026-12-22. Formula 8 predicts the average of the left and upper pixels, suggested for flat areas; predictors may be combined. FIG. 13 sets th1 = 15 and th2 = 31, compared with preceding prediction error sizes to choose k (FIG. 14). These are public patent methods, not established ORF syntax. See [PROVENANCE.md](PROVENANCE.md).

### JP2006345321A: adaptive category-table example

[Publication text](https://patents.google.com/patent/JP2006345321A/en), Olympus Imaging and inventor Takashi Ishikawa; application JP2005170123A, published 2006. This is a distinct method, not an established ORF format or a component of the other patents above.

The example uses absolute prediction errors for flatness statistics and adaptive Huffman-table selection. Its Figure 4 and S17 retain a separate path for encoding the original prediction error; the absolute-value statistic does not establish that its sign is discarded. Claim 3 and Figures 20–22 describe category codes and significant bits: in one positive example, 11 has category 4 and code `101` followed by `1011`, yielding `1011011`. Figures 23–24 and their accompanying text describe per-block table information or a compact identifier in a tag area.

The text describes reproducing the prediction error and adding it to the predictor. The inspected portions, including the corresponding [grant](https://patents.google.com/patent/JP4493552B2/en), do not specify a complete negative-value serialization or numeric tag layout, so they do not provide an independently reproducible signed bitstream contract. These observations do not assign a camera codec or establish compatibility with the Figure 8 table in #196.

In the application and grant, Figures 14–16 give an 8×8 absolute-error example, thresholds 7/31/63, run length 4 and run-set threshold 4. Starting counters at zero and applying Figures 6–7 literally, including resetting the run after each set and at each line end, gives run-set counts 0/3/7; Figure 16 prints 0/3/5. Both yield flags 0/0/1 and the same example category 6. An unexamined condition could reconcile the count; this source-only comparison makes no camera claim.

### JP4869149B2 / US8218885B2: Figure 8 Huffman tables

Use Figure 8 of the [Japanese grant JP4869149B2](https://patentimages.storage.googleapis.com/c4/54/ba/83606a17d68889/JP4869149B2.pdf)
(p. 17) for the table in [lead #196](https://github.com/radialmonster/orf-cleanroom/issues/196).
That lead records a discrepancy with the length column in
[US8218885B2](https://patentimages.storage.googleapis.com/4a/20/f9/69fdf9fe0dc2b2/US8218885.pdf)
(Figure 8, sheet 4). For example, the Japanese table gives length 4 for
`1110` and length 9 for `111111110`, matching the printed codewords.
The table leaves the category-to-residual and sign rules open.

### JP4493551B2: block-specific table choices

[Japanese grant](https://patentimages.storage.googleapis.com/c2/26/72/4767bd56c305cc/JP4493551B2.pdf),
Figures 9 and 20–21 and paragraphs 0079–0090. Figure 9 illustrates an 8-by-8
grid and permits other block sizes and a single block. The file-layout example
records a coding-table choice per block. The example with four two-bit choices
per byte gives a count of floor(N / 4) + 1 for N blocks. The grant leaves the
numeric tag identifier and applicable ORF layout open.

[Finding #900](findings/container/2026-11-20--radialmonster--direct-byte-block-choice-tag-inventory.md)
tests the exact example as one direct TIFF BYTE tag. Four public ORFs have
neither count in the visited IFDs. Each has an unvisited MakerNote. This narrows
the direct tag representation on those files. Physical coded boundaries and
private metadata remain open (V1 G11).

### JP2008312193A: RAW analysis feeding JPEG parameters

[Publication text](https://patents.google.com/patent/JP2008312193A/en).
The record identifies Takashi Ishikawa, Olympus Imaging, priority 2007-05-16,
application JP2008049599A. The previously examined
[JP4869149B2](https://patents.google.com/patent/JP4869149B2/en) has the same
recorded inventor and priority date but application JP2007130261A: these are
distinct applications.
These application numbers and dates are from the Google Patents records and
were not separately checked against J-PlatPat.

RAW steps S21/S23/S25 describe adjacent-pixel differences, frequency counts and
Huffman-based variable-length coding. Later steps S51/S53 select between two
Huffman tables using entropy. Those selected tables go to the JPEG
processor at S37 and encode quantized DCT coefficients at S71/S73. They must not
be assumed to apply to the RAW Figure 8 table discussed in #196.

The reviewed text supplies no complete RAW signed-residual mapping, codeword
table, traversal/reset or escape syntax. This is useful architectural context,
not a newly specified ORF parser.

### JP2006340045A: parallel JPEG processing

[Publication text](https://patents.google.com/patent/JP2006340045A/en).
Olympus; Example 1 and claim 5 describe first and second JPEG processors,
code-amount estimation, predicted quantization and parallel operation. Example 2
describes DCT, quantization and variable-length stages. These passages concern
throughput and JPEG size control; they do not specify a Bayer residual grammar.

### JP3085465B2: transform coding and code budgets

[Publication text](https://patents.google.com/patent/JP3085465B2/en).
Olympus Optical. The second embodiment, circuits 214/216/218/220/222, describes
cosine transformation, quantization, previous-block DC differences and Huffman
coding of DC and AC zero-run/coefficient pairs. The first embodiment discusses
budget-triggered termination and end-of-block coding. These are transform-domain,
rate-controlled mechanisms, not a complete lossless sensor-sample syntax.

### JP3012698B2: block allocation and AC truncation

[Publication text](https://patents.google.com/patent/JP3012698B2/en).
Olympus Corp and Olympus Optical Co Ltd (original assignees as listed).
Paragraphs [0103]-[0107] describe Y/Cr/Cb blocks,
transform/quantization, AC bit budgets, DC differences and zigzag AC coding.
[0108]-[0109] truncate AC to a budget and emit an end-of-block code; [0114]
stores quantization parameters. These passages describe lossy rate control,
not an ORF residual specification.

## Adjacent references: reviewed text

- [JP4682102B2](https://patents.google.com/patent/JP4682102B2/en), Canon:
  second-embodiment steps S201-S206 use RAW compression ratio to select later
  JPEG quantization/Huffman tables. Useful pipeline context, not Olympus symbols.
- [JP2009165141A](https://patents.google.com/patent/JP2009165141A/en), Qualcomm:
  the description around steps 620/624/628 gives a unary quotient and an m-bit
  remainder; steps 636/640/644 discuss positive-even/negative-odd folding.
  Claims 1/4 concern slice DC differences and Golomb-Rice coding. This is a
  generic transform-domain algorithm reference; steps 604/608 describe zero
  runs, and step 612 selects the coding parameter from run length.
  On the original PDF page 16, example equations (4)–(7) give
  `m = ceil(log2(n))`, `Q = floor(n / 2**m)`, `R = n - 2**m * Q`,
  and `y = 2*x` for x >= 0, otherwise `2*abs(x)-1`. Here n is a
  positive zero-run length and m is selected from n in the stated example;
  Q and the m-bit R are concatenated. The inspected text also mentions special
  first-run and end-of-block codes, but does not establish how this example's
  decoder obtains m or those code definitions. This is not an ORF grammar.
- [JP2006067117A](https://patents.google.com/patent/JP2006067117A/en), Canon:
  a copier example encodes 8×8 blocks in parallel using lossy JPEG and lossless
  JPEG-LS, selects the shorter block and retains lossless data for re-encoding.
  If the target size is exceeded, it updates JPEG quantization and re-encodes
  stored blocks. The example adds a per-block identification bit; its polarity
  is not specified in the inspected passages. This is routing and size control,
  not a new entropy grammar or an ORF specification. JP4869149B2 lists the
  corresponding [JP4533043B2 grant](https://patents.google.com/patent/JP4533043B2/en)
  in its family citations; a direct citation of this A publication was not verified.

## Sources only triaged or not reviewed

- [JP4359773B2](https://patents.google.com/patent/JP4359773B2/en), Sony:
  opening text concerns JPEG/MPEG, DCT/quantization and target size.
  Detailed coding relevance remains to be reviewed.
- [JPH07322252A](https://patents.google.com/patent/JPH07322252A/en):
  user-supplied identifier. Direct Japanese publication text remains unavailable
  in this review; do not treat its claims or detailed algorithm as established.
  The public [EP0684738A2 publication](https://patents.google.com/patent/EP0684738A2/en)
  lists JP13262294A / JPH07322252A under a 1994-05-23 priority and Canon as
  original assignee. The reviewed EP text describes block image encoding with
  an orthogonal transform, masked transform coefficients and encoding of the
  masked blocks; claim 11 specifies a discrete cosine transform. It is a related
  priority publication, not a transcription or proof that each Japanese claim
  or passage is identical. These record links have not been separately checked
  against J-PlatPat or Espacenet. The EP text does not establish a lossless
  sensor-residual grammar or use in ORF; no patent drawings were inspected.

## Remaining research question

None of the reviewed Olympus passages provides a new complete lossless RAW bit
grammar. The actual residual/magnitude/sign mapping, framing, traversal and
escape rules remain open in #196 and the variant specs. Shared inventors,
similar components or matching statistics do not establish implementation.
Resemblance to generic Rice or signed-folding schemes is not evidence for ORF.

Before proposing another patent-based parser, identify the exact text-defined
rule, distinguish unspecified choices, and declare an experiment that can
falsify it on ORF files. Any resulting implementation claim needs independent
file measurements under RULES.md; this source review is not a verified finding.
