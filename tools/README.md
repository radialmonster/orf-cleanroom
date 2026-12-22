# tools

**`motif_head_file_contract.py`** tests two explicit whole-strip count contracts:
ordinary capped k5 and six-literal-field priority at matching current cursors.
It compares the Nth candidate-unit endpoint with the declared strip end under
an explicit one-unit-per-stored-site assumption, allowing up to seven arbitrary
fill bits. Failures reject the whole stated contract, not an isolated head rule.
`--no-batch` repeats the walk one ordinary word at a time. Public hash-gated
inputs and aggregate output only; see `stats/motif-head-file-contract.md`.

    python -I -B tools/motif_head_file_contract.py PROVENANCE --sample NAME FILE
    python -I -B tools/test_motif_head_file_contract.py

**`motif_head_automaton.py`** enumerates the frozen #1297 synthetic head
family and weighted joint parser graph. It emits equal/unequal first-boundary
witnesses, persistent-disagreement cycles and a nonzero-count cycle certificate.
Finite unresolved input is separate from infinite behavior. The graph and
pre-camera design are described in `stats/motif-head-distinguishability-synthetic.md`.
**`motif_head_classification_replay.py`** applies that classification to every
complete overlapping literal start of a hash-verified public CC0 strip, without
receiver selection or a word-count cutoff. It compares joint-bit and whole-word
boundary readers and prints aggregate coverage only. Neither tool identifies
physical rows, sample values or the camera codec.

    python -I -B tools/motif_head_automaton.py --analyze
    python -I -B tools/test_motif_head_automaton.py
    python -I -B tools/motif_head_classification_replay.py PROVENANCE --sample NAME FILE
    python -I -B tools/test_motif_head_classification_replay.py

**`motif_tail_boundary_probe.py`** compares literal and capped k=4/5 words
in the tail after the fixed #1051 W*H candidate-word walk. The two endpoints
are the declared strip end and the start of its maximal terminal-one run.
An empty or unchanged shortened interval is unscored. Hash-gated public
inputs and aggregate diagnostics only. Exact endpoints do not establish
padding, physical framing, or an identified tail grammar.

    python -I -B tools/motif_tail_boundary_probe.py --sample PUBLIC_NAME SHA256 FILE
    python -I -B tools/test_motif_tail_boundary_probe.py

**`bit_depth_grammar_probe.py`** compares the fixed (suffix width, raw escape
width) pairs (5,12), (5,14), (6,12), (6,14) after the literal initial zeros
and one. Pass one or more `--grammar SUFFIX_BITS ESCAPE_BITS` arguments to
replace those defaults. Each supplied pair gets its own parse. It counts complete words in a declared payload prefix, checks the
strict escape-value floor separately, and reports whole-payload minimum bit
budgets for an assumed one word per stored site. Optional active dimensions
are supplied explicitly from an independent report. This controlled #949/#951
comparison does not fit parameters or establish a codec or pixel mapping.
Inputs must be verified public CC0 files matched by complete SHA-256.

    python -I -B tools/bit_depth_grammar_probe.py --prefix-bytes 1048576 --active 10368 7776 --sample PUBLIC_NAME SHA256 FILE
    python -I -B tools/test_bit_depth_grammar_probe.py

**`literal_repeat_heldout.py`** extends independent #864 reproduction with the
same frozen white-derived template on public PA200011 and two 128-KiB white
windows starting at 1/2 MiB. The comparator is never fitted; original literal
cost functions and absolute phase are reused. These are description costs,
not camera syntax. Both public inputs are hash-gated against pinned identities.

    python -I -B tools/literal_repeat_heldout.py --white PATH_WHITE --dark PATH_PA200011

**`literal_repeat_probe.py`** fits 1..256-bit periodic majority templates on a
fixed white-file window and charges the self-contained gamma-gap exception
description on fixed disjoint windows, the whole strip and a dark comparator.
Template bits and exception positions remain local. Exact costs are counted
without constructing a real wire stream; synthetic round trips test the format.
This descriptive literal-bit model does not identify sensor values or a codec.

    python -I -B tools/literal_repeat_probe.py --phase discovery --sample PA210010.ORF PATH_WHITE
    python -I -B tools/literal_repeat_probe.py --phase verification --sample PA210010.ORF PATH_WHITE --sample PA200010.ORF PATH_DARK
    python -I -B tools/test_literal_repeat_probe.py

**`equal_bit_coalescence.py`** preserves #781 anchor selection and compares
the two candidate parses under common absolute bit ends at budgets 36, 60, 84
and 156. It reports paired categories, per-parse word/q0 denominators and
shared-word cancellation. Coalescence does not establish escape syntax or
physical framing; the fixed 24-word selection guarantees budget eligibility.

    python -I -B tools/equal_bit_coalescence.py --phase discovery --sample 5283 PATH5283 --sample 5286 PATH5286
    python -I -B tools/test_equal_bit_coalescence.py

**`bridge_scale_probe.py`** extends @mtakemoto's #64 suffix bridge statistic
to five fixed scales on common 512-token escape-free superblocks. Its pooled
exact permutation means are descriptive, not significance or physical rows;
zero null energy and incomplete inputs are unknown.

    python -I -B tools/bridge_scale_probe.py --phase discovery --sample 1993 PATH1993 --sample 5283 PATH5283
    python -I -B tools/test_bridge_scale_probe.py

**`phrase_match_probe.py`** compares non-overlapping two-suffix phrases in
both phases at lags 2, W and 2W, using shared eligible support and the exact
within-block phrase-permutation expectation. Nominal blocks are not physical
rows; the expectation is not a p-value or evidence of dictionary coding.
This extends @mtakemoto's single-suffix comparison in #31 and PR #89. Target
and donor bounds are half-open envelopes, not lists of retained positions.
Inputs and phases are fixed; short inputs and empty support are unknown.

    python -I -B tools/phrase_match_probe.py --phase discovery --sample 3800 PATH3800 --sample 1331 PATH1331 --sample 3210 PATH3210
    python -I -B tools/test_phrase_match_probe.py

**`same_field_2w_probe.py`** compares local five-lag binary models against
their fixed nominal 2W and 2W±128 same-field donors on disjoint candidate-token
bands. Common support omits an escape at any declared endpoint; KT half-count
losses and signed gains are descriptive, not significance or physical framing.
The two phase cohorts and input hashes are fixed in the tool. Empty support and
short or incompatible inputs are unknown. Outputs contain aggregate tables only.

    python -I -B tools/same_field_2w_probe.py --phase discovery --sample 1993 PATH1993 --sample 5283 PATH5283
    python -I -B tools/test_same_field_2w_probe.py

**`capped15_contract_probe.py`** tests one post-hoc JP4468858B2-inspired
D12/k5/A15 whole-strip candidate at fixed startup, site count and strict end.
It reports completed-word endpoint separately from the rejected word start
and examined position; on truncation the latter is the strip end. Leftover
bits are reported and fail strict closure. Metadata failures and timeouts are
unknown. A contradiction concerns the entire declared contract, not every
patent interpretation; completion does not establish a camera codec.

    python -I -B tools/capped15_contract_probe.py --phase discovery --sample 1993 PATH1993 --sample 1995 PATH1995
    python -I -B tools/test_capped15_contract_probe.py

**`suffix_table_shift_probe.py`** freezes the #155 1995-trained 32-suffix
table and scores circular vertical or horizontal preview-grid shifts on its declared public
targets. It keeps legacy target row-centering and global prediction centering;
zero-shift correlation is checked against the unchanged legacy statistic.
Ranks and 1e-12 ties are descriptive, not calibrated significance or physical
registration. Hashes are checked before and after the legacy file reads; this
does not guarantee an atomic snapshot. The fitted 32 binary64 weights are
hashed in big-endian order for cross-run checks; weights, token grids and
preview grids are not printed.
With `--axis horizontal`, the same fit compares Y[r,c] to P[r,(c+k) modulo
400] for every horizontal shift, requiring a 400-column preview grid. Its
scores and ranks have the same descriptive limitations.

    python -I -B tools/suffix_table_shift_probe.py --phase discovery --train PATH1995 --sample 1997 PATH1997 --sample 1998 PATH1998
    python -I -B tools/test_suffix_table_shift_probe.py

**`block_serialization_probe.py`** compares fixed k=5 interleaved and 32-value
block-separated contracts from #298 on four hash-pinned controlled OM-3 files.
Both start at selected strip bit zero and require exactly W*H values. It reports
strict endpoint closure and, separately, the hypothetical all-ones tail; #87
does not establish that the tail is padding. A contradiction concerns the whole
contract, including extent, start, count and escape assumptions, not serialization
alone. Both parsers accepting is ambiguous. Incompatible metadata and read errors
are unknown; an externally terminated run has no completed result and is unknown.

    python -I -B tools/block_serialization_probe.py PA200010.ORF PATH_TO_CC0_FILE
    python -I -B tools/test_block_serialization_probe.py

**`token_start_bit_phase_probe.py`** counts candidate q0, q1..16 and q>=17
starts by bit phase modulo 8 in a fixed byte window, plus ordinary-token suffix
one counts in b4,b3,b2,b1,b0 order (denominator: ordinary starts per phase).
Four whole-window byte shuffles use the same byte exposure; complete tokens,
EOF state and residuals are explicit. The candidate parse and phase coupling
do not establish physical alignment, codec framing or calibrated significance.

    python -I -B tools/token_start_bit_phase_probe.py --sample ID PUBLIC_NAME SHA256 FILE --bytes 131072
    python -I -B tools/test_token_start_bit_phase_probe.py

**`payload_zero_run_probe.py`** counts literal maximal zero runs of exact
length 39, exact length 47 and at least 39 ending in a one, without token
parsing. Startup takes precedence; other runs are partitioned before the
48-bit seam, across it (including a terminating one at bit 48), or later.
EOF-censored zero runs are separate; their region uses the last zero bit.
Four controls fix the first six bytes and shuffle the entire remaining byte
tail, preserving its byte histogram but not its run lengths. This descriptive
census does not identify a marker, restart or calibrated significance.
Optional `--phase17` additionally reports all eight terminating-one phases for
later maximal zero runs of at least 17 bits, tail one counts by phase,
excluded startup/seam events and EOF censoring. Zero qualifying runs give
undefined proportions; byte shuffling preserves tail bit-phase one counts.

    python -I -B tools/payload_zero_run_probe.py --sample ID PUBLIC_NAME SHA256 FILE
    python -I -B tools/test_payload_zero_run_probe.py

**`b4_q_mixture_probe.py`** consumes the fixed four q-stratified aggregate
reports and decomposes pooled b4=1 minus b4=0 low-bit means into symmetric
within-q and composition terms on fixed q=0..8 plus an outside-support term.
All results are exact fractions. Missing required groups are undefined. This
is descriptive, not causal adjustment or the equal-q average.

    python -I -B tools/b4_q_mixture_probe.py AGGREGATE_REPORT.json
    python -I -B tools/test_b4_q_mixture_probe.py

**`token_fixed_prefix_probe.py`** tests a fixed-value candidate at nominal
row-start token boundaries: 8, 16, 32 and 72-bit prefixes at offsets 0, 24 and
48 tokens, using the same eligible nominal rows for every cell. It emits only
distinct-window, modal multiplicity and equal-row-pair counts, never bit values.
This narrower candidate does not exclude a varying fixed-length header or
establish physical rows; it does not reproduce the private historical test.

    python -I -B tools/token_fixed_prefix_probe.py --sample ID PUBLIC_NAME FILE --rows 300
    python -I -B tools/test_token_fixed_prefix_probe.py

**`token_haar_control_probe.py`** reports separate unnormalized 2 by 2 Haar
horizontal, vertical and diagonal squared-contrast totals on fixed nominal
token blocks from origin zero, with within-row and global shuffle controls.
Incomplete edge rows and columns are excluded. These descriptive totals do
not establish physical image rows or reproduce the private historical metric.

    python -I -B tools/token_haar_control_probe.py --sample ID PUBLIC_NAME FILE --rows 300
    python -I -B tools/test_token_haar_control_probe.py
**`token_planar_control_probe.py`** reports sums of squared row-centered
128 by 128 nominal-token block sums against four within-row and global
shuffles. Each row mean uses all W entries, including tail columns outside
complete blocks, and is recomputed after every shuffle. The reported integer
numerators are W times the centered block sums, so their squared totals are
scaled by W squared. Incomplete block rows and columns are excluded from the
block totals. This proxy does not reproduce the unavailable historical bound
or establish physical rows.

    python -I -B tools/token_planar_control_probe.py --sample ID PUBLIC_NAME FILE --rows 300
    python -I -B tools/test_token_planar_control_probe.py


**`token_row_dpcm_probe.py`** compares prior nominal-row and two-row mapped
value squared differences against four within-row and global shuffles. W-1/W+1
offsets provide fixed neighboring controls on identical target indices. Exact
pair counts, sums and real-over-mean-null ratios are reported; a zero null
denominator is undefined. Nominal rows do not establish physical framing.
The optional `--offset-family half` selects floor(W/2) and its two neighbors
on the same target interval; the default row offsets are unchanged.

    python -I -B tools/token_row_dpcm_probe.py --sample ID PUBLIC_NAME FILE --rows 300
    python -I -B tools/test_token_row_dpcm_probe.py

**`token_phase3_heldout_probe.py`** compares pooled lag3, absolute phase
modulo 3, and phase-plus-lag3 KT models on fixed disjoint candidate-token
bands. Test phase labels rotate by +0/+1/+2 while training labels stay fixed;
16 independently seeded within-block shuffles are retained. Empty training
or test yields undefined loss; unseen contexts under nonempty training use
0.5. This descriptive test does not establish physical rows or stationarity.

    python -I -B tools/token_phase3_heldout_probe.py --sample ID PUBLIC_NAME FILE --test-band 1
    python -I -B tools/test_token_phase3_heldout_probe.py

**`token_lag3_transfer_probe.py`** evaluates a fixed cross-file KT table
transfer matrix from direct aggregate `report()` JSON objects produced by
`token_lag3_heldout_probe.py` (not its CLI envelope). It retains training,
test and recipient-local tables, same-target losses and signed differences.
Verify report provenance: source and per-input report hashes are emitted.
The results do not establish physical framing or causality.

    python -I -B tools/token_lag3_transfer_probe.py REPORT1993 REPORT5283
    python -I -B tools/test_token_lag3_transfer_probe.py

**`token_lag3_heldout_probe.py`** fits fixed half-count order-0/2/3
models on candidate-token band 0 and reports held-out loss on band 1 or 2,
using the same within-block targets and 16 independently seeded train/test
whole-token shuffles. Unseen contexts use probability 0.5; if training or
test has no eligible targets, loss and gain are undefined. These candidate
comparisons do not establish physical codec state or calibrated significance.

    python -I -B tools/token_lag3_heldout_probe.py --sample ID PUBLIC_NAME FILE --test-band 1
    python -I -B tools/test_token_lag3_heldout_probe.py

**`token_lag3_conditional_probe.py`** measures the lag-3 binary candidate
q>0 and suffix-b0 association conditional on the two intervening same-field
bits, with 16 whole-token within-block shuffles. Exact joint counts and
same-position unconditional and conditional MI are reported. This fixed
descriptive control does not establish causal links or physical codec state.

    python -I -B tools/token_lag3_conditional_probe.py --sample ID PUBLIC_NAME FILE --tokens 262144
    python -I -B tools/test_token_lag3_conditional_probe.py

**`token_lag_band_probe.py`** extends the fixed #29 candidate-token lag
comparison to disjoint 262144-token bands, using the existing 128-token
block exclusion and 16 within-block permutation controls. It emits all five
lag tables, observed and permuted MI, and rankings. Ties use exact equality
of the computed Python floating-point values.
These descriptive bands are not physical rows or a stationarity test.

    python -I -B tools/token_lag_band_probe.py --sample ID PUBLIC_NAME FILE --bands 0 1 2 3
    python -I -B tools/test_token_lag_band_probe.py

**`escape_context_match_probe.py`** compares the earlier suffix-only control
with a stricter control matching the preceding candidate-token q class (0,
1..16, or >=17), on the same eligible escape anchors. Controls must finish
both 24-word horizons before the escape; all horizons stop at the frozen
prefix endpoint. Original eligibility, exclusions, reuse and exact contrasts
are retained. No-control and short-horizon exclusions precede context checks,
so an index-zero escape is counted as no-control. This descriptive sensitivity
comparison does not establish physical framing or escape syntax.

    python -I -B tools/escape_context_match_probe.py --sample PUBLIC_NAME SHA256 FILE --tokens 262144
    python -I -B tools/test_escape_context_match_probe.py

**`matched_boundary_coalescence.py`** extends #634's matched-anchor selection
to the earliest shared boundary of complete 24-word offset-0/offset-12 horizons
for #30. It reports ordered exclusions, paired found counts, boundary/index and
shared-word histograms, and exact q0 pre-meet/tail ledgers. Shared boundaries
do not establish physical framing or escape syntax; unequal bit budgets and
reused controls limit interpretation. Inputs are read only.

    python -I -B tools/matched_boundary_coalescence.py --sample PUBLIC_NAME SHA256 FILE --tokens 262144
    python -I -B tools/test_matched_boundary_coalescence.py

**`escape_matched_control_probe.py`** compares q=0 counts in 24 candidate
words after q>=17 anchors at skips 0 and 12 bits, against the nearest earlier
q=0 anchor with the same suffix whose two horizons end before that escape.
All horizons stop at the requested complete-token prefix endpoint. Output
retains individual counts, unmatched and incomplete cases, and control reuse.
This descriptive comparison does not establish escape syntax or independent
physical alignment; matching the suffix does not match neighboring context.
Verify public provenance and the sample hash before use.

    python -I -B tools/escape_matched_control_probe.py --sample PUBLIC_NAME SHA256 FILE --tokens 262144
    python -I -B tools/test_escape_matched_control_probe.py

**`token_position_control_probe.py`** compares 24-token windows at nominal
positions zero, floor(W/4), floor(W/2) and floor(3W/4), each against its own
row complement. Rows are W candidate tokens from token zero; W is the payload
width, not an established physical stride. q>=17 tokens are omitted without
index compaction. Per-row q and unsigned-suffix contrasts are equally weighted
only where both windows and complements are nonempty; the main comparison
uses the common valid-row intersection across all four offsets. Undefined
rows, ties, prefix shortfalls, tail tokens and escape counts are retained.
This fixed control is descriptive, not a calibrated null or the historical
unspecified statistic in #29. Verify retained public provenance and hashes.

    python -I -B tools/token_position_control_probe.py --sample PUBLIC_NAME SHA256 FILE --tokens 262144
    python -I -B tools/test_token_position_control_probe.py

**`rice_fixed_ones_count_tail.py`** computes an exact synthetic upper tail for
the number of complete stop-1 Rice words in a uniformly ordered N-bit stream
with exactly K ones, including ones in suffix bits. It supports N up to 4096,
k from 0 through 8 and nonnegative target counts. Its hypergeometric draws
represent an adaptive reveal of unary bits, not a literal bitstream prefix.
The assumed uniform fixed-ones ordering is not established for camera data;
this is a null-model control, not a camera significance test. It extends the
small exact joint count/residual model with a count-only tail at larger N.

    python -I -B tools/rice_fixed_ones_count_tail.py --bits 4 --k 1 --ones 2 --count 2
    python -I -B tools/test_rice_fixed_ones_count_tail.py

**`rice_iid_count_moments.py`** extends the small exact synthetic joint null
with floating-point mean and central variance of the number of completed
stop-1 Rice words for an externally supplied iid stop probability. Binary
block composition uses k+1 states and normalizes each probability row after
composition; zero-weight paths are excluded and variances are not clipped.
N is at most 1,000,000,000, k is 0 through 8, and the rational probability's
denominator is at most 1000. Selected small exact and large high-precision
checks do not establish a uniform numerical error bound. This is not a joint
distribution, a camera significance test, or a calibrated test using p fitted
from the same data.

    python -I -B tools/rice_iid_count_moments.py --bits 1000000 --k 5 --stop-probability 1/3
    python -I -B tools/test_rice_iid_count_moments.py

**`prefix_whole_null_probe.py`** compares #106's fixed 1,500,000-token
candidate prefix with a complete bounded parse of the same payload. It uses
stop 1, five suffix bits, no extra escape skip, q capped at 8 and pair-centered
integer lag moments. Density counts only complete bytes before each endpoint;
the prefix projection uses the full payload length as in #594. Null projections
are undefined at density 0 or 1, matching the historical CLI. A prefix shortfall,
partial final word or zero variance remains explicit. These are descriptive
candidate-token projections, not a codec, physical row, pixel or ISO-cause test.
Verify retained CC0 identity and manifest before each hash-checked snapshot.

    python -I -B tools/prefix_whole_null_probe.py --sample PUBLIC_NAME SHA256 FILE
    python -I -B tools/test_prefix_whole_null_probe.py


**`rice_finite_count_null.py`** extends the finite terminal-residual model of
#87 with a joint completed-word-count and residual-length distribution for a
synthetic iid bit stream. It uses exact rational arithmetic for fixed N up to
32 bits, k from 0 through 8 and an externally specified rational stop-bit
probability with denominator at most 1000. The distribution includes truncated
words and p=0/1. These small limits do not scale to a whole frame. Estimating p
from the same data changes the null calibration; the output is not a camera
significance test, framing identification or physical-row claim.

    python -I -B tools/rice_finite_count_null.py --bits 16 --k 5 --stop-probability 1/2
    python -I -B tools/test_rice_finite_count_null.py

The separate `--ones K` option counts all N bits (including suffixes) and
computes the exact joint integer counts under uniform order conditioned on K.
This is a different null from iid bits using p=K/N; uniform ordering is an
assumption and is not established for camera streams.

    python -I -B tools/rice_finite_count_null.py --bits 4 --k 1 --ones 2


**`synthetic_phase_exact_null.py`** illustrates the nested phase-change
control in #296 on eight synthetic bits containing four ones. It fits fixed
period-two phase and a phase change at the midpoint on the same observations,
then refits both on all 70 distinct orderings. The exact upper-tail rank includes
ties and the observed ordering; superuniformity assumes the stated uniform
conditional orbit. Positive fitted gain can occur under that null. This toy is
not a held-out prediction or a claim about camera data or exchangeability.

    python -I -B tools/synthetic_phase_exact_null.py --observed 10100101
    python -I -B tools/test_synthetic_phase_exact_null.py


**`token_phase_rotation_control.py`** supports #144, building on #508. It
refits joint period/phase and fixed-period phase for the observed sequence and
each conditional block rotation, then compares their exact common-interval
head-minus-rest contrasts. Sixteen references rotate independent 5240-token
blocks and the partial blocks separately in training and test, using the stated
seed and rejection draws. Results are descriptive: block seams, partial blocks,
the fixed partition, and prior exposure limit interpretation; no calibrated
significance, physical row, codec or population claim follows. Hash-match the
input to its retained verified CC0 record. Aggregate JSON only.

    python -I -B tools/token_phase_rotation_control.py --sample ID PUBLIC_NAME VERIFIED_SHA256 FILE
    python -I -B tools/test_token_phase_rotation_control.py

**`e400_boundary_probe.py`** tests the previously excluded boundary words in
lead #79. Every nonzero-low4 word within two pixels of any stored-raster edge
is tested with axial-2/diagonal-1 families, available-neighbour renormalization,
coordinate clamp, and reflection without edge repetition. Remapped duplicates
remain separate terms. Exact residual numerator ranges and denominator counts,
and floor/ceiling/nearest-half-up matches are emitted by low nibble. Clamp may
change CFA parity; none of these arithmetic candidates identifies camera policy.
No row-layout detection, fit, sensor ground truth, images or decoder change. Verified CC0
SHA-256 is checked before parsing; failures are sanitized. Stdlib only.

    python -I -B tools/e400_boundary_probe.py FILE --sha256 VERIFIED_SHA256
    python -I -B tools/test_e400_boundary_probe.py

Analysis scripts, all original code (see RULES.md).

**`synthetic_resync_classify.py`** supports research plan #300 with frozen
nearest-centroid source-generator classification on disjoint synthetic LCG
seeds. Recovery indicators, censored distances and length/density are separate
feature ablations. Real and exact-length/popcount-preserving bit-shuffle
training/evaluation groups are crossed; complete confusion matrices and exact
rational scores retain every held-out trial. Shuffle labels refer to source
generators, not shuffle codec identity. Length/density can retain perfect
source-label classification without any coding structure. No camera files,
significance, generator identification in general or finding is asserted.
CPU stdlib only, aggregates only; no input files or image data.

    python -I -B tools/synthetic_resync_classify.py --self-test
    python -I -B tools/synthetic_resync_classify.py

Each script should:
- take raw.pixls.us file paths as arguments and not download anything itself (`pixls_samples.py` is the one exception);
- print or write aggregate statistics only, with no images or pixel dumps;
- run on CPU, with GPU acceleration optional;
- state at the top which finding (an ID from `findings/`), lead issue (`#n`) or spec Gap (`specs/V<n>.md`) it supports.

**`free_anchor_origin.py`** extends the bounded #777 free-anchor family for #32
with a fixed global integer residual origin. It prints the full finite origin
grid per file and window, preserving escape, short and time-budget unknowns.
Completed lane failures remain failures if another lane times out. The companion
`free_anchor_origin_summary.py` reduces aggregate JSON into POSSIBLE and
COMPLETE-ON-ADJUDICABLE sets, retaining unknowns and restricting post-lead
conclusions to the frozen discovery possible set. Missing fixed inputs become
unknown cells. The candidate family does not establish physical framing or a
codec. Cases have cooperative 20-second limits and a 570-second file cutoff;
use an external hard 600-second file guard.

    python -I -B tools/free_anchor_origin.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/free_anchor_origin_summary.py --stage discovery --discovery REPORT_1993.json --discovery REPORT_5283.json
    python -I -B tools/test_free_anchor_origin.py

**`common_row_phase.py`** strengthens #777/#788's fixed signed_digit, c=3,
B16, stride-2 candidate for #31 by requiring a common width-periodic row phase
across defined windows of each file. Prefix/suffix integer feasibility yields
a shared-lane cut interval; escaped or incomplete windows remain unknown. A
completed lane that rules out every two-segment cut remains a rejection even if
the other lane times out. Free anchors per window make surviving phases only a
necessary condition, not evidence of physical framing or a decode. A 20-second
window deadline and 570-second file cutoff are cooperative; use an external
hard 600-second file guard.

    python -I -B tools/common_row_phase.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_common_row_phase.py

**`free_anchor_second_order.py`** tests a bounded second-order candidate family
for #31 using exact integer range feasibility with free initial level and slope.
Each 4096-candidate window reports minimum feasible segment counts for two
suffix mappings, strides 1 and 2, and 16-bit and 12-bit ranges. Stride-2 lanes
choose breakpoints independently, so their result is permissive. Escapes and
short windows are undefined, not omitted or assigned zero. These candidates
do not establish physical framing, a predictor or a decode. Per-family and
file deadlines are checked cooperatively; use an external hard file deadline.

    python -I -B tools/free_anchor_second_order.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_free_anchor_second_order.py

**`suffix_balance_windows.py`** measures within-token H/L joint counts, plug-in
MI and exact b0/b1 proportions in fixed candidate-token windows for #11. The
discovery mode uses four consecutive 262144-token windows; verification repeats
them, adds four more and a 524288-token window overlapping the first two added
windows. Indices include escapes, while the table and bit counts omit them. The
fixed MI <= 0.010 and absolute bit-proportion deviation <= 0.05 thresholds are
descriptive, not proof of independence, fairness or physical framing. The tool
shares the bounded scanner and MI function from `suffix_joint_probe.py`.

    python -I -B tools/suffix_balance_windows.py --mode discovery --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_suffix_balance_windows.py

**`suffix_conditional_order.py`** reduces a saved JSON report from
`suffix_balance_windows.py`; it reads no raw file. For each window it sums
all H rows and reports exact counts and fractions for `P(b2=1 | b1b0=j)`
for `j=00,01,10,11`, plus the three adjacent exact integer comparisons and
strict-increase and nondecrease indicators. A short or empty window has
undefined metrics; a zero denominator makes its fraction, adjacent
comparisons and overall indicators undefined. These descriptive comparisons
are not tests of significance, physical framing or the rough linearity claim.
The output identifies the input report, tool, sample and window extents by
hash or metadata. Retain the source report as well.

    python -I -B tools/suffix_conditional_order.py path/to/report.json
    python -I -B tools/test_suffix_conditional_order.py

**`suffix_window_probe.py`** supports lead #11's remaining local-extent question.
Four consecutive 262144-candidate-token windows report all H/L pair tables and
plug-in MI at lags 1..3, with endpoint escape omissions preserving indices.
Pairs stay inside windows; intervening escapes remain. Every cell and the
strict alternating-order criterion are reported, including null/short windows.
These descriptive token-index windows are not physical rows, a stationarity
test, historical reproduction or decoder. Unknown framing remains unresolved.
Reuse retained CC0 provenance after verifying the exact input hash.

    python -I -B tools/suffix_window_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_suffix_window_probe.py

## Example tools

**`token_donor_comb_probe.py`** supports the remaining donor-comb question in
lead #30, building on #11. First 262144 complete candidate tokens, payload
bit zero, no extra escape skip. Count b2(t-lag) by b2(t) for every lag
2W-2, 2W, 2W+2, separately for all four nominal target row/column parity
classes. W is payload width, not established token row length. Omit pairs
with q>=17 at either endpoint without compacting indices; intervening
escapes remain. Emit every 2x2 table, pair/omission count and binary Pearson.
Short prefixes and input errors fail the CLI while retaining available
reports. This is a descriptive nominal lattice, not physical rows,
serpentine inference, significance or reproduction of the unspecified
historical donor metric. Reuse retained CC0 records after local hash checks.

    python -I -B tools/token_donor_comb_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_donor_comb_probe.py

**`token_framing_probe.py`** is the corrected null comparison for lead #197,
building on the superseded probe in #198. Bernoulli bits use the measured ones
fraction as their success probability; density is preserved in expectation.
Byte shuffling preserves the exact byte histogram. Separate zero/one run-length
shuffles retain alternating values and exact per-value maximal-run multisets.
Output is aggregate JSON with exact counts, all input outcomes and a completion
flag; any failed input exits nonzero. Short residuals and null separation do not
establish true codec boundaries. Reuse retained CC0 records after local hash checks.

    python -I -B tools/token_framing_probe.py --sample ID PUBLIC_NAME path/to/file.ORF --bytes 131072 --seed 20261021
    python -I -B tools/test_token_framing_probe.py

Optional `--markov` adds a first-order binary Markov null fitted to adjacent-bit
counts of that same prefix, without wraparound or pseudocounts. The initial bit
uses its measured ones fraction; each following bit uses the fitted conditional
probability given the previous generated bit. An unobserved outgoing state falls
back to the measured ones fraction. Exact fit counts and fitted probability
estimates are reported.
This fitted probabilistic control does not exactly preserve finite density,
transitions or run histograms, or establish input stationarity or calibrated significance.
The default four-model report is unchanged.

    python -I -B tools/token_framing_probe.py --markov --sample ID PUBLIC_NAME path/to/file.ORF --bytes 131072 --seed 20261021

Optional `--local-byte-block 256` adds byte shuffling separately inside
consecutive fixed-size prefix blocks, including any short final block. A fresh
seeded generator is consumed in block order. Each block's exact byte histogram
and density are preserved, while within-block order, bit adjacency and maximal
runs are not. Output includes block size, complete-block count and tail bytes.
The default report is unchanged. These diagnostic blocks are not physical rows;
the assumed local permutation model does not calibrate significance or identify
camera framing. It can be combined with `--markov`.

    python -I -B tools/token_framing_probe.py --local-byte-block 256 --sample ID PUBLIC_NAME path/to/file.ORF --bytes 131072 --seed 20261021

Optional `--offset-bytes 1048576` selects an exact-length window of the
logical strip payload. The candidate parser restarts at that window's bit zero;
all null parameters and local-byte blocks use only that window. Reports retain
requested/actual length and absolute payload byte/bit anchors. A requested
window beyond the payload fails before statistics, including a short default
prefix. The old `prefix_bytes` and `requested_prefix_bytes` fields remain length
aliases for compatibility; `window` gives their offset context. Complete
zero-offset model statistics remain unchanged. These newly anchored parses are
not known whole-stream token boundaries and do not establish framing,
stationarity, significance or a decode. Use fixed offsets before outcomes.

    python -I -B tools/token_framing_probe.py --offset-bytes 1048576 --bytes 131072 --markov --local-byte-block 256 --sample ID PUBLIC_NAME path/to/file.ORF

Optional `--suffix-width-scan` adds every fixed suffix width k=2..8 to each
enabled model, keeping the default k5 reports unchanged. Each real/control byte
window is generated once and reused across widths, so the comparison uses
identical bit intervals rather than different token-block spans. Each candidate
consumes q zero bits, stop 1 and k suffix bits, with no extra escape skip. All
token/q0/ones counts and consumed/residual bits are retained; no complete token
gives a null q0 fraction. This is a descriptive common-window control comparison,
not calibrated significance, an estimator of optimal k or proof of camera
framing. Short residuals remain diagnostics. All enabled widths/models are
reported without selecting a winner; known-profile smoke files are not untouched
validation captures. Existing output is unchanged when the flag is absent.

    python -I -B tools/token_framing_probe.py --suffix-width-scan --markov --local-byte-block 256 --sample ID PUBLIC_NAME path/to/file.ORF --bytes 131072 --seed 20261021

**`token_anchor_sync_probe.py`** supports #197 with a distinct anchor diagnostic.
Restart the candidate q-zero/stop1/five-suffix parser at bits 0..7 of the same
exact byte window. Report every path's counts/q0/endpoints and the earliest
accepted token start common to all eight; only whole tokens count. Final
unaccepted cursors are excluded; no common start is censored and reported null.
Once paths meet their future is identical by determinism, which can also occur
on generated controls. Compare real/Bernoulli/byte/run/Markov/local-byte256 with
fresh seeded generators. Defaults: 131072 bytes, offsets 0/1048576, four seeds
20261021..20261024. Optional repeated offsets/seeds override those defaults.
Windows restart independently and are limited to 1 MiB. All local hashes must
match supplied retained verified CC0 hashes before TIFF parsing. Invalid inputs
and short windows return failure while retaining other aggregate records.
These known-profile descriptive diagnostics do not establish camera boundaries,
physical rows, significance, adaptation, values or a decode. No images or
raw/token arrays are emitted.

    python -I -B tools/token_anchor_sync_probe.py --sample ID PUBLIC_NAME VERIFIED_SHA256 FILE
    python -I -B tools/test_token_anchor_sync_probe.py

**`terminal_residual_null_probe.py`** supports lead #87 with finite iid
Bernoulli residual-length distributions for independently anchored first/last
4096-bit payload windows. It reports the complete PMFs, nonempty all-one
residual probabilities, observed candidate counts and every input failure.
The fair and in-sample fitted baselines are descriptive, not calibrated
significance tests. Tail-window anchors do not reproduce whole-payload
endpoints or decide padding versus a truncated token. Reuse retained CC0
verification after matching the exact local hash.

    python -I -B tools/terminal_residual_null_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_terminal_residual_null_probe.py

Optional `--fixed-density` adds exact counts for a uniform permutation of the
N window bits conditional on their K observed ones. For t complete tokens at
an N-bit boundary, the N-6t unary zeros have `choose(N-5t-1,t-1)` compositions;
the t stops are ones and the 5t suffix slots have `choose(5t,K-t)` assignments.
Summing their products over t counts complete-boundary strings. The empty
boundary contributes one at N=K=0. Nonempty residual count is `choose(N,K)`
minus the boundary count, including arbitrarily long rejected candidates.
Nonempty all-one residuals have length r=1..5, so their count is the sum of
boundary counts at `(N-r,K-r)`. Exact event counts and denominators accompany
floating joint/conditional probabilities; absent nonempty residuals give a
null conditional probability. This uses O(N) binomial evaluations per window
and a constant number of retained big integers, whose sizes grow with N.
Uniform bit-order exchangeability is a hypothetical control, not established
for camera data; conditioning density does not calibrate significance or
identify padding, codec framing or a decoder. Default output is unchanged.

    python -I -B tools/terminal_residual_null_probe.py --fixed-density --sample ID PUBLIC_NAME path/to/file.ORF

Separate opt-in `--fixed-density-lengths` extends the terminal-residual null
probe (#87, Builds on #11/#224/#257) with all N+1 exact residual-length
numerators, their common choose(N,K) denominator, exact normalization and
floating PMF. It includes long rejected candidates, whose first r-5 bits
must be zero. Seven rolling integer coefficient rows avoid retaining a full
N-by-K table. O(N*K) integer operations and O(N+K) retained integers have
costs that grow with integer size; this option is slower than event-only
counts. Tiny floating probabilities can underflow; exact counts remain
available. Default and `--fixed-density` outputs are preserved. The uniform
fixed-density model assumes exchangeable order and remains descriptive:
length-specific probabilities do not establish framing, padding, calibrated
significance or decoding. Reuse retained CC0 verification after matching
local hashes; new content needs its first licence verification.

    python -I -B tools/terminal_residual_null_probe.py --fixed-density-lengths --sample ID PUBLIC_NAME path/to/file.ORF

**`e400_single_pass_probe.py`** supports the remaining exception in #79.
It marks nonzero-low4 words and tests connected same-colour neighbour
components of size one or two, excluding whole components touching a
two-pixel boundary. Equal coordinate parity uses diagonal-1; unequal uses
axial-2. For increasing/decreasing raster orders, each marked word is
replaced once by the floor four-neighbour mean; initial marked words must
be uint16 multiples of 16 and unmarked words are fixed. For a pair it
inverts the earlier equation and replays every admissible later-site
initial word. Reports contain aggregate equations, candidates, replays,
components and exclusions only. Known public values motivated the model.
Compatibility does not establish actual camera order, sensor values or
universal correction rules; zero-low4 mapped sites, edges and larger
components remain untested. Reuse verified CC0 provenance after matching
the local hash; new content needs its first licence verification.

    python -I -B tools/e400_single_pass_probe.py path/to/E400.ORF
    python -I -B tools/test_e400_single_pass_probe.py

**`e400_exception_probe.py`** supports lead #79 and `specs/V0.md` G3.
It scans a licence-checked packed-16 input in TIFF byte order and tests every
nonempty subset of the axial-2 and diagonal-1 neighbour families under floor,
ceiling and nearest-half-up means. Output contains aggregate counts by low
nibble, edge exclusions, and residual tests for words unmatched by either
full-family floor mean. It also tests clearing neighbour low nibbles; no
pixel values, neighbourhood arrays or images are printed. Subset matches
are descriptive and do not establish the camera's processing order.

    python -I -B tools/e400_exception_probe.py path/to/E400.ORF
    python -I -B tools/test_e400_exception_probe.py

**`suffix_match_probe.py`** supports lead #31 with exact suffix-equality counts
against independent within-block permutations that preserve escape positions.
It prints aggregate JSON, with every declared lag and explicit sample failures.
The frozen discovery and validation cohorts are in `tools/cohorts/`; later files
use a separate `replication` cohort with the same design metadata. Local paths
are supplied separately and never appear in output. This bounded descriptive
measure cannot establish or exclude dictionary coding. Synthetic exhaustive
permutation tests run with `python -I tools/suffix_match_probe.py --self-test`.

    python -I tools/suffix_match_probe.py --cohort PUBLIC_COHORT.json --measured-by @yourhandle --sample ID path/to/file.ORF

**`token_loop_probe.py`** supports the double-integration/Lorenzo and plain
running-sum bullets of lead #31. It parses the first rows x payload-width
candidate tokens with the #11 model and maps each suffix to three fixed
residuals. It reports peak-to-peak growth for second-order per-row,
per-parity, Lorenzo and running-sum loops against four within-row token
shuffles, with all cells and nulls retained. Rows are nominal W-token blocks,
not physical image rows; within-row shuffles preserve each row's value
multiset and mean. Double/Lorenzo cells use a predeclared 1.5x threshold;
running-sum cells use a 0.5..1.5 "equal to null" band. These are descriptive
comparisons, not significance tests, a decode or a reproduction of the lead's
private figures. Stdlib only, aggregates only; no images or raw values.

    python -I -B tools/token_loop_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_loop_probe.py

Optional `--null-mode global` shuffles all mapped values in the selected
prefix with the same fixed seed rule; the default remains `within-row`.
Global shuffling changes nominal-row allocation and row means, while the
within-row control preserves both. Both are descriptive surrogates, not
calibrated significance tests, physical-row evidence or a reconstruction.

    python -I -B tools/token_loop_probe.py --sample ID PUBLIC_NAME FILE --rows 300 --perms 4 --null-mode global

**`flat_predictor_screen.py`** reproduces the bounded #31 flat-capture candidate
search. The raster, channel, value and 254 dark anchor are assumptions, not a
codec or established per-channel calibration. Results report incomplete
candidates separately; the 5.7–6.3 bits/site subset was a post-hoc amendment.
The shuffled control permutes the first 300000 payload bytes, seed 20261022.
The optional cross screen uses unshuffled inputs and a 200000-byte prefix.

    python -I -B tools/flat_predictor_screen.py --dark FILE --dark-sha256 HASH
    python -I -B tools/test_flat_predictor_screen.py

**`code_family_screen.py`** supports lead #339. It screens a payload for standard containers
(magic counts; zlib, raw DEFLATE, gzip, bzip2 and lzma/xz decompression at the first byte offsets,
output capped, each hit marked complete or partial from the decompressor's end-of-stream state),
measures recompressibility, and parses the whole payload with Rice (k 0..8, both stop bits),
Exp-Golomb (0..6), Elias gamma/delta and Fibonacci codes, reporting prefix and whole-payload consumed
bits and completed codewords separately. `--shuffle` runs the same tests on shuffled payload bytes.
The screen is bounded and descriptive: it cannot exclude other framings, parameters or hybrid coders.

    python -I -B tools/code_family_screen.py path/to/file.ORF [--shuffle]
    python -I -B tools/test_code_family_screen.py

**`q_parity_covariance.py`** addresses V2 G0 by decomposing pooled lag-1 and
lag-2 Pearson covariance of capped candidate q values into within- and
between-token-index parity components. It retains escapes and token order,
requires the full requested prefix, and reports undefined cases explicitly.
The parity classes are token indices, not physical rows or CFA labels.

    python -I -B tools/q_parity_covariance.py path/to/file.ORF --tokens 1000000
    python -I -B tools/test_q_parity_covariance.py

**`whole_family_null.py`** supports V2 G0. It counts nine literal candidate
families over a whole payload and a single same-length Bernoulli control fitted
to its full-payload ones fraction. It retains packed bytes rather than a bit
list. Endpoints, residuals and count per stored site are descriptive; they do
not identify a codec, framing, physical pixel correspondence or variant. Density
is preserved only in expectation and one seeded draw does not show significance.

    python -I -B tools/whole_family_null.py path/to/file.ORF --seed 20261021
    python -I -B tools/test_whole_family_null.py

**`rice_boundary_compare.py`** supports #339 by comparing complete literal stop-1 Rice
k=4 and k=5 endpoints from bit 0 in a fixed payload prefix. It aggregates shared-boundary
interval spans and word counts, and reports unmatched tails and residual bits. `--shuffle`
shuffles the whole payload with the stated seed before taking the prefix. Shared endpoints
do not establish physical framing, synchronization or the correct code family.

    python -I -B tools/rice_boundary_compare.py path/to/file.ORF --prefix-bytes 3000000 [--shuffle]
    python -I -B tools/test_rice_boundary_compare.py

**`bayer_grid_probe.py`** supports lead #338. On the candidate k=5 parse it counts suffix
equality on the lag lattice `dy*W + dx` (dy 0..3, dx -4..4) over a token prefix, next to one fixed
shuffle that permutes ordinary suffixes within W-token blocks (escape positions kept). It also reports
whole-payload token and residual-bit counts, the positions of large-q tokens, and (row % 2, col % 2)
tables of the most common tokens for chosen row windows. Token index -> (row, col) uses W from the
TIFF tags; that is a coordinate choice, not an established pixel map or CFA phase.

    python -I -B tools/bayer_grid_probe.py path/to/file.ORF
    python -I -B tools/test_bayer_grid_probe.py

**`flat_parity_profile.py`** reports the fixed #338 nominal-block q=0/suffix
0/8 parity contrast, training on blocks 2:202 and evaluating later complete
blocks. `--tokens` selects a prefix; without it the whole candidate stream is
profiled. Consumed and residual bits describe the whole parse in either mode.
A null verdict is undefined even when exit status is zero. The fixed
shuffle is descriptive; token blocks do not establish physical rows.

    python -I -B tools/flat_parity_profile.py --sha256 HASH --tokens 8000000 path/to/file.ORF
    python -I -B tools/test_flat_parity_profile.py

**`pixls_samples.py`** lists, checks and downloads raw.pixls.us Olympus/OM samples using the site's licence listing. It downloads CC0 files only and verifies SHA-256. See the top-level README.

**`manifest_rows.py`** turns local CC0 files into ready-made `samples/manifest.csv` rows, combining the licence listing with `orf_signature.py`.

**`strip_contiguity_audit.py`** supports #11 by auditing table-order strip
adjacency on the unique largest-strip-total IFD. It separately reports one-strip
inputs, gaps, negative table deltas, nonascending offsets and physical overlaps.
Invalid counts in any candidate IFD or a tied largest total fail explicitly;
this is a conservative selector, not unconditional equivalence to older
first-winner behavior. Provenance must be verified separately. `PUBLIC_ID`
may be a truthful public-CC0 label or pixls identifier; no local paths or payload
bytes are printed. This is container geometry, not a bitstream finding.

    python -I -B tools/strip_contiguity_audit.py --sample PUBLIC_ID PUBLIC_NAME SHA256 FILE
    python -I -B tools/test_strip_contiguity_audit.py

**`orf_signature.py`** prints one CSV row per file with its measured container and payload facts: SHA-256, magic, make, model, payload size, bits per sample, compression tag, payload offset and bytes, and bits per pixel. It reads the TIFF structure only and decodes nothing.

It exits with status 1 if any input fails, while preserving successful CSV rows
and reporting each failed input on stderr. Status 0 means every requested input
succeeded; `--help` also exits 0, and no arguments exits 2.

    python tools/orf_signature.py path/to/* > rows.csv

**`conformance.py`** runs the reference decoder (`decoder/orf_decode.py`) on files and prints per file the input SHA-256, packing, size, bytes consumed vs payload size, min/max, out-of-range count (for packed-16: words with a non-zero low nibble), smoothness and the output hash, then a summary. `--csv` gives the `samples/conformance-V0.csv` format. Supports ROADMAP.md.

    python -I tools/conformance.py path/to/*

**`test_orf_decode.py`** round-trip tests of the decoder on synthetic bytes: `python -I tools/test_orf_decode.py`.

**`bit_runs.py`** gives a histogram of zero-bit runs in the payload (MSB-first), as aggregate numbers. It's a starting point for bitstream work (the F1 lead, #11).

    python tools/bit_runs.py path/to/file.ORF --mb 1

Example output on raw.pixls.us `8549_OM System - OM-5 Mark II - 16bit (4_3).ORF` (CC0), first 1 MB:

    q= 0  share=0.48036
    q= 1  share=0.27349
    q= 2  share=0.13019
    q= 3  share=0.06272

**`orf_tokens.py`** parses the token stream described in lead #11 (q zero bits, stop bit, 5-bit suffix; escape at q >= 17) and prints aggregate statistics per file: tokens against width x height, bit alignment at multiples of the width, q histogram and escapes, suffix bit balance, H/L bit-group shares, the ones-density with the tokens per pixel a Bernoulli (independent-bits) null predicts next to the measured value, correlation of min(q,8) at token lags 1, 2, 3, 6 and the row stride, and mutual information at token lags 1-3 (H->L, L->H, L->L, H->H), the b2 context gain and vertical lag 2, each with a baseline that shows the estimator bias. Numbers are printed as measured, whether or not they match that lead. It parses a prefix by default (`--max-tokens`, `--rows`); `--all` parses the whole payload. `--escape-landing` tabulates, per escape q, where the stream re-synchronises (distance modulo 6) after each escape. H = b4b3 and L = b2b1b0 are only labels for bit groups; no signed or other meaning is assumed.

    python tools/orf_tokens.py path/to/file.ORF --rows 400
    python tools/orf_tokens.py path/to/file.ORF --all

**`token_row_stride.py`** scans a wide range of candidate token row strides
and scores a row-start q profile: for a stride S it folds the q sequence into
rows and compares the mean q of the first K tokens of each row with the rest,
over up to `--rows` rows. A positive peak is a candidate prefix periodicity;
on the calm E-M1 Mark II files the peak is the payload width, while busy
OM-5/OM-1 files peak at a larger, file-specific stride (for example S=5472 on
OM-5 id 6343, S=6010 on OM-1 id 5283 over 300 rows). This extends the W+/-4
scan of the row-period finding. Standard library only; `--self-test` runs a
synthetic check. The score is descriptive and does not establish a unique
physical row boundary. Supports specs/V1.md G3 and lead #30.

    python -I tools/token_row_stride.py path/to/file.ORF --rows 300
    python -I tools/token_row_stride.py --self-test

**`jpeg_dc.py`** decodes only the DC coefficient of each 8x8 block of a
baseline JPEG, for the first (luma) component. For an ORF it finds the largest
embedded preview (width and height at least 1000). On the E-M1 Mark II files the
3200x2400 preview gives a 400x300 luma grid. AC coefficients are skipped; no
image or pixel data is written. Standard library only. Supports the P0
token-to-luma probe and the geometry part of lead #11.

    python -I tools/jpeg_dc.py path/to/file.ORF

**`preview_pair_sensitivity.py`** supports the follow-up questions in leads
#327 and #295 that the 12x12 screen left open. It reuses `jpeg_dc.py` and the
same complete-block, area-mean, identity-aligned normalized grids as
`preview_pair_screen.py` at 12x12, 24x24 and 32x32, with the frozen r >= 0.98
cutoff and no alignment search. It reads standard EXIF capture time
(DateTimeOriginal, then DateTimeDigitized, then DateTime) and groups same-model
pairs by absolute camera-local wall-clock gap. It also compares exposure time,
F-number, ISO, lens model and focal length for same-model pairs above and below
the cutoff. Same-model uses the manifest `model` text matched by SHA-256. The
metadata comparison is a descriptive negative control, not a shared-exposure or
scene/capture classifier; time zones and wrong camera clocks are not corrected,
and EXIF agreement does not establish a shared scene. Time bins count scored
pairs for each grid and report unscored pairs separately; unscored pairs are
excluded from the high/low metadata classes. Read-only, standard library CPU,
aggregate JSON only. Verify input licences separately.

    python -I -B tools/preview_pair_sensitivity.py FILE [FILE ...] > sensitivity.jsonl
    python -I -B tools/test_preview_pair_sensitivity.py

**`token_luma_probe.py`** tests a fixed token-field to low-resolution luma
mapping against a within-row suffix permutation. The default `--map sum` takes
`v = b2 + b4`; `--map b2` and `--map b4` select that bit alone. Every map
zeroes escape markers, box-averages `v` over `--window` tokens within each row,
block-averages to the preview's luma DC grid, and correlates the row-centred
grids. The target comes from `jpeg_dc.py`; the null permutes the suffix tokens
within each row. It prints one aggregate line per file (`r`, shuffle mean and
sd, z, escape count). `--shift-null` additionally scores every circular shift
of the preview rows and prints the best shift, the observed rank among all
alignments (including the observed alignment), and the shift
mean, sd and maximum. A rank above 1 means a shifted preview scores at least as
well; the within-row shuffle null tests horizontal structure only, so the shift
null is a vertical-alignment sensitivity check, not a calibrated p-value. The
default `--rows 300` is the top token band; a full-frame reshape is not used
because the token row stride can drift. This is a low-frequency luma proxy, not
a full pixel decode. The camera rendering is a numerical sanity reference, not
sensor ground truth. Marginal map rankings do not establish unique bit
contribution or significance. Test:
`python -I tools/token_luma_probe.py --self-test`.

    python -I tools/token_luma_probe.py path/to/file.ORF --rows 300 --window 63 --perms 20
    python -I tools/token_luma_probe.py path/to/file.ORF --rows 300 --window 63 --perms 20 --shift-null
    python -I tools/token_luma_probe.py path/to/file.ORF --map b2 --rows 300 --window 63 --perms 20
    python -I tools/token_luma_probe.py --self-test

**`token_luma_stride_probe.py`** applies the same fixed b2+b4 luma map as
`token_luma_probe.py`, but takes W tokens from each S-token candidate row
(`--stride S`) instead of assuming a row is exactly the payload width. Optional
`--start-row` and `--offset` select later bands and the row-internal image
start; the null permutes the used suffix tokens within each W-token image row.
It prints aggregate `r`, shuffle mean and sd, z and escape count per file, and
writes nothing. A candidate stride is a periodicity of the q row-start profile,
not a physical row length, and a positive result is a low-frequency luma
correlate rather than a value mapping. Supports lead #149 and the row-stride
work of lead #144 / specs/V1.md G3.
`python -I tools/token_luma_stride_probe.py --self-test` checks the
stride/offset extraction and preview row crop.

    python -I tools/token_luma_stride_probe.py path/to/file.ORF --stride 5472 --rows 300
    python -I tools/token_luma_stride_probe.py path/to/file.ORF --stride 5472 --start-row 1000 --rows 300
    python -I tools/token_luma_stride_probe.py --self-test

**`token_luma_phase_probe.py`** keeps the fixed b2+b4 map and candidate stride
but scans the absolute row phase: row `r` is the W-token window at token
`r*S + phase`. A phase above `S-W` overlaps the next candidate row, so the phase
is an alignment hypothesis, not a physical row origin. The tool scans phases at
`--step`, refines the best over `--refine` phases, and can repeat the whole
search after `--perms` global suffix permutations; it prints phase 0, the best
phase and r, the top phases, null maxima and escape count, and writes nothing.
Supports the #296 stride/phase landscape and the phase-sensitivity question of
lead #149. `--self-test` checks a synthetic inserted phase.

    python -I tools/token_luma_phase_probe.py path/to/file.ORF --stride 5472 --rows 300
    python -I tools/token_luma_phase_probe.py path/to/file.ORF --stride 5472 --rows 300 --perms 1
    python -I tools/token_luma_phase_probe.py --self-test

**`token_value_probe.py`** supports leads #11 and #32 with band-wise
b2+b4 correlations, nominal versus whole-preview scale comparisons, column
statistics and fixed suffix-table transfer against numeric embedded-preview
luma DC. Rows are candidate token blocks at the payload width; physical row
boundaries and escape framing remain unresolved. The table measures a weak
statistical correlate, not sensor values, a predictor or a round-trip decode.
Within-row shuffles are descriptive; a four-shuffle z is not calibrated
significance. Licence-check the public training and test inputs first.

    python -I -B tools/token_value_probe.py --self-test
    python -I -B tools/token_value_probe.py table --train PUBLIC_TRAIN --test PUBLIC_TEST --rows 600 --mode s --lam 1 --smooth 10 --perms 4

**`value_map_probe.py`** (by @mtakemoto) measures suffix bridge energies under the three candidate suffix mappings from lead #32, against an exact permutation null, in 128-token blocks of the #11 parse. It is a frozen, pre-registered experiment: the sample IDs per phase (`discovery`, `validation`) and the settings are fixed on purpose, so it reruns that one design rather than measuring arbitrary files. It prints aggregate JSON only. `--self-test` runs its tests.

    python tools/value_map_probe.py --phase discovery --measured-by @yourhandle --sample 1993 NAME path/to/file.ORF

**`value_map_window_probe.py`** supports the later-window control in lead #32.
It reuses @mtakemoto's suffix bridge-energy arithmetic and the original #11
candidate scanner, scanning from payload bit zero while retaining only the
requested window. Start tokens must be multiples of 128; reported block indices
and lane parity are absolute. Each window holds at most 262144 tokens, and the
scan ends by token 100000000. It emits explicitly exploratory aggregate JSON,
source hashes, measured signature, absolute token/bit boundaries and escape
omissions. Licence-check samples first. The frozen six-file prefix experiment
is unchanged; later windows do not repair potential escape misalignment or
establish a decoder, physical row boundaries, or content/code causation.

    python -I -B tools/value_map_window_probe.py --sample ID PUBLIC_NAME path/to/file.ORF --measured-by @yourhandle --start-token 1048576
    python -I -B tools/test_value_map_window_probe.py

**`orf_v0_unpack.py`** scores candidate bit layouts for the uncompressed V0 files (`packed-12`, `packed-12.8`, `packed-16`, lead #28) on a small window of each file: value range, smoothness at same-colour horizontal and vertical distance 2 against distance 1, row correlation, and a row-stride test for the chosen layout. Text statistics only; it prints the layout with the lowest roughness and the margin to the next one.

    python tools/orf_v0_unpack.py path/to/file.ORF

**`layout_probe.py`** supports lead #77 by measuring strip gaps, stored-row
discontinuities, and natural versus two-field row-order scores over 400 centre
columns. By default it scores about 200 interior rows; `--all-rows` scores every
interior row, excluding the same boundary margins. Gap detection, pairing and
shift-curve sampling are unchanged. Output includes the scoring row counts.

    python -I tools/layout_probe.py --all-rows path/to/file.ORF

**`findings_index.py`** lists the verified findings under `findings/` by variant, with finder, verifier, title and status (verified or superseded). `--check` validates the files (file name, `Author:` matches the handle, `Verified by:` is another person, `Lead:` is `#n`, `Variant:` matches the folder, referenced IDs exist) and exits 1 on errors; CI runs it on pull requests.

    python tools/findings_index.py
    python tools/findings_index.py --check

**`trailing_ones_probe.py`** measures literal trailing one-bit counts for the
frozen full cohort in lead #87. It matches regular input files by streamed
SHA-256 regardless of filename or extension; duplicate cached copies count
once. It reuses `orf_signature.signature()` and the original
`orf_tokens.locate()` contiguous locator, checks their dimensions and payload
length agree, and requires `size_class=variable` and `compression_tag=1`.
Tag 1 alone does not distinguish fixed-size from compressed ORF payloads.
The frozen cohort has one strip per payload: this tool is not a generic parser
for separated strips.

The final byte, final eight bytes and whole payload are counted independently.
The tool checks that the two shorter counts equal `min(full, 8)` and
`min(full, 64)`; it makes no padding, token-end or decoder inference.
Measurement mode prints one JSON object containing public sample measurements,
sanitized failure categories, exact cohort-file and source hashes, and summary
histograms named `histogram_last_byte`, `histogram_last_eight_bytes` and
`histogram_full_payload`. Successful samples remain in frozen cohort order
when another required input fails; any failure returns a nonzero exit status.
No local paths or raw bytes appear in measurement output.

`--help` works alone. `--self-test` works alone and loads the independent
`test_trailing_ones_probe.py` unittest suite. Measurement mode requires all
three flags shown below.

    python -I tools/trailing_ones_probe.py --help
    python -I tools/trailing_ones_probe.py --self-test
    python -I tools/trailing_ones_probe.py --cohort tools/cohorts/lead87-trailing-ones-v1-full.json --sample-dir /path/to/samples --measured-by @yourhandle

**`byte_boundary_tail_probe.py`** supports lead #87 with an empirical reference
for trailing-one runs at every payload byte boundary, including cross-byte
runs. It compares the final run with all earlier boundaries in that same
payload, retaining full histograms, ties and exact ratio denominators. Empty
payloads reject; one-byte payloads have no earlier-boundary fractions. These
are descriptive frequencies, without endpoint exchangeability, significance,
padding, token-framing or decoder inference. Match local hashes to retained
CC0 verification before running; new content needs first verification. The
CLI retains successful samples and sanitized errors, exits nonzero for any
failure, and prints aggregates only. Stdlib; no sample data is written.

    python -I -B tools/byte_boundary_tail_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_byte_boundary_tail_probe.py

All of them use the standard library only (Python 3.8+). Contributions of new tools are welcome. Follow the rules above and RULES.md.

**`token_bit_chain_probe.py`** supports lead #29 item 4 and builds on #11.
It reports all four ordered b2/b4 bit-pair tables at lags 1..5, plug-in MI,
Pearson correlations and every fixed-seed within-block whole-token permutation
comparison. The fixed prefix contains at most 262144 complete tokens; whole
128-token blocks containing escapes and incomplete tails are omitted. Pairs
stay within retained blocks, which are not established camera rows. This is
descriptive pairwise dependence, not the historical multivariate conditional
chain, held-out gains, significance, a deeper law or a decoder. Licence-check
samples first; failures are sanitized and other sample reports retained.

    python -I -B tools/token_bit_chain_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_bit_chain_probe.py

**`v0_spec_check.py`** is an independent, aggregate-only implementation of
`specs/V0.md` at `bf56d39`, supporting lead #75. Original payload logic and
synthetic tests were written without target files, reference code, or output
hashes. Shared container code is limited to `orf_signature.Tiff` header/endian
and integer reads; an original wrapper validates relevant IFD descriptors.

    python -I tools/v0_spec_check.py --help
    python -I tools/v0_spec_check.py --self-test
    python -I tools/test_v0_spec_check.py
    python -I tools/v0_spec_check.py --measured-by @yourhandle --sample ID PUBLIC_NAME path/to/file.ORF

Repeat `--sample` for multiple files. IDs are distinct positive decimals; public
names may repeat. Match records by input SHA-256, never basename. Check CC0
licensing before supplying downloaded files. Each JSONL result includes public
identity, input/output hashes, measured signature, aggregates, selectors, source
hashes and pinned spec metadata. Failures emit sanitized categories, preserve
other results and return a nonzero exit code. No decoded data is written.

Selectors are **unverified spec generalizations**: packed-12 `IIRS` is plain,
`IIRO` reverses global four-byte words; no strip gaps means natural rows; one
packed-12 gap at the even-field boundary means two fields; packed-16 uses TIFF
byte order. Unsupported cases fail without trying alternatives. First/second
unit order is a convention, not physical pixel-order proof. The S4.3/S6 wording
ambiguity is resolved by preserving packed-16 stored words with **no numeric
shift**, including low nibbles. Above-4095 and nonzero-low-nibble counts are
separate measurements. Hashing uses explicit uint16 little-endian image rows.

Read-only mmap, individual strip reads, strict integer size classification and
row streaming are bounded by 8 GiB per file, 100,000 per dimension, 250,000,000
pixels, 4,096 IFDs and 1,000,000 strips. Malformed relevant fields, tied largest
IFDs, repeated pointers, overlaps, nonascending strips and unsupported gaps are
rejected. Report mismatches under these frozen assumptions; do not tune them to
expected hashes.

Input opening uses `os.O_NONBLOCK` where the platform has it: the acquired
descriptor is checked with `fstat` before any mmap/read, so a FIFO without a
writer is rejected promptly and later inputs still run. Where the flag is missing
(Windows), a non-regular path is refused by `os.stat` before opening, and the
opened descriptor is still checked with `fstat`. Descriptors close on success
and failure. Symlinks to regular files remain usable. `--help` and `--self-test`
are portable; the FIFO test skips where FIFOs or `O_NONBLOCK` are absent.

**`token_phase_probe.py`** supports the unverified token-phase part of lead #30
and builds on candidate parse #11. It reports every modulo-2..8 contingency
table between absolute token phase and joint suffix symbol `2*b4+b2`, together
with plug-in symbol entropy, phase-conditional entropy and mutual information.
The fixed prefix is 262144 complete tokens; escapes (`q>=17`) are omitted
without compacting indices, with zero extra escape bits. It requires a single
in-bounds variable-size strip and prints aggregate JSON with sample hashes,
measured dimensions, prefix shortfall, source hashes and sanitized failures.
Exit 1 signals any input failure or nonzero prefix shortfall; short-prefix
statistics remain visible but do not fulfill the declared fixed-prefix design.
Complete error-free reports return exit 0.
Licence-check downloaded samples first. This descriptive metric has no bias
correction, significance threshold or physical column interpretation; it does
not reproduce the historical conditional-context gain or private figures.

    python -I -B tools/token_phase_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_phase_probe.py

**`exif_sensitivity_probe.py`** supports the remaining ISO-setting question in
lead #106. It reports raw numeric Exif PhotographicSensitivity (0x8827) values
from the primary IFD's ExifIFD pointer alongside measured signatures. Missing
values remain absent; 65535 is flagged as a possible sentinel requiring extended
tags. It reads no maker notes, GPS, serials or preview pixels. It does not test
ISO/bpp correlation, scene content, or causality. Licence-check inputs first.

    python -I -B tools/exif_sensitivity_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_exif_sensitivity_probe.py

**`preview_date_stratification.py`** supports #347. It joins a complete
12x12 preview pair screen to hash-matched EXIF metadata and fixed public cohort
model/group labels. It reports same-second, same-day within/beyond 600 seconds,
different-day and unavailable timestamp buckets for all and same-model pairs,
including unscored and extension pair counts. Recorded times and model text do
not establish scene identity, physical camera identity or capture independence.
Cohort JSON is an array of objects with `sha256`, `model` and `group` (original
or extension); the UTF-8 files list contains one local path per line. Licence
verification is separate; no dates, previews or local paths are printed.

    python -I -B tools/preview_date_stratification.py --screen screen.jsonl --cohort cohort.json --files-from files.txt
    python -I -B tools/test_preview_date_stratification.py

**`capture_pair_calibration.py`** supports #295. It labels the pairs printed by
`preview_pair_screen.py` from each file's own metadata only (EXIF
DateTimeOriginal, payload width, file name): camera-written High Res ORF / ORI
companions require exactly matching stems after removing the extension; numeric
suffixes are preserved and copy suffixes are not normalized. Same-second
non-companions (bursts), same-session pairs within
600 s, same-day and different-day pairs. Same-session H pairs have unknown scene
identity; their hit rate is not an established false-positive rate. It reports
class counts alongside AUC and score ranges. A threshold is calibrated on
alternating shooting days only with at least 10 P and 10 H pairs on calibration
days; held-out validation also requires at least 10 of each. This descriptive
minimum does not establish statistical validity or independent captures. The
tool reports aggregates only; no previews, payloads or images.

    python -I -B tools/preview_pair_screen.py FILE ... > screen.jsonl
    python -I -B tools/capture_pair_calibration.py --screen screen.jsonl FILE ...
    python -I -B tools/test_capture_pair_calibration.py

**`preview_pair_payload_contrast.py`** supports #295 with a descriptive
comparison of two identified, SHA-256-checked files. Verify CC0 separately.
It compares declared payload bits per reported sample and candidate-token
statistics over the reported prefix span from payload bit zero. All complete
literal stop-1 k=5 candidate tokens in the prefix are in the fraction
denominator, including q >= 17 labels: those take the same five suffix bits
and skip nothing. Lag Pearson uses paired slices of `32*min(q,17)+suffix`;
constant or insufficient pairs are undefined. The composite is the L2 norm
of the four fraction differences and two lag-correlation differences, or
undefined if either lag difference is absent. Preview Pearson uses only
compatible baseline JPEG first-component grids of the same pixel size and
sampling; constant grids are undefined. Capture time and exposure tags
remain distinct as matched, mismatched or unknown. No pixel data are output.

    python -I -B tools/preview_pair_payload_contrast.py --sample ID_A HASH_A FILE_A --sample ID_B HASH_B FILE_B
    python -I -B tools/preview_pair_payload_contrast.py --self-test
    python -I -B tools/test_preview_pair_payload_contrast.py

**`paired_covariance_probe.py`** supports #302 Campaign B with an exploratory
candidate-index difference covariance diagnostic. Raw mode subtracts an assumed
zigzag mapping of literal stop-1 k=5 tokens at equal candidate indices. The
value mapping, token-to-pixel alignment, escape syntax and nominal W row stride
are unverified. Escapes remain masked at their original positions; each lag
reports its valid endpoint-pair count. Both parsed counts, requested-count
shortfalls and unmatched tails are explicit. Missing required metadata fails
compatibility; equal settings do not establish same scene or independent captures.
Masks may depend on the signal and support varies by lag; masking does not
repair unknown framing or validate the white-noise reference on camera files.

The synthetic reference assumes aligned physical sites, the same fixed linear
stencil, independent exposures and spatially white equal-variance noise. Under
those assumptions x[i]-x[i-d] has rho(d)=-0.5. A spatially colored synthetic
countercontrol demonstrates that exposure independence alone is insufficient.
RMSE ranks the supplied reference signatures descriptively and does not identify
a camera predictor. Short, masked or constant differences can have undefined
correlation and no winning reference. EMVA 1288 Linear 4.0 sections 2.5/6.6
motivate paired image variance measurements; this tool does not establish FPN
cancellation in raw proxies or claim EMVA conformity. Aggregate JSON only.

    python -I -B tools/paired_covariance_probe.py FILE_A FILE_B [--tokens N] [--max-lag L] [--stride W]
    python -I -B tools/paired_covariance_probe.py --synthetic [--tokens N]
    python -I -B tools/paired_covariance_probe.py --self-test
    python -I -B tools/test_paired_covariance_probe.py

**`token_lag_probe.py`** supports lead #29 item 6 and builds on #11 and
`suffix_joint_probe.py`'s bounded candidate scanner. In the first 262144 tokens,
it keeps complete 128-token blocks without q>=17, forms only within-block
pairs, and reports q>0 and low-three-suffix-symbol plug-in MI at all lags 1..5.
It emits exact contingency counts, 16 fixed-seed within-block whole-token
permutation MI values, selection counts, source/input hashes and sanitized
per-sample failures. Blocks are not established camera rows; comparison values
are descriptive, without a significance test. This different metric does not
reproduce #29's historical private held-out/smoothed estimates or establish
stationarity, magnitude meaning or a decoder. Check CC0 licences first.

    python -I -B tools/token_lag_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_lag_probe.py

**`token_scale_probe.py`** supports lead #29 item 7 with held-out binary-q
prediction from lag1 and preceding 8/16-token positive-q counts. It reports
exact training/test tables, losses, signed gains against frequency and lag1,
unseen contexts and all sixteen within-block permutation comparisons.
Requested-prefix completeness is explicit: incomplete inputs retain their
observed-block diagnostic scores, report `prefix_complete=false` and add an
`IncompletePrefix` error. Any shortfall or input failure exits nonzero; valid
reports survive mixed inputs, and failures expose public identity/error class.
Original even/odd 128-token blocks define the split; escape-containing blocks
and incomplete tails are omitted. Blocks are not physical rows, adjacent
split blocks may depend, and omission does not repair unknown framing.
These descriptive scores do not reproduce historical q-entropy estimates or
establish significance, a codec scale law or a decoder. Check CC0 licences first.

    python -I -B tools/token_scale_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_scale_probe.py

**`token_context_probe.py`** supports the held-out multivariate context step
for lead #29 item 4, building on #11 and the bounded `suffix_joint_probe.py`
scanner. Six fixed binary models use common within-block targets, Jeffreys
smoothing and original even/odd block training/test splits; escape-containing
blocks and incomplete tails are omitted. It reports exact train/test tables,
absolute held-out log-loss, nested gains, unseen-context counts and all sixteen
within-block whole-token permutation comparisons. Adjacent blocks can remain
dependent, and blocks are not camera rows. These descriptive transfer scores
do not reproduce historical private estimates or establish a conditional law,
significance or a decoder. Check CC0 licences before measurement.

    python -I -B tools/token_context_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_context_probe.py

**`token_zero_runs_probe.py`** supports the remaining b2 zero-run question in
lead #30 and builds on #11's candidate parse. In the first 262144 complete
tokens it splits at every q>=17 escape, omits that token, and counts maximal
positive-length b2 zero runs bounded by ones within a retained segment.
Leading, trailing and all-zero-segment censoring are reported separately.
It emits the full run histogram, integer moment sums, population moments and
the fitted positive-geometric variance `mean*(mean-1)`. This is descriptive,
without a fit/significance test, physical-row or run-copy interpretation.
Historical private figures have unspecified run-support/censoring definitions
and are not reproduced. Escape omission does not repair uncertain framing.
Outputs are aggregate JSON with hashes and sanitized per-sample failures;
licence-check samples first.

    python -I -B tools/token_zero_runs_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_zero_runs_probe.py

Optional `--start-token N --tokens K` selects K candidate tokens starting at
absolute token index N, counting escapes. Parsing always starts at payload
bit zero; only the selected window is retained in memory. Each window censors
both edges independently. Reports include skipped tokens/escapes, start and
length shortfalls, absolute start/end bit positions and selected-window bit
length. `prefix_shortfall` is retained as an alias of `token_shortfall` for
older consumers. Untouched windows can expose within-file variation but do
not establish stationarity, representativeness or a geometric law.

    python -I -B tools/token_zero_runs_probe.py --start-token 1048576 --tokens 262144 --sample ID PUBLIC_NAME path/to/file.ORF

**`escape_balance_probe.py`** supports the remaining b1/b0 suffix-balance
question in lead #11. In the fixed first 262144 complete candidate tokens,
it splits ordinary tokens strictly before versus after the first q>=17,
excluding every escape. Exact suffix histograms and b4..b0 one-counts are
reported, including empty groups, prefix shortfalls and sanitized failures.
No first escape means all ordinary tokens are in the before group. Framing
following an escape remains unknown; scene variation and unequal group sizes
prevent a causal interpretation. This new descriptive metric is not a
reproduction of historical private numbers. Check CC0 licences first.

    python -I -B tools/escape_balance_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_escape_balance_probe.py

**`token_width_lag_probe.py`** supports the nominal-width-lag part of lead #29
item 8, building on #11 and the bounded `suffix_joint_probe.py` scanner.
It reports exact binary tables and Pearson correlations at W, 2W, 2W-2,
2W+2 (past/current b2) and 2W-1 (past b4/current b2), pooled and by all four
target nominal-grid parity strata. W is measured payload width, not an
established token row stride or sensor/CFA grid. In the first 262144 complete
tokens it omits pairs with q>=17 at either endpoint without renumbering;
intervening escapes remain. Every candidate, omitted and retained pair count
is reported; empty/zero-variance correlations are null. These descriptive
aggregates do not reproduce historical private figures or establish donor
structure, parity invariance, significance or a decoder. Check CC0 licences first.

    python -I -B tools/token_width_lag_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_width_lag_probe.py

**`q_value_bridge_probe.py`** supports lead #32 with a preview-free bridge
metric for the q-inclusive readings `u=32*q+s` and `zigzag(u)`. It builds on
@mtakemoto's exact permutation-mean bridge design (#64) and #11's candidate
parse; PR #159 tests the same readings with a different predictor/preview
score. All four mapping/lane-count cells, exact block A/V terms, pooled
energies, separate absolute-parity pools and omissions are emitted. The fixed
262144-token prefix uses complete 128-token blocks, omitting whole blocks
containing q>=17 and the incomplete tail. No escape skip is added. Ratios
are sums of energies divided by sums of observed-multiset permutation means,
not averages of ratios or significance tests. Degenerate ratios are null.
Blocks and token parity are not physical rows/channels; omission cannot
repair unknown framing. Detrending removes drift, so these measurements
cannot establish a bounded reconstruction or reproduce historical private
growth figures. Licence-check public inputs first. Failed samples are
sanitized; successful reports survive and any failure makes the exit nonzero.

    python -I -B tools/q_value_bridge_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_q_value_bridge_probe.py

**`token_position_probe.py`** supports the still-open item 9 of lead #29,
building on #11 and `suffix_joint_probe.py`. It reports ordinary-q (0..16)
and unsigned-suffix (0..31) histograms at nominal positions 0..23 and the
remainder, plus pooled first10/first24/remainder counts, sums and means.
Only complete payload-width W-token rows from token0 contribute; q>=17
symbols are omitted without compacting indices. All escape omissions and
incomplete nominal-tail counts are explicit. W and origin are hypotheses,
not established physical rows; omission cannot repair unknown escape framing.
The historical row-start statistic did not specify its field/estimator, so
these new explicit metrics do not reproduce its values. No elevation criterion,
null model, significance or decoder is supplied. Check CC0 licences first.

    python -I -B tools/token_position_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_position_probe.py

**`token_b4_gate_probe.py`** supports the b4 significance-gate question in
lead #32 and builds on candidate parser #11. It emits complete low3/low4
unsigned histograms by b4, current-q/current-b4 and previous-q/current-b4
17-by-2 count tables, conditional probabilities and unsmoothed plug-in MI.
The first 262144 complete tokens use zero extra escape bits; q>=17 tokens
are omitted, with both endpoints required ordinary for lag1 pairs. Original
indices are preserved; omitted tokens are never joined. Both low-bit field
definitions are explicit because the historical phrase was unspecified.
No significance, independence, semantic gate or historical-number claim
follows; omission cannot repair unknown framing. Licence-check inputs first.

The b4-gate probe's optional `--q-stratified` flag adds exact within-q
low3/low4 contrasts and each file's equal-weight summary over its reported
support. Sparse strata and differing support limit comparisons. Missing files
or token-prefix shortfalls exit nonzero while retaining aggregate records.

    python -I -B tools/token_b4_gate_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_b4_gate_probe.py

Optional `--tokens 524288` requests a wider prefix; the default remains
262144. `b4_common_q_support.py` reads a four-sample `--q-stratified` aggregate
report and computes exact equally weighted contrasts on q strata with both b4
groups present in every file. Its direction is **mean(b4=1) minus mean(b4=0)**,
opposite the existing probe's emitted 0-minus-1 field. It also emits each
file's equal-weight baseline on that file's own eligible q strata in the same
1-minus-0 direction, plus counts, missing-group reasons and exact per-q values.
Empty common support is undefined. Sparse cells receive equal weight; neither
the common support nor its contrast is a calibrated or causal camera claim.

    python -I -B tools/token_b4_gate_probe.py --q-stratified --tokens 524288 --sample ID PUBLIC_NAME FILE
    python -I -B tools/b4_common_q_support.py AGGREGATE_REPORT.json
    python -I -B tools/test_b4_common_q_support.py

**`suffix_width_synthetic_controls.py`** reproduces synthetic endpoint
controls for #29 item 1. For a fixed polarity, later start positions cannot
move the next stop earlier, so a larger k strictly increases each common
word-index endpoint. Equal counts can still leave different residual tails.
Opposite polarities can produce the same count and exact end: eight repetitions
of `0101010` do so for stop-1/k=5 and stop-0/k=6. The two bytes `0040`
give equal counts at stop-1 with one residual bit for k=5 and none for k=6.
Camera framing, width and the historical per-row measure remain open.
Default discovery runs these two fixtures. Verification repeats them and adds
`0111010` repeated 16 times plus `0041`; in the latter the final stop bit
starts a truncated k=5 word. These fixtures have no camera input.

    python -I -B tools/suffix_width_synthetic_controls.py
    python -I -B tools/suffix_width_synthetic_controls.py --phase verification

**`suffix_width_probe.py`** supports the committed candidate k-scan requested
in V1 G8 and relates to lead #29 item 1. For each whole payload it reports
all k=2..8 and both stop-bit conventions: q opposite bits, one stop bit,
then k skipped suffix bits. Only complete tokens count; q>=17 has no extra
skip. Exact q histograms, escape counts, consumed/unconsumed lengths and
tokens per measured payload pixel are emitted. There are no row delimiters
or neighbour-dependence measures. Small residuals or near-one token ratios
do not establish the correct grammar, padding or a decoder. Single-strip
variable-size inputs with compression tag 1 are required; input size is
limited to 512 MiB. Failures are sanitized and successful samples retained.
Check CC0 licences first. Original scanner, stdlib only, aggregates only.

    python -I -B tools/suffix_width_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_suffix_width_probe.py

Optional `--block-tokens 262144` adds exact q0-count histograms over complete
fixed-size candidate-token blocks and separate tail counts, supporting the
within-file framing question in #197. The default output is unchanged. Blocks
under different grammars cover different bit intervals; a high q0 share or its
variation cannot select a true code or establish adaptation. All candidate
tokens, including q>=17, contribute; there is no fitted offset or escape skip.

    python -I -B tools/suffix_width_probe.py --block-tokens 262144 --sample ID PUBLIC_NAME path/to/file.ORF

**`token_count_closure.py`** supports specs/V1.md G3/G8 and lead #339. It parses
each whole payload from bit 0 under 25 suffix-width rules fixed in its docstring
before any cohort results: fixed k=4..7 and 21 causal adaptive rules
(JPEG-LS-style accumulators, previous-value bit length) with k chosen before each
token, and reports complete tokens minus W x H, the residual bits, escapes and
mean k. `--table` adds the k=5 joint count of min(q,17) x suffix. `--summarize`
reads the JSON lines back and prints per-rule closure counts by odd/even id, the
Spearman correlation of bpp with the k=5 excess (overall and within each public
name) and, for declared token predicates, the ten tightest ranges of
count / excess. A count near W x H does not prove a syntax; these are
descriptive statistics only.

    python -I -B tools/token_count_closure.py --sample ID PUBLIC_NAME path/to/file.ORF [--table]
    python -I -B tools/token_count_closure.py --summarize results.jsonl
    python -I -B tools/test_token_count_closure.py

**`token_affine_probe.py`** supports the untested GF(2) part of lead #29
item 4, building on #11 and #166/#169. It tests exact affine prediction of
current b2 and b4 from both bits at lags 1..12, with an intercept. All six
pooled/even/odd-target systems report context and target-augmented ranks.
The first 262144 complete candidate tokens use zero extra escape bits;
any 13-token context-plus-target window containing q>=17 is omitted without
compacting indices. A rank increase excludes only an exact affine predictor
of this context on these observed selected rows. It does not exclude noisy,
nonlinear or longer-context laws, identify a scrambler or physical rows,
reproduce historical private ranks, or decode. Escape omission cannot repair
uncertain framing. Check CC0 licences first. Stdlib, aggregate output only.

    python -I -B tools/token_affine_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_affine_probe.py

Every affine sample now reports `prefix_complete`. Incomplete requests retain
all selected-row diagnostic ranks/consistency but make the CLI exit nonzero;
those verdicts cover only observed rows. Failed public identities appear
in `failures`, with sanitized exception classes, while valid
reports remain in `samples`. Any input failure also exits nonzero. Every ID
is validated before reading samples. Existing complete-prefix ranks/counts
are unchanged. Reuse retained CC0 verification after matching the local hash.

**`suffix_width_lag_probe.py`** follows the neighbour-dependence question after
the candidate width scan (#29, V1 G8). All k=2..8 and stop=0,1 grammars use
their first 262144 complete tokens and zero extra escape skip. All lags1..5
report exact q-positive 2x2 and fixed low-two-suffix-bit 4x4 tables and
unsmoothed plug-in MI, omitting only q>=17 endpoints without compacting
indices. Intervening escapes remain; omission cannot repair unknown framing.
Reports include endpoints, shortfalls, omissions, public/source hashes and
sanitized failures. Equal alphabets do not remove finite-sample, marginal
or selection bias: MI does not rank/select grammars. No null, significance,
physical rows, historical private-value reproduction or decode is claimed.
Licence-check public inputs first. Stdlib, reads files/prints aggregates only.

    python -I -B tools/suffix_width_lag_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_suffix_width_lag_probe.py

Optional `--block-rotation-control` adds a separate matched descriptive
control for #29/V1 G8. Complete 128-token blocks from token zero are kept
only when every q<17; incomplete tails are excluded. At lag L=1..5, M=128-L
donors at indices 0..M-1 pair with fixed targets L..127. The control rotates
these M donor tokens by floor(M/2), modulo M. Both observed and control
tables therefore have identical donor/target marginals in each block and
pooled. Exact q-positive and low2 suffix tables, MI, signed observed-minus-
control differences and selection counts are reported for every grammar.
The default endpoint-only report stays unchanged. Whole-block selection
differs from that default. This single deterministic rotation preserves
block mixtures but can retain longer dependencies; it is not a null
distribution, significance test, unbiased correction or grammar selection.
Blocks are not physical rows and omission cannot repair escape framing.
Reuse retained CC0 verification after matching the local hash; new content
needs its first licence verification. Reports contain aggregates only.

    python -I -B tools/suffix_width_lag_probe.py --block-rotation-control --sample ID PUBLIC_NAME path/to/file.ORF

`token_phase_context_probe.py` also emits a separate `heldout` report for
lead #30. Complete 128-token blocks containing any q>=17 and the incomplete
tail are omitted. Original even-index blocks train; original odd-index
blocks test. Each retained block contributes local targets 2..127, so no
source triple crosses a split boundary. The fixed target/context are
Y=b2(t), C=2*b4(t-1)+b2(t-2); phase is the absolute index modulo m=2..8.
For identical held-out targets it compares Jeffreys-smoothed binary
P(Y|C) with P(Y|C,phase), emitting full train/test tables, denominators,
unseen-training-context counts, both log losses, and signed baseline-minus-
phase gains. Negative gains are retained. Absent training data predicts 0.5
with null gain; absent test data gives null loss/gain. This whole-block
selection differs from the earlier triple-wise plug-in tables, which remain
unchanged. Adjacent blocks may remain dependent; these descriptive scores
are not unbiased estimates, significance/null calibration, historical
private-gain reproduction, physical columns or a decoder. Excluding escapes
cannot repair unknown framing. Reuse prior CC0 verification after checking
the local file hash against its verified record; new content needs its first
licence verification.

    python -I -B tools/token_phase_context_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_phase_context_probe.py

**`token_band_profile.py`** supports lead #144's later-band question with
fixed candidate strides and absolute boundaries r*S from token zero. Each
300-row band reports exact capped-q contrast moments, signed mean/SE,
escape counts and incomplete-band accounting. Zero variance gives a null
score, retaining its signed mean. No stride search or phase refit occurs.
The default starts are candidate-row ordinals 0, 1000 and 2000, not physical
rows. Changing profiles can reflect content, phase or framing; they do not
establish stride drift, significance or a decoder. Candidate unary-plus-five
parsing keeps q>=17 with zero extra skip and caps q at 40. Reuse retained CC0
verification only after matching the supplied public SHA-256; the hash is
checked before parsing. Every supplied sample identity survives failures,
with a nonzero exit for any failure or shortfall. Reads/prints aggregates only.

    python -I -B tools/token_band_profile.py --sample ID PUBLIC_NAME VERIFIED_SHA256 path/to/file.ORF --stride 5240 --stride 5472
    python -I -B tools/test_token_band_profile.py

**`token_width_context_probe.py`** supports lead #29 item 5 with held-out
b2 prediction beyond five fixed local alternating taps. It adds nominal-width
remote bits separately/jointly and compares deterministic +128-lag controls.
All eleven models share target eligibility, original target-block train/test
splits, Jeffreys smoothing, exact tables, signed gains and unseen counts.
Contexts cross blocks; reused donors and adjacent splits remain dependent.
Shifted controls may retain width structure and are not exchangeable nulls.
This is descriptive tooling, not the historical feature search, physical
rows, significance or decoding. Hash-match retained verified CC0 inputs first.

    python -I -B tools/token_width_context_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_width_context_probe.py

**`token_phase_surrogate_probe.py`** adds a separate conditional phase-offset
comparison for #30, Builds on #11/#203/#211. It preserves the fixed 262144
candidate-token prefix, 128-token whole-block escape selection, original
even-block training/odd-block test split, local targets 2..127, context
C=2*b4(t-1)+b2(t-2), and target Y=b2(t). Every modulus 2..8 gets sixteen
surrogates: independently add a uniform offset 0..m-1 to all phase labels
in each retained block, leaving context/target ordering and split fixed.
Random(20261021+replicate) is restarted for each modulus and consumed in
retained original-block order, including both splits. Full observed and
surrogate train/test tables, offset histograms, Jeffreys losses, signed
gains, and rank counts (<, =, > observed) are emitted. There is no inferential
p-value: exchangeability of these offsets is assumed for this diagnostic,
not established for actual ORFs. Adjacent blocks can depend and within-block
phase structure remains. The comparison does not repair framing, reproduce
historical private gains, establish physical columns or decode. Known-profile
smoke inputs are tool validation rather than untouched confirmation. Reuse
retained CC0 records only after matching the local SHA-256. Stdlib, reads
samples and prints aggregates only; missing inputs and shortfalls exit nonzero.

    python -I -B tools/token_phase_surrogate_probe.py --sample ID PUBLIC_NAME path/to/file.ORF
    python -I -B tools/test_token_phase_surrogate_probe.py

**`token_tail_distribution_probe.py`** supports #144's candidate extra-token
question, Builds on #11/#218/#234. At a fixed supplied stride S and measured
width W, T=S-W defines tail positions [W,S). Every complete candidate row
contributes exact uncapped q and five-bit suffix histograms to the tail,
first-width [0,W), preceding [W-T,W), and middle [S//2,S//2+T) regions.
Both comparison windows have T tokens and fit inside first-width; they can
overlap each other for some geometries. Histograms include q>=17, with zero
extra escape skip. Reports retain region counts, q sums, localized escapes,
entropies, tail-versus-comparison total-variation distances, all band
shortfalls, endpoints and source/input hashes. Incomplete final candidate
rows contribute no region statistics. Defaults are 300 candidate rows at
ordinal starts 0/1000/2000, with absolute r*S boundaries and no phase/stride
fit. Position comparisons are descriptive and not exchangeable nulls;
differences cannot identify padding, headers, a field, physical rows or an
actual entropy grammar. Unknown post-escape framing remains unresolved.
No significance, historical private-number reproduction or decode is
claimed. Reuse retained CC0 verification after matching the supplied hash,
which the tool checks before TIFF parsing. Every sample identity survives
sanitized failures; any failure or shortfall returns nonzero. Stdlib,
reads files/prints aggregates only.

    python -I -B tools/token_tail_distribution_probe.py --sample ID PUBLIC_NAME VERIFIED_SHA256 path/to/file.ORF --stride 5472
    python -I -B tools/test_token_tail_distribution_probe.py

**`token_cyclic_phase_probe.py`** supports the fixed-stride phase question in
lead #144 and builds on #11/#218. For each original S-token candidate row,
the head at phase p uses positions `(p+j) mod S` for j=0..head-1; the rest is
its complement. Every phase therefore uses identical tokens, including wraps
within the original row, rather than shifting contiguous row boundaries.
All phases report exact capped-q sums and contrast moments, signed mean/SE,
and all minimum/maximum ties. Phase zero equals `token_band_profile.py`.
Defaults are head 32, 300 candidate rows, ordinal starts 0/1000/2000.
Candidate unary-plus-five parsing retains q>=17, caps q40, and skips zero
extra escape bits. Reports retain shortfalls, sanitized failures, hashes and
public identities; any sample failure/shortfall gives a nonzero exit. Reuse
retained CC0 provenance after matching local SHA-256; new content requires
first verification. Selected phase extrema are descriptive, with no null,
calibrated significance, true-framing, physical-row or decoder inference.
They do not estimate later best strides or separate scene from framing.
Stdlib only; reads files and prints aggregate JSON, no token/pixel dumps.

    python -I -B tools/token_cyclic_phase_probe.py --sample ID PUBLIC_NAME VERIFIED_SHA256 path/to/file.ORF --stride 5240
    python -I -B tools/test_token_cyclic_phase_probe.py

**`token_phase_holdout_probe.py`** extends #144's cyclic diagnostic (#240)
with a first-half training phase and a second-half evaluation at the frozen
phase. Selection maximizes mean capped-q head-minus-rest contrast, with the
lowest phase breaking ties. Heads wrap within each original absolute r*S
candidate row. The report retains all training phase contrast moments,
held-out selected/zero-phase moments, and 99 independently row-rotated
conditional reference contrast sums, with exact seeds and exceedance counts.
These references preserve each row's multiset and cyclic shape but remove
common phase; they are descriptive, without a p-value or physical-row claim.
Inputs reused from earlier studies remain exploratory. No stride search,
contiguous-boundary refit, true escape syntax or decoding is established.
Incomplete requested bands are rejected without phase selection.

    python -I -B tools/token_phase_holdout_probe.py --sample ID PUBLIC_NAME VERIFIED_SHA256 path/to/file.ORF --stride 5472
    python -I -B tools/test_token_phase_holdout_probe.py

`unit_order_probe.py` supports lead #75 and V0 gap G4 with the original
central-300-stored-row edge metric; `--all-rows` measures the entire stored
frame instead. It reports exact within/cross-unit sums,
selected counts, means and cross/within ratios for emitted and swapped pairs.
Selection is strictly gradient > THRESHOLD; an empty selection reports null
means/ratios, and zero within sum reports a null ratio. Every explicit public
sample identity survives sanitized failures, which make the exit nonzero.
Legacy directory arguments remain accepted, but output is now aggregate JSON
instead of formatted text; directory scans process regular files only.
Unspecified packings are explicitly skipped. Container parsing, byte-order
selection and unpacking reuse the reference decoder unchanged. The statistic
does not establish physical pixel order or change conformance hashes. Match
local hashes to retained verified CC0 records before measurement.

    python -I -B tools/unit_order_probe.py 300 --sample ID PUBLIC_NAME FILE
    python -I -B tools/unit_order_probe.py 300 --all-rows --sample ID PUBLIC_NAME FILE
    python -I -B tools/unit_order_probe.py 300 SAMPLE_DIR
    python -I -B tools/test_unit_order_probe.py

**`token_head_stride_probe.py`** adds a local head-by-stride diagnostic for
#144's remaining head-sensitive maximum question; Builds on #11/#218/#230.
Defaults: heads 8/32/128, integer strides supplied-center-16 through center+16,
150 training rows and 150 test rows. All absolute r*S candidate blocks retain
exact capped-q moments, escapes, signed mean/SE and completeness. For each
head, the greatest defined signed training score selects a stride; ties in
the computed floating score select the lowest stride. Undefined scores cannot
win. The test begins at candidate ordinal ceil(rows*maxS/minS) for EVERY
stride, so its earliest token is at or beyond the latest token used by ANY
training candidate. Global endpoints and the intervening gap are explicit.
All candidate test cells are printed, but only training chooses the reported
selection. Candidate windows cover different token spans, and heads overlap;
this is an exploratory descriptive comparison, with no null or calibrated
significance. A boundary maximum cannot establish a global peak. Known-profile
reused files are not untouched confirmation. No phase adjustment, physical
rows, actual escape syntax, historical private-value reproduction or decoder
inference. Candidate unary-plus-five retains q>=17, caps q at 40, skips zero
extra escape bits. Every requested split must complete; any shortfall or
sanitized input failure returns nonzero while retaining all input identities.
Match supplied hashes to retained verified CC0 records; the tool checks local
SHA256 before TIFF parsing. Stdlib only; reads files/prints aggregate JSON.

    python -I -B tools/token_head_stride_probe.py --sample ID PUBLIC_NAME VERIFIED_SHA256 CENTER path/to/file.ORF
    python -I -B tools/test_token_head_stride_probe.py

**`e400_zero_low4_probe.py`** addresses #79's zero-low4 selection limitation
(Builds on #146/#190/#215/#261). It counts the entire stored-raster interior,
excluding two pixels at every edge, with diagonal-1 means at equal coordinate
parity and axial-2 elsewhere. All four parity strata retain zero/nonzero-low4
denominators, exact means, floor-only means and nonmatches. Zero-low4 exact
candidates also retain a 0..4 histogram of nonzero-low4 selected neighbours.
These are arithmetic candidates, not identified corrections: constant and
affine scenes can satisfy all equalities without any mapping operation.
No camera mechanism, processing order, sensor values, significance, finding
or decoder change follows. Reuse retained CC0 provenance after local hash
matching; the required hash is checked before TIFF parsing. Stdlib only,
read-only packed16 strips, aggregate JSON, sanitized failures return 1.

    python -I -B tools/e400_zero_low4_probe.py FILE2151 --sha256 VERIFIED_SHA256
    python -I -B tools/test_e400_zero_low4_probe.py

**`payload_band_lag.py`** adds parser-independent raw-bit lag screening for
#296 (Builds on #144/#29/#30). It checks a required full-file SHA-256 before
reading a caller-declared contiguous payload extent. Supply ordered disjoint
byte-window starts and a frozen bit-lag grid. The first band selects the maximum
signed binary Pearson phi (lowest lag breaks exact ties); that lag is retained
unchanged on validation bands. Every lag cell retains exact pair/marginal/joint
counts. Absolute and payload-relative bit extents, uncovered bytes, all ties,
range-boundary winners and undefined constant windows are explicit. Each local
byte-shuffle replicate reruns the whole supplied lag search; maxima and the
frozen-lag scores are both printed. The null preserves each block's byte
histogram and within-byte structure, not arbitrary camera dependence. Results
are descriptive: sparse windows, coarse grids, overlapping pairs, no calibrated
p-values, no phase/change-point model, and no physical-row or decoder claim.
Establish the extent and retained CC0 provenance separately; a hash proves
identity, not licence. Stdlib CPU only; aggregate JSON and sanitized failures.

    python -I -B tools/payload_band_lag.py FILE --sha256 HASH --sample-id ID --sample-name PUBLIC_NAME --offset OFFSET --length LENGTH --starts 0 START2 START3 --window-bytes 65536 --lag-min 32768 --lag-max 65536 --lag-step 1024
    python -I -B tools/test_payload_band_lag.py

**`payload_stride_landscape_probe.py`** supports #296. It reads declared
strips in table order, without gaps, and scans a prefix of literal stop-1 k=5
candidate tokens (q capped at 31 for scoring; no escape skip). It reports
consumed bits, full payload bits and parsed tokens outside complete bands.
The default budget is 2,097,152 tokens. In each full disjoint band it searches
stride at **phase zero** by head-minus-tail q elevation z-score, then profiles
mean elevation by phase only at the chosen stride. The within-128-token-block
shuffle null covers the phase-zero search only. The final-band winner is held
out of both fits: the fixed predictor requires one training band, and linear
drift requires two. This comparison does not establish physical rows.

    python -I -B tools/payload_stride_landscape_probe.py FILE --sha256 HASH
    python -I -B tools/payload_stride_landscape_probe.py --self-test
    python -I -B tools/test_payload_stride_landscape_probe.py


**`sensor_rejection_controls.py`** is a synthetic-only rejection-control
baseline for research plan #301. It prints exact aggregate range, lag-2,
coordinate-parity-lane and fixed-central-seam counts, with scalar features.
Development maxima from smooth, checker-textured and dark toy controls at two
noise scales define an illustrative upper-envelope rule; new seeds from the
same families receive full per-trial and scene/noise/mapping confusion reports.
The non-identity mappings are reversible by construction, not empirically
impossible sensor arrays. Complement can retain every feature, and valid toy
controls can exceed development maxima. With the strict binary64 comparison,
one of the 31 development non-identity rejections is a rounding-level tie
(lane spread exceeds its limit by about 4.55e-13), not discriminating evidence.
No universal thresholds, held-out scene/body validation, V0/ORF evidence,
effective precision, black level, CFA
or sensor truth is established. No files are read or written. CPU stdlib only;
`--benchmark` optionally includes experiment wall time, excluding JSON output.

    python -I -B tools/sensor_rejection_controls.py
    python -I -B tools/test_sensor_rejection_controls.py

**`cohort_design_audit.py`** supports #299/#318 with exact categorical design
rank, nullspace and conditional rank increments over explicit public manifest
IDs. The recorded mode is a width proxy; algebraic support does not establish
independent captures or causal effects. No raw files are read.

    python -I -B tools/cohort_design_audit.py --manifest samples/manifest.csv --ids 1993 1994 1995 1996
    python -I -B tools/test_cohort_design_audit.py

**`capture_metadata_audit.py`** supports #318's capture-group metadata question.
It checks every input hash and CC0 licence against retained records before
reading metadata, then reports model/time availability and repeated groups
without printing timestamps or local paths. Matching make, model and recorded
second does not establish the same physical camera or independent captures.
Timezone, subseconds and clock accuracy are not evaluated.

    python -I -B tools/capture_metadata_audit.py --licence-records RECORDS.json --sample ID PATH
    python -I -B tools/test_capture_metadata_audit.py

Repeat `--sample ID PATH` for each public sample in the declared cohort.

**`payload_feature_probe.py`** supports #299 with fixed raw-bit windows and
aggregate density, transitions, byte entropy and run spectra. Schema v2 follows
TIFF strip-table order, excludes physical gaps and explicitly omits planned
cross-strip windows without replacement, including adjacent strips. Zero usable
windows are reported, not replaced. This does not assign variants or clusters.
Match supplied hashes to retained CC0 records before using any sample tool.

    python -I -B tools/payload_feature_probe.py --sample ID PUBLIC_NAME VERIFIED_SHA256 FILE --window-bytes 65536 --windows 3
    python -I -B tools/test_payload_feature_probe.py

**`body_label_holdout.py`** supports #299/#329 using the aggregate feature
report and public manifest. File-held-out body centroids compare bitrate,
raw-bit means and their union with training-fold scaling; every fold and
failure remains visible. File holdout is not capture/scene holdout, causal
attribution or variant discovery. No raw files are read by this diagnostic.

    python -I -B tools/body_label_holdout.py --features FEATURES_JSON --manifest samples/manifest.csv --ids ID_A ID_B ID_C
    python -I -B tools/test_body_label_holdout.py

**`run_reorder_search.py`** supports #322 and the closed #297 protocol with a
complete frozen width/phase/window search under run-order surrogates. Exact
global run multisets, endpoints, density and transitions are preserved; local
window density and byte histograms are not. Complete candidate/maxima ledgers,
ties and boundary winners remain visible. Surrogate tail diagnostics do not
establish camera exchangeability, significance or framing.

    python -I -B tools/run_reorder_search.py --sample ID PUBLIC_NAME VERIFIED_SHA256 FILE
    python -I -B tools/test_run_reorder_search.py

**`synthetic_adaptive_resync.py`** supports #300 with original state-dependent
Rice grammars, explicit edit coordinates, incomplete tails and censored
recovery. State selects k injectively, so aligned-interval state/value equality
and coincident boundary/state recovery follow structurally. No camera inference,
generator classifier or matched null is supplied.

    python -I -B tools/synthetic_adaptive_resync.py --self-test
    python -I -B tools/synthetic_adaptive_resync.py

**`payload_perturbation_resync.py`** supports #300 with single-bit edits at
fixed offsets in the declared strip sequence (table order, excluding gaps).
The file-mode digest checks identity, not licence. Measurements use the first
reported payload bit span, without discarding a startup marker. Literal
stop-1 k=5 and k=4 and fixed 5-bit are candidate readings, not camera syntax.
In k=5, q >= 17 is only a label; five suffix bits are read and nothing is
skipped. The report measures mapped boundary agreement and a sustained run of
matching spans. Anchors outside the stream or with at most 32 bits remaining
are skipped and listed apart from right-censored trials. No value-error
propagation is measured.

    python -I -B tools/payload_perturbation_resync.py FILE --sha256 HASH --max-bits 16384
    python -I -B tools/payload_perturbation_resync.py --self-test
    python -I -B tools/test_payload_perturbation_resync.py


**`v0_sensor_controls.py`** supports #301/#325 with fixed packed-16 V0 windows
and the unchanged synthetic rejection envelope. Stored words are separate and
unclassified; floor(word/16) is an explicit diagnostic scale assumption. Both
identity rejection and nonidentity acceptance are retained. General layout
selectors, physical precision, black level, CFA and sensor truth remain open.

    python -I -B tools/v0_sensor_controls.py --sample ID PUBLIC_NAME VERIFIED_SHA256 FILE
    python -I -B tools/test_v0_sensor_controls.py

**`sensor_window_scale_probe.py`** supports #301 and specs/V0.md Gap G8.
It reports how the synthetic features and confusion counts change across
window dimensions using the fixed generator and an envelope fitted separately
at each scale. Changing the footprint also changes sampled scene values and
can introduce clipping. The synthetic affine control requires a window area
coprime to 5, so scale multipliers that are multiples of 5 are excluded.
Packed-16 V0 sample reports evaluate identity windows only. Output is aggregate
JSON.

    python -I -B tools/sensor_window_scale_probe.py --scales 1 2 4 [--no-heldout]
    python -I -B tools/sensor_window_scale_probe.py --sample ID NAME SHA256 FILE --scales 1 2
    python -I -B tools/sensor_window_scale_probe.py --self-test
    python -I -B tools/test_sensor_window_scale_probe.py

**`frozen_bit_context.py`** supports #298/#332 with discovery-selected binary
contexts, quantized probabilities, explicit model cost and file holdout. It
prints the complete order ledger and exact-count shuffled-bit control. Scores
are normalized predictive log loss plus parameter cost; no serialized coder,
framing/termination/padding cost, round trip or reconstruction is implemented.

    python -I -B tools/frozen_bit_context.py --manifest samples/manifest.csv --discovery DISCOVERY_FILE --validation VALIDATION_FILE
    python -I -B tools/test_frozen_bit_context.py

**`frozen_context_calibration.py`** tests a fixed seven-point odds calibration
of frozen order-0 and order-8 models on disjoint per-file windows. It reports
all calibration candidates and heldout scores with equal three-bit index costs;
calibration data transmission is excluded, and scores are not a codec.
Inputs require retained CC0 provenance matched by local hash and manifest.

    python -I -B tools/frozen_context_calibration.py --manifest samples/manifest.csv --discovery FILE1993 FILE1995 --validation FILE
    python -I -B tools/test_frozen_context_calibration.py

**`stride_harmonics.py`** supports lead #724 and builds on #144. It takes the
row-stride scan of `token_row_stride.py` (imported, so the score and defaults
are identical) and asks where the secondary candidates sit: peaks are z >=
`--z-min`, greedily suppressed at `--suppress` tokens and at least
`--min-distance` from the best stride, mapped to the nearest integer to `W*p/q`
with `q <= --q-max`, and reported with the per-file counts within `--tolerance`
tokens of such an integer and exactly on `W*p/q`, plus the chance rate a random
scored stride would reach on the same grid. On 50 own OM-5 files (W = 5240) 16
of 23 peaks are within 2 tokens of `W*p/q` and 15 exactly on it, against 0.0416
by chance (lead #724, unverified, files not shared): consistent with fold
harmonics of a period at the payload width rather than wider rows.
`--control synthetic|tiled|shuffle --period P --seed N` scores a sequence
resampled from the file's own head and rest q distributions at that period, the
real prefix tiled at that period, or one seeded permutation of the real prefix,
which varies the row-start contrast independently of the content. Output is
keyed by input order, and `--names` is opt-in because inputs may be private. A
peak is a candidate periodicity, not a physical row boundary; the scan does not
establish that W is the true period.

    python -I -B tools/stride_harmonics.py FILE [FILE ...]
    python -I -B tools/stride_harmonics.py FILE --control synthetic --period 5240
    python -I -B tools/stride_harmonics.py --self-test
    python -I -B tools/test_stride_harmonics.py

### `vertical_landmark_probe.py`

Bounded numeric pilot for owner-authorized vertical-bar captures (#302/#197).
It checks two unequal low-profile intervals in 128-bin embedded-preview DC
column means, with three fixed central sub-bands. One candidate payload rule
is tested without fitting: k=5/stop=1, phase zero, nominal width W and ordinary
suffix b2+b4 over the central half of nominal rows. Identity, reversed and
circularly shifted preview correlations and cross-file scores are descriptive;
they do not establish physical rows, raw clipping, a predictor or a codec.
The first JPEG frame component must have maximum horizontal and vertical
sampling factors; the component's color meaning is not established here.
Private input hashes, paths, capture dates, serials and GPS are not printed;
`--names` opts into basenames. No images or profile arrays are written or
printed. Establish ownership/permission or CC0 provenance before use.

`--blank FILE` adds an explicitly identified blank comparison, only when
model, payload and preview geometry, exposure time, aperture, ISO and focal
length match. Preview differences undo each file's first-frame-component DC
quantizer; candidate differences subtract the unchanged b2+b4 proxy.
Missing/mismatched settings are reported as
ineligible. This is a rendering/proxy diagnostic, not subtraction of known
sensor values. Self-tests include 8/16-bit DQT headers, known matched-profile
differences with unequal quantizers, an all-zero blank difference, and an ISO
mismatch. The original identity/reversal/circular diagnostics are unchanged.

    python -I -B tools/vertical_landmark_probe.py --self-test
    python -I -B tools/vertical_landmark_probe.py --intake-only FILE [FILE ...]
    python -I -B tools/vertical_landmark_probe.py FILE [FILE ...]
    python -I -B tools/vertical_landmark_probe.py --blank BLANK FILE [FILE ...]

### `patent_capped_prefix_probe.py`

Tests two fixed source-grounded hypotheses from [US7259698B2](https://patents.google.com/patent/US7259698B2/en), not an identified ORF codec. `--width 15` uses the patent example D=15, k=5 and maximum prefix 12, with a 47-zero/one marker at payload bit zero. `--width 12` is a post-hoc exploratory D=12 choice with a 39-zero/one marker. The marker ends at the one; a capped escape is 12 zero bits followed by D value bits, with upper D-5 bits at least 12. Marker mismatch, invalid escape, incomplete terminal word and a user-selected `--max-words` limit are reported separately, with the stop bit and invalid escape value when present. This is a one-sided test of a single uninterrupted block: absence of an invalid escape does not establish the grammar, because random streams can also pass. An interior marker or adaptation could explain a failure of this restricted hypothesis. No interior marker, resynchronization, terminal fill, adaptive parameters or physical rows are inferred. `--tail-shuffle --seed 20261022` preserves the first five (D=12) or six (D=15) bytes and shuffles the entire remainder with a fresh RNG; the measured payload hash and mode are reported. This is a descriptive control, not a calibrated grammar null. `--sample PUBLIC_ID PUBLIC_NAME SHA256 PATH` checks a single local snapshot against its expected hash; establish the public identity and CC0 permission independently before use. Results are aggregate metadata only.

### `patent_adaptive_state_probe.py`

Synthetic-only perturbation control for #300, using the example threshold/run-state update in [US7715639B2](https://patents.google.com/patent/US7715639B2/en). Supplied conventions are k=5 startup, bit_length(0)=0, known line length and ordinary uncapped Rice serialization; no ORF side-bit placement, predictor, capped escape or physical rows are assumed. It compares each adaptive64, fixed5 and wrong-reset32 parse to its own unedited baseline, and separately compares generated real streams to the adaptive64 generator's unedited parse. Shuffled controls have no generator-truth reference. Wrong-reset and generating parsers have different transition laws, so finite state matches do not prove equivalent behavior. It reports mapped boundaries, decision-state matches (N/A for fixed5), comparable values strictly after the edit, incomplete tails and separate boundary-only and full-state finite-window suffix-stable recovery. For a complete matching span wholly in the unchanged post-edit region, identical bits and endpoints force the same Rice value: the first stop fixes q and the remaining span length fixes k. Zero value mismatches therefore check this structural invariant, not independent value or state recovery; zero comparable spans are vacuous. Both recovery metrics require bidirectional boundary agreement and the stated exposure; full-state recovery additionally requires every corresponding state to match (N/A for fixed5); it does not require matching values or establish permanent recovery. Under the supplied equal initial state at a common 64-word reset boundary, the 32- and 64-word laws use identical state transitions until the shorter reset: encoded words 1 through 32 therefore match for any common magnitude sequence. By induction, each pre-reset update is identical when the prior magnitude and state are identical. The internal phase differs after word 32; that phase is not itself an observed bitstream symbol. The reset period and transition law are fixed external context alongside the mutable state; an equal mutable tuple alone does not make different laws equivalent. For repeated magnitude 3, the next k values are 5 and 2 respectively and word 33 differs; other continuations need not reveal the mismatch immediately. This is a property of these synthetic conventions, not a general patent or ORF claim. A separate supplied-history example shows a limitation of full-state comparisons: starting at phase 0 versus after one value-16 word, a common suffix of value 16 has identical words and k/runs while its phase offset persists through resets. This is a whole-word history difference, not an outcome of the frozen single-bit edit trials. RNG seeds, distributions, edits and windows are frozen in the tool and #300 protocol. This is not a camera codec test or significance calculation. Run `python -I -B tools/patent_adaptive_state_probe.py --split discovery` or `--split validation` for separately selected aggregate JSON and `python -I -B tools/test_patent_adaptive_state_probe.py` for the synthetic fixtures.

### `two_stage_residual_probe.py`

Exercises the two-stage prediction-error filter and stateful inverse from
[US7715639B2](https://patents.google.com/patent/US7715639B2/en) for #298.
Formula 10 clears the error's low bit, Formula 11 updates the correction state,
Formula 13 retains the low bit, and Formulas 14/17/19 define the corrected error
and inverse. Synthetic fixtures verify signed integer round trips and show that
the same current `(E,L)` pair can represent different errors after different
histories. Finite scene trials compare one direct map that assumes zero previous
correction; an all-zero residual control is exactly reconstructed by that map.
These comparisons establish neither an asymptotic variance law nor ORF syntax,
side-stream placement, a camera filter or failure of every #31/#32 mapping.
The five-value signed example is a derived synthetic fixture, not a sequence
printed in the publication. Emits aggregate JSON only.

    python -I -B tools/two_stage_residual_probe.py --synthetic [--tokens N] [--scene SCENE]
    python -I -B tools/two_stage_residual_probe.py --self-test
    python -I -B tools/test_two_stage_residual_probe.py

# Synthetic periodic Rice phase orbits

`python -I -B tools/periodic_rice_orbit.py --phase discovery` enumerates every
six-bit template and start phase for literal stop-1 k=4 and k=5. Verification
repeats period six and adds periods five and seven. Each synthetic trajectory
contains the visited phases, quotient and word length, cycle entry, and cycle
length in words and bits. The input is an infinite repetition; all-zero
templates have no stop. These results do not establish any camera syntax.

**`v0_window_envelope_probe.py`** compares the original #310 32x24 limits with
separately regenerated limits on nested packed-16 V0 windows for #301 and V0
Gap G8. It uses all five #325 mappings and checks each of the three public
inputs against its embedded CC0 input hash. Discovery uses scales 1, 2 and 4.
Verification repeats them and adds scale 8. Output contains aggregate training
bound counts, measurements and classification of the toy construction labels.

    python -I -B tools/v0_window_envelope_probe.py --phase discovery --sample 1800 E1_FILE --sample 2151 E400_FILE --sample 5424 E10_FILE
    python -I -B tools/test_v0_window_envelope_probe.py

**`suffix_table_cross_body_probe.py`** holds the #155 learned table fixed across
named public bodies and reports its legacy score and four within-row shuffles.
It compares nominal-width token blocks with quantized first-component preview DC.
Verification repeats discovery and adds files 3801 and 5283.

    python -I -B tools/suffix_table_cross_body_probe.py --phase discovery --train TRAIN1995 --sample 1997 FILE1997 --sample 3800 FILE3800 --sample 6343 FILE6343
    python -I -B tools/test_suffix_table_cross_body_probe.py

**`suffix_table_highres_probe.py`** holds the #155 table fixed for named
normal and High Res inputs, reporting four token shuffles and all vertical
circular-shift scores on the nominal preview grid. Verification repeats the
discovery cohort and adds files 6346 and 3802.

    python -I -B tools/suffix_table_highres_probe.py --phase discovery --train TRAIN1995 --sample 3801 FILE3801 --sample 3800 FILE3800 --sample 6343 FILE6343 --sample 6344 FILE6344 --sample 3803 FILE3803
    python -I -B tools/test_suffix_table_highres_probe.py
**`stride_fixed_support_probe.py`** compares nested 150/300/600-fold extents
using a single full-prefix head/rest fit, synthetic realization and shuffle;
the original per-extent refit is separately labeled. This tests a specified
surrogate, not physical rows or a second period.

    python -I -B tools/stride_fixed_support_probe.py --phase discovery --sample 7262 FILE7262
    python -I -B tools/test_stride_fixed_support_probe.py
**`suffix_profile_probe.py`** decomposes the fixed #155 table score into
column-profile and vertically varying residual components for named inputs.
It checks energy identities to 1e-12 relative and curve-mean and covariance
identities to 1e-12 absolute. A zero residual variance is undefined; no
weak-variance cutoff is used. Shuffled profiles are independently recomputed.

    python -I -B tools/suffix_profile_probe.py --phase discovery --train TRAIN1995 --sample 3801 FILE3801 --sample 3803 FILE3803 --sample 6344 FILE6344
    python -I -B tools/test_suffix_profile_probe.py

**`suffix_cross_preview_probe.py`** reports an ordered matrix of fixed-table
residual predictions against same-geometry previews; rows are source files and
columns are targets. Four source shuffles are reused across every target. The
criterion is descriptive and does not establish physical registration.

    python -I -B tools/suffix_cross_preview_probe.py --phase discovery --train TRAIN1995 --sample 3800 FILE3800 --sample 3804 FILE3804
    python -I -B tools/test_suffix_cross_preview_probe.py

**`patent_tag_inventory.py`** inventories direct TIFF BYTE entries for one
illustrative 8x8 full-image packaging in JP4493551B2 figures 9, 20 and 21. The
scope is IFD0, next IFDs, SubIFDs, and standard Exif, GPS and Interoperability
links. Private nested structures such as MakerNotes are outside scope. The
output distinguishes candidates by structure from unresolved coverage.

    python -I -B tools/patent_tag_inventory.py --phase discovery --sample 1993 FILE_1993 --sample 1994 FILE_1994
    python -I -B tools/test_patent_tag_inventory.py

Verification repeats those files and appends `--sample 1997 FILE_1997` and
`--sample 7265 FILE_7265` with `--phase verification`. Each snapshot must match
its fixed public hash and geometry. No value bytes or local paths are printed.

**`preview_ifd_extent_probe.py`** compares the unchanged `jpeg_dc.find_preview`
selection with scalar TIFF tags 513/514 in IFD0, next IFDs and SubIFDs. It
reports declared offsets and lengths, marker-boundary checks and unknowns;
private MakerNotes and JPEG-nested IFDs are outside scope. The marker check
does not decode entropy or establish complete JPEG/TIFF conformance.
An `other_declared_jpeg_only` result includes bounded declarations whose marker
walk finds EOI even if their declared lengths include trailing bytes; each
declaration reports its own marker status.

    python -I -B tools/preview_ifd_extent_probe.py --phase discovery --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802
    python -I -B tools/test_preview_ifd_extent_probe.py

Verification repeats these and appends `--sample 1996 FILE1996 --sample 3804 FILE3804`.
All files are fixed public CC0 identities checked by hash; establish retained
licence and manifest provenance separately. No image or JPEG bytes are printed.

**`preview_scalar_correspondence.py`** compares selected JPEG lengths and
starts with scalar LONG values in IFD0 and two bounded sample-derived MakerNote
paths. Shared length-matching tag identifiers are candidates, not established
declarations. Each path can be unknown; no unrelated tag values are printed.
Verification requires a saved discovery JSON via `--frozen`. It compares the
original rows and candidate set before opening the extension files and evaluates
the frozen candidates on those additions. The selector tie check makes one local
in-memory copy of the input.
The declared MakerNote envelope may contain the selected JPEG; signature search
excludes that JPEG interval and inspected directory spans must be outside it.
The reported envelope relation describes extents only, not tag semantics.

    python -I -B tools/preview_scalar_correspondence.py --phase discovery --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802
    python -I -B tools/test_preview_scalar_correspondence.py

For verification, use `--phase verification --frozen DISCOVERY_JSON` and append
`--sample 1998 FILE1998 --sample 3801 FILE3801` to the same sample list.

**`preview_external_boundary.py`** derives the fixed MakerNote scalar interval
and compares it with independently declared TIFF 513/514 extents and selected
raw-strip boundaries. The graph walk is capped at 128 IFDs and each strip table
at 65536 elements. Missing declarations, aliases, conflicts and unknowns are
reported separately. Strip boundary comparisons are context, not proof of a
preview declaration. No scanner or JPEG marker/entropy parsing is used.

    python -I -B tools/preview_external_boundary.py --phase discovery --sample 792 FILE792 --sample 1432 FILE1432 --sample 1759 FILE1759
    python -I -B tools/test_preview_external_boundary.py

Verification uses `--phase verification --frozen DISCOVERY_JSON` and appends
`--sample 2431 FILE2431`. Local paths and image bytes are not reported.

**`preview_relative_locator.py`** searches only the observed 0x2020 directory
for scalar LONG values equal to the scanner-selected preview start relative to
the declared MakerNote value start. Absolute-start matches are a separate
control; tag 0x0102 is the fixed length candidate from #912. Derived extents
are checked against the envelope and marker structure before comparison with
the scanner. Matches do not establish tag semantics or physical registration.
Verification requires saved discovery JSON and freezes its candidates before
opening the predeclared OM-5 and OM-1 extensions.

    python -I -B tools/preview_relative_locator.py --phase discovery --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802
    python -I -B tools/test_preview_relative_locator.py

For verification, supply `--phase verification --frozen DISCOVERY_JSON` and
append `--sample 6343 FILE6343 --sample 5283 FILE5283` to that sample list.

**`preview_metadata_locator.py`** applies the fixed leading-header MakerNote
locator before invoking the separately reported JPEG scanner. Only the bounded
0x2020/0x0101/0x0102 path is tested, without signature search or alternate
offset bases. Unknown layouts stay unknown; matching extents do not establish
tag semantics or preview-to-raw registration. Verification compares the four
saved original records before reading its two additional public inputs.

    python -I -B tools/preview_metadata_locator.py --phase discovery --sample 1994 FILE1994 --sample 1995 FILE1995 --sample 3800 FILE3800 --sample 3802 FILE3802
    python -I -B tools/test_preview_metadata_locator.py

Verification uses `--phase verification --frozen DISCOVERY_JSON` and appends
`--sample 1051 FILE1051 --sample 3588 FILE3588`.

**`preview_locator_cohort.py`** applies the unchanged metadata-first locator to
the fixed 104-file #438 public CC0 roster. Discovery excludes seven predeclared
TG/XZ files; verification repeats its 97 records before reading those seven.
The caller supplies previously verified CC0 inventory and local corpus paths;
each available file is read once and checked against its public hash. Missing
or unsupported files remain unknown. Counts retain candidate and scanner status
separately; a valid candidate with an unknown scanner is not a mismatch.
Retained standard `pixls_samples.py check --json` records need only ID, public
name, hash and licence; when `local_name` is absent the downloader's filename
sanitization is used. An explicitly supplied `local_name` is also validated.
Already verified content needs no repeat catalogue check.

    python -I -B tools/preview_locator_cohort.py --phase discovery --inventory RECORDS_JSON --corpus CORPUS_DIR --manifest samples/manifest.csv --roster findings/container/2026-10-27--radialmonster--capture-metadata-104-cohort.md
    python -I -B tools/test_preview_locator_cohort.py

Verification adds `--phase verification --frozen DISCOVERY_JSON` in place of
the discovery phase. No local paths or image bytes are printed.

### Literal MakerNote/prefix cross-check

`makernote_prefix_audit.py` independently checks lead #949's literal metadata
and initial payload zeros. It follows only declared TIFF/Exif directories and
leading OLYMPUS or OM SYSTEM MakerNotes. Numeric values retain TIFF type/count;
unsupported layouts stay unknown, distinct from a missing tag. The reader
first copies the declared MakerNote envelope, which must not overlap raw
strips, then excludes the identified scalar preview interval from subsequent
scoped metadata field parsing. This does not infer tag meanings, codec
parameters, image rows or a patent implementation.
The retained public CC0 roster is `samples/makernote-prefix-949-records.json`;
`original` distinguishes the 41 lead inputs from seven predeclared extensions.
Every supplied file is checked against its full retained SHA-256.

    python -I -B tools/makernote_prefix_audit.py --records samples/makernote-prefix-949-records.json --sample 7264 FILE7264 --sample 7798 FILE7798
    python -I -B tools/test_makernote_prefix_audit.py

### Six-field group versus literal border metadata

`row_group_border_inventory.py` supports the remaining #951 comparison with
IP 0x0612. It reuses #950's first-400-row pattern/longest-chain selection and
nominal-width candidate columns, and inventories literal IP 0x0611..0x0615
with the bounded MakerNote reader. Compare scalar 0x0612 directly, retaining
unaligned heads, absent/vector/unsupported fields and all mismatches. No
coordinate convention, physical border or tag meaning is inferred; no offset
or scale is fitted. The reader's optional requested-path argument leaves the
original #949 default unchanged.

    python -I -B tools/row_group_border_inventory.py --records samples/om3-flat-338-provenance.json --sample PA200010.ORF FILE
    python -I -B tools/test_row_group_border_inventory.py

### Fixed capped-prefix count scope

`capped_prefix_counts.py` supports #951 verification with a separate bounded
candidate-word count. It reads the independently located declared strips and
checks public CC0 input hashes against retained records. It reports #950's
24-bit-remaining guard separately from the count of all complete candidate
words, plus non-six-bit words, escapes, escape values below 384, a length
histogram and the residual bit count. The grammar is fixed: q<12 plus five
suffix bits, otherwise 12 zeros and 12 arbitrary raw bits. These counts do
not establish the camera's grammar or physical rows. Generated controls show
that a six-field group in otherwise six-bit data makes both proposed readings
land exactly at the assumed pitch without any camera input.

    python -I -B tools/capped_prefix_counts.py --controls
    python -I -B tools/capped_prefix_counts.py --records samples/om3-flat-338-provenance.json --sample PA200012.ORF FILE
    python -I -B tools/capped_prefix_counts.py --records samples/e-m5-mk-ii-dark-338-provenance.json --sample P1010017.ORF FILE
    python -I -B tools/test_capped_prefix_counts.py

### Legacy MakerNote top-directory inventory

`legacy_maker_directory.py` supports #949's two older V0 inputs. It accepts
only leading `OLYMP` plus NUL/version 1 or 2 headers and reads the complete
bounded directory at relative byte 8 in the outer TIFF order. It reports
numeric tag IDs/type/count, directory extent, next pointer and whether top
entries 0x2040/0x2050 exist. It does not scan for signatures, traverse other
numeric paths, parse metadata value blocks or infer global tag absence.
Unknown headers remain unknown. Public identities are full-hash gated.

    python -I -B tools/legacy_maker_directory.py --records RETAINED_CC0_JSON --sample 1800 FILE1800 --sample 1799 FILE1799
    python -I -B tools/test_legacy_maker_directory.py

### V0 declared geometry inventory

`v0_declared_geometry.py` inventories literal TIFF and DNG-shaped geometry
fields on the 17 public V0 conformance inputs. The fixed discovery phase uses
14 files. Verification repeats those rows before opening reserved 2431, 2856
and 5424. The inventory records explicit tag values and their structural
status. ORF crop geometry and the relation to the camera preview remain open.
The numeric-ID-ordered UTF-8 LF roster `id|name|sha256|packing|width|height`
has SHA-256 `27bba849e69a0a73502448cdbbe550a2432c56cb80ee7792a4027703b25e0484`.
Pass `--sample ID PATH` in this discovery order: 1800, 8609, 2151, 1799,
3438, 1432, 2878, 792, 780, 3624, 5491, 2420, 2977 and 3540. Verification
appends 2431, 2856 and 5424 and takes `--frozen DISCOVERY_JSON`. The DNG
field types and ordering are documented on pages 28, 29 and 42. [Adobe DNG
1.6 specification](https://paulbourke.net/dataformats/dng/dng_spec_1_6_0_0.pdf)

    python -I -B tools/test_v0_declared_geometry.py

**`makernote_codec_tags.py`** prints, by hex ID only, MakerNote 0x2040 tags
0x0611, 0x0620, 0x0640..0x0649 and 0x0650..0x0654, plus 0x2050 tag 0x1800,
beside each payload's
dimensions and leading zero-bit count, one JSON line per input with its
SHA-256. The payload is the declared strip sequence read by
`strip_start_audit.independent_strips` (separated strips joined in table order,
no gap bytes; tied, overlapping or mismatched strip tables rejected). The
MakerNote is read through `orf_active_area.olympus_top`: a leading `OM SYSTEM`
(12 bytes) or `OLYMPUS` (8 bytes) header decides the layout, so an `OLYMPUS`
sequence inside an OM SYSTEM note is never used; only without a leading header
is the first embedded `OLYMPUS` header used, as before (`OLYMPUS embedded`).
Unsupported and absent stay distinct: `makernote` is the layout or
`none`/`unsupported`; each directory is `ok`, `absent` or `unsupported` (entry
present but not an IFD pointer), or `unknown` (directory unreadable); a tag is
null only when its directory was
read and the tag is not in it. It is `"unknown"` when its directory was not
read, or when the tag is present but its value is unsupported (not SHORT x 1..8,
LONG x 1 or IFD x 1) or its bytes lie outside the MakerNote. Equal values do
not establish tag meaning, a codec parameter or a cause.

    python -I -B tools/makernote_codec_tags.py FILE [FILE ...]
    python -I -B tools/test_makernote_codec_tags.py

**`value_field_independent_audit.py`** independently checks the fixed #961
candidate-word statistics. It reads a hash-verified snapshot and the declared
strip sequence, starts after the first one bit, and retains the historical
24-bit guard. Rows 20–599 (or 20 through `--rows N` minus one) and columns
20–W-21 are nominal token coordinates, not physical rows. It reports the full
histogram, moments, exact histograms for each checkerboard class and lag pair
denominators. The class histograms distinguish an exact constant from a
nonconstant field with the same mean, as needed for #961's clipped-white test.
`--null` uses the n+W+1 partner. Missing input, short
parses and zero-variance results are unknown. Compare means, class means and
correlations at the issue's three decimal places and SD and skew at two.
No candidate value is asserted to be a sensor value.

    python -I -B tools/value_field_independent_audit.py --sample PUBLIC_NAME SHA256 FILE
    python -I -B tools/value_field_independent_audit.py --null --sample PUBLIC_NAME SHA256 FILE
    python -I -B tools/value_field_independent_audit.py --rows 1200 --sample PUBLIC_NAME SHA256 FILE
    python -I -B tools/test_value_field_independent_audit.py

**`value_field_q_accounting.py`** accounts for the fixed #961 candidate-word
field by partner q=0 versus q=1..11. It retains the historical first-one start,
24-bit guard and omission of pairs containing a q>=12 escape. The `original`
window uses nominal rows 20..599 and `later` uses 620..1199, both with columns
20..W-21. The output includes exact 32-bin histograms, six additive term sums,
current/partner q cross-counts, and pooled rational moments. The pooled third
central moment is split into within-stratum, variance-offset interaction and
cubic mean-offset terms. Empty strata and zero-variance skew are explicit.
The symmetric 800-minus-200 mean decomposition reports within-stratum
and composition terms, or unknown if a stratum is empty. Each input is hash
checked and all selected files must succeed before a pooled comparison. Group
labels and nominal coordinates are accounting choices, not physical ISO causes,
physical rows or a predictor. Freeze the file list before measurement.

    python -I -B tools/value_field_q_accounting.py --window original --sample 200 PUBLIC_NAME SHA256 FILE --sample 800 PUBLIC_NAME SHA256 FILE
    python -I -B tools/test_value_field_q_accounting.py

**`fixed_motif_edge_transfer.py`** applies #1027's unchanged fixed-lattice
analysis to explicitly declared windows and hash-gated public inputs. Phase
is supplied in advance; no fitting or missing-anchor bridging is performed.
No available edge means no grammar comparison. Wider/new-file checks do not
establish physical rows or distinguish escapes in minimum-length interiors.

    python -I -B tools/fixed_motif_edge_transfer.py --first 400 --count 800 --sample PUBLIC_NAME SHA256 PHASE FILE

**`motif_interior_probe.py`** selects all complete six-field `100xxxxx` motifs
in the fixed first 400 assumed pitches and retains only mutually unique edges.
For their interiors it compares literal and capped k=4/5 candidate parses,
including exact endpoint, target count, overrun reasons, escapes and paired
four-grammar success masks. A zero-edge result is sparse, not a rejection.
These are candidate indices and do not establish physical rows or a codec.
The discovery CLI accepts the three hash-pinned #339 public OM-3 inputs.
The optional `--cohort om3-repeat` accepts PA200011 and PA200015, and
`--cohort em5-repeat` accepts P1010009/11/13/17/18/19. The retained CC0
provenance records pin each full filename and hash.

    python -I -B tools/motif_interior_probe.py --sample PA210010.ORF FILE --sample PA200010.ORF FILE --sample PA200012.ORF FILE
    python -I -B tools/test_motif_interior_probe.py

**`legacy_block_shape.py`** tests file-absolute and MakerNote-relative extent
bases for the two declared type-7 legacy blocks. Only a uniquely bounded common
base is tested for a nonempty TIFF-shaped directory at block byte zero, with
block-relative value offsets. Shape match is not tag semantics or a codec.
Discovery accepts 1800, 2878, 1799 and 780. `--cohort reserved` permits 3540.
Hashes are pinned and unsupported, ambiguous and absent scopes remain distinct.

    python -I -B tools/legacy_block_shape.py --sample 1800 FILE --sample 2878 FILE --sample 1799 FILE --sample 780 FILE
    python -I -B tools/test_legacy_block_shape.py

**`stride_head_sensitivity.py`** compares the fixed heads 8, 16, 32, 64 and
128 on the nine historical #144 public samples. One q-capped-at-40 candidate
parse supplies the original 300-row W..W+1200 stride scan and fixed scores at
candidate rows 1000..1299. Each head's prefix winner and the head-32 winner
are evaluated later without a new search. Prefix ties use the original tuple
ordering and exact z ties are listed. Nonfinite prefix scores, incomplete
bands and zero-variance later scores have explicit statuses. Z scores and
selection margins are descriptive, not calibrated significance or evidence of
physical row boundaries. Hashes are checked before parsing.

    python -I -B tools/stride_head_sensitivity.py --sample ID PUBLIC_NAME SHA256 FILE
    python -I -B tools/test_stride_head_sensitivity.py

### Legacy exterior declaration audit

`legacy_exterior_declarations.py --sample 1800 PATH --sample 2878 PATH` checks
only the two frozen exterior intervals from #982. It checks each complete input
against the retained public SHA-256, then follows bounded IFD0, next, SubIFD and
standard Exif links. It reports intersecting directory, typed out-of-line value,
JPEG interchange and strip declarations and the union of their intersections.
The MakerNote value itself is excluded. It does not interpret the target bytes,
follow private directories, or establish ownership of an otherwise undeclared
interval. An inaccessible or malformed branch makes coverage unknown while
preserving earlier intersections. The limits are 128 directories and 65,536
values per consulted pointer array. Output contains no local paths or image data.

For the separately frozen E-500 3540 extension, use
`python -I -B tools/legacy_exterior_declarations.py --extension --sample 3540 PATH`.
The fixed exterior is [3982,4018), from #993. The extension flag permits only
3540; the default remains the original 1800 and 2878 cohort.

### White-file all-edge motif comparison

`python -I -B tools/white_motif_all_edges.py --sample PATH` uses only the pinned
PA210010 white file and requires the historical 791 motifs and 1,568 directed
edges before parsing. `--repeat` selects the adjacent disjoint 400-pitch window,
without a discovery-count expectation. Each grammar scores every edge between
literal motifs. Degree and gap strata report edge counts by paired success mask;
source all/some/none counts include only motifs with at least one outgoing edge.
Edges share motifs and do not establish independent physical rows or a codec.

### Literal zero-run support for fixed motif edges

`python -I -B tools/motif_escape_support.py --sample PATH` uses the pinned
public E-M1 Mark II 1993 file. The same literal all-edge selector is applied
before either candidate grammar, and only intervals enclosing a raw run of at
least 12 zero bits and both flanking ones are tested. Support, paired endpoints
and required word-count successes, overrun reasons and completed escapes are
aggregates. A raw run is not an escape and sparse support does not adjudicate
the grammar. `--repeat` accepts only the separately pinned 1997 file.

For the fixed E-M5 Mark II support comparison, `--em5 --sample FILE0019`
uses [40+620P,40+1200P), P=6W+12 at W=4640. `--em5 --repeat --sample
FILE0017` selects the separately reserved public file. The cap-only success
count requires a completed capped escape at a supported run on the same edge.
The `escape_support` status alone only means a capped escape completed on a
run-bearing edge, even if it did not coincide with any qualifying run.
Neither the nominal interval nor the literal motif establishes physical rows.

For independent #1007 extension, `--em5 --em5-file P1010018.ORF --sample
FILE0018` applies the identical window, selection and scoring to a third
hash-pinned public ISO-800 capture. The explicit identity option also accepts
P1010017/P1010019; it requires `--em5` and cannot be combined with `--repeat`.
Existing default discovery and repeat invocations are unchanged.

### Candidate-field partner permutation accounting

`value_field_partner_null.py --sample NAME PATH` accepts each of the six fixed
OM-3 dark files in frozen order. `--cohort repeat` selects the six separately
reserved E-M5 Mark II darks. The fixed original token band is unchanged from
#972. Exact row-by-partner-q permutation expectations preserve both current-sign
and partner-value marginals. The reported pairing remainder is the observed
partner contribution minus that expectation. Results are descriptive, not
physical predictions. Run the generated controls with
`python -I -B tools/test_value_field_partner_null.py`.

### Candidate residual free-seed range test

`value_field_predictor_range.py --sample NAME PATH` repeated for the six frozen
OM-3 darks tests exact unwrapped H lag-2 and V lag-2W chain spans in the fixed
#972 candidate rectangle. `--cohort repeat` selects the separately reserved
E-M5 II files. Two fixed row-and-parity shuffles preserve omissions. Passing
this range necessity does not establish a physical predictor or coordinates.

### Candidate-field order-sensitive H bridge

`value_field_order_bridge.py --sample NAME PATH` takes the six fixed OM-3 darks
in frozen order. `--cohort repeat` selects the reserved E-M5 II cohort. It pools
centered H bridges at nominal row-plus-two, matching the same column parity.
Two fixed shuffles preserve full blocks of 32 residuals and the terminal tail.
Run `python -I -B tools/test_value_field_order_bridge.py` for generated controls.
These candidate coordinates and null comparisons do not establish a predictor.

### Literal fixed-pitch motif lattice

`literal_motif_lattice.py --sample NAME PATH` takes the fixed white and dark
OM-3 discovery files in order; `--cohort repeat` selects the reserved two darks.
All complete literal motifs are counted in two fixed windows. Pitch and phase
are tested as exact bit-position lattices, without parsing candidate tokens.
The best first-window pair is carried into the next window without refitting.
Run `python -I -B tools/test_literal_motif_lattice.py` for the generated controls.
A missing lattice does not rule out variable-length rows or another marker.

### Fixed motif edge bit budget

`fixed_motif_edge_budget.py --sample NAME PATH` takes the frozen white/dark
OM-3 discovery files. `--cohort repeat` selects the separately reserved dark.
Only adjacent present motifs at frozen phases are scored. A missing motif is
not bridged. The stride-six stop-bit check audits k5 exact-count equality
without establishing a codec. Run `python -I -B tools/test_fixed_motif_edge_budget.py`
for generated controls.

### Fixed motif phase continuity

`fixed_motif_phase_continuity.py --sample NAME PATH` takes the fixed white and
dark OM-3 discovery inputs. `--cohort repeat` selects the reserved dark. It
gates the prior two windows before checking farther nominal positions, reports
literal motif coverage and terminal fit, and does not parse candidate words.
Discovery order is `--sample PA210010.ORF PATH --sample PA200010.ORF PATH`.
The fixed identity and phase pins are in `tools/fixed_motif_edge_budget.py`.
Run generated checks with `python -I -B tools/test_fixed_motif_phase_continuity.py`.

### Alternate literal motif phase

`alternate_motif_phase.py --sample PA200010.ORF PATH --sample PA210010.ORF PATH`
uses the frozen dark/white order. `--cohort repeat --sample PA200011.ORF PATH`
uses the reserved file. A fit-window phase is held fixed for both score windows;
all six fields must fit the declared strip, including across a tile boundary.
Run generated checks with `python -I -B tools/test_alternate_motif_phase.py`.

### Candidate byte-phase tables

`candidate_byte_phase.py --sample 1993 PATH --sample 1997 PATH` computes the
fixed continuous candidate-token start phases and deterministic rotations.
`--cohort repeat --sample 1998 PATH` selects the reserved file. The test does
not establish physical byte alignment or escape syntax.
Run generated checks with `python -I -B tools/test_candidate_byte_phase.py`.

### Common-support donor signs

`common_support_donor.py --sample 1993 PATH --sample 5283 PATH` compares fixed
candidate b2 donor lags on a common target mask. `--cohort repeat --sample 6343
PATH` selects the reserved file. The nominal parity and signs are not physical
rows, CFA interpretation or a predictor.

### Row-frame probe

**`row_frame_probe.py`** selects candidate row starts from the six-field
pattern alone, with no word parse, and tests two readings from each selected
start: plain k=5, and six k=7 words then k=5. The payload is the declared strip
sequence read by `strip_start_audit.independent_strips` (separated strips joined
in table order; tied, overlapping or mismatched tables reported as unknown).

Selected positions: every match of `(?:100[01]{5}){6}` (six 8-bit fields
`100xxxxx`) from the end of the literal leading-zeros marker to
marker + `--rows` x pitch bits, pitch = 6W+12 (assumed), tolerance = max(64,
pitch // 100) (313 bits at W = 5220). Selection is greedy, one pass in bit
order: a match closer than the tolerance to the last kept match of the current
run is skipped, a match pitch +/- tolerance after it extends the run, and any
other match starts a new run. The run with the most matches is kept (the first
on a tie). This is not a longest-chain search: matches [0, 936, 1000, 2064] at
pitch 1000 and tolerance 64 keep [0, 936], although [0, 1000, 2064] also chains
within tolerance. `pitch` and `tolerance` are printed. `selected_starts` and `selected_intervals` count that
chain; `intervals_exact_k5` / `intervals_exact_head` count intervals whose W
words, parsed from one selected start, end exactly on the next. This agreement
is measured only at the selected positions: it is not a measured row pitch and
does not show physical row starts. If both readings agree on an interval,
that result does not choose between them. The group values report a candidate
k=5 reading shifted six bits from the k=7 reading, where complete group
words with prefix 001 are available. `group_bit` and `group_col` report the
bit offsets and word columns of selected starts on candidate word boundaries
through the final selected start, using W-word blocks from the marker.

Word ends are bounded by the payload (`capped_prefix_counts.word_end`): an
incomplete word ends a parse and is never counted. Whole-payload counts:
`guard24_k5_minus_wh` is the historical loop that starts a word only while 24
bits remain (the number earlier reported as the whole-payload count);
`complete_k5_minus_wh` counts every complete word, with `residual_bits` left
over, as in #955. An empty or all-zero payload prints `status=no_marker`.
Nothing here establishes a codec, an escape meaning, physical alignment or a
decode.

    python -I -B tools/row_frame_probe.py [--rows N] FILE [FILE ...]
    python -I -B tools/test_row_frame_probe.py

### Wide motif alignment

**`motif_wide_alignment.py`** extends #1051's search to every candidate word
column and every bit position. It separates early aligned, later aligned and
off-word literal motif starts, before/after an explicitly supplied block cut.
The fixed 64-KiB byte-shuffle control preserves startup and local byte counts.
Region denominators use complete candidate blocks only; neither literal
matches nor a single descriptive control establish framing or a codec.

    python -I -B tools/motif_wide_alignment.py --sample PUBLIC_NAME SHA256 CUT FILE
    python -I -B tools/test_motif_wide_alignment.py

### Motif block walk

**`motif_block_walk.py`** parses W*H candidate words of the #951 grammar from
`start_bit`, the bit after the literal marker's 1 (capped k=5, 24-bit escapes,
word ends bounded by the payload end), in blocks of W words. In each block it
records the length and the first word start below `--max-col` (default 24, never
past the block's W words) where the six fields `100xxxxx` of #950/#1031 begin;
only word starts are checked and only the first match is kept. A block is a
fixed count of candidate words, not a physical row. It prints block lengths
against 6W+12 (extending #1031's fixed 31332-bit pitch at W = 5220 to any W; a
comparison value only), the motif-column histogram (`none` = no match at those
word starts, `outside` = fewer than 48 payload bits left), maximal column runs
of at least `--min-run` blocks, and the bits left after W*H words. `body_blocks`
counts the complete blocks from block 2, which the histograms, runs and
`first_block_off_reference` (null when all are 6W+12) cover. Status is `ok`,
`no_marker` (empty or all-zero payload), `incomplete` (complete blocks reported)
or `unknown` (unsupported container or file over 128 MiB; the reason is the
reader's message, an exception class name, or `file_over_128_MiB`; the run
continues). `--per-block` adds one record per block: block, start bit, bits,
motif column, motif bit.

    python -I -B tools/motif_block_walk.py [--max-col N] [--min-run N] [--per-block] FILE [FILE ...]
    python -I -B tools/test_motif_block_walk.py

**`high_res_bit_depth_audit.py`** compares labelled 12/14-bit High Res ORFs
and their ORI companions for the controlled-capture question in #949. It
cross-checks supported MakerNote fields with two original readers, compares
the entire declared payload with a second TIFF extraction, and reports
payload sizes, literal leading zeros, stored/active dimensions and exposure
metadata. Input labels are printed; paths, hashes, times, serials and GPS are
not. A pair's context equality covers the reported fields only; focus,
lighting, motion and processing still require capture records. ORI companions
are separate captures, not identical sensor-array ground truth. These checks
do not establish a codec, physical sample boundary or universal tag semantics.
File release/CC0 permission and variant classification remain separate.
`--records` checks each full input SHA-256 against retained, caller-verified
public CC0 provenance before measurement; matching is by hash, not local name.

    python -I -B tools/high_res_bit_depth_audit.py --pair pair1 LOW_ORF HIGH_ORF LOW_ORI HIGH_ORI
    python -I -B tools/high_res_bit_depth_audit.py --records PROVENANCE_JSON --pair pair1 LOW_ORF HIGH_ORF LOW_ORI HIGH_ORI
    python -I -B tools/test_high_res_bit_depth_audit.py

**`bit64_count_audit.py`** reproduces #1130's frozen bit-64 capped-k5
count through the declared strip end. It separates the endpoint at W*H words
from total complete words, mixed terminal bits and the bit-40 comparator.
It requires the literal startup and exact retained public CC0 hash. Four
generated tests cover every truncation, arbitrary capped values, mixed tails,
wrong target counts and startup rejection. Candidate coverage does not identify
physical samples, a non-emitting startup word or a padding convention.

    python -I -B tools/bit64_count_audit.py samples/om-system-pen-om-3-om-5-mark-ii-zenodo-provenance.json --sample PB040038.ORF FILE
    python -I -B tools/test_bit64_count_audit.py

**`level_tag_relation.py`** reproduces #1118's literal stored-order
ImageProcessing 0x0600/0x0606 comparison on hash-verified public CC0 inputs.
It prints both SHORT/count-four arrays, floor-match counts and remainders.
It does not infer CFA registration, physical units or reconstructed black levels.
Two generated controls distinguish floor division from exact scaling/rounding
and show that a wrong component permutation can fail.

    python -I -B tools/level_tag_relation.py samples/om3-flat-338-provenance.json --sample PA200010.ORF FILE
    python -I -B tools/test_level_tag_relation.py

### Nominal predictor grid and donor mean transfer

**`nominal_predictor_grid_probe.py`** compares fixed candidate predictor rules
on motif-chain coordinates. Differences in drift across averaging rules can
be measured without deciding the physical row positions. For each drift
band the tool skips the first eight columns. It skips the first eight rows
before selecting four at the top, then selects the last four rows.

**`nominal_grid_bias_transfer.py`** fits the residual mean from the first
complete aligned 64-row block of a separate hash-verified CC0 donor. It
compares no subtraction, one donor mean, and two donor ordinal-parity means
under the fixed unrounded predictor on the same 32- and 64-row recipient
blocks from chain nodes 64 through 255. The output lists donor counts and
recipient support and reports aggregate drift and lag-2 statistics.
`--rotate-row-order` also scores a fixed cyclic rotation by half the block
depth. The alternate order keeps row parity, all site values, the donor fit,
and the same complete blocks.

    python -I -B tools/nominal_grid_bias_transfer.py samples/om3-flat-338-provenance.json --pair PA200013.ORF DONOR_FILE PA200012.ORF RECIPIENT_FILE
    python -I -B tools/test_nominal_grid_bias_transfer.py

**`motif_closure_failure_recurrence.py`** compares counts of exact closure,
one remaining bit after the expected ordinary final word, and other
closure failures across four public CC0 captures. It uses the same nominal
motif anchors and bounded words as the ordinal repeat and width repair tools.
Every pairwise or two-of-three comparison requires the donor to be
eligible at every fixed even offset. Reports use aggregate tile counts.
`--sensitivity-controls` compares the first and last complete motifs on
common eligible tiles and repeats the first-motif counts after excluding
intervals with more than 5,100 viable single-word k6 repairs.

    python -I -B tools/motif_closure_failure_recurrence.py samples/om3-flat-338-provenance.json --sample PA200012.ORF FILE12 --sample PA200013.ORF FILE13 --sample PA200014.ORF FILE14 --sample PA200015.ORF FILE15
    python -I -B tools/test_motif_closure_failure_recurrence.py

**`motif_overlap_boundary_audit.py`** compares the earliest and displaced
literal motifs in each fixed nominal tile with an uninterrupted bounded
capped-k5 walk from the 39-zero or 47-zero marker. It reports complete query support,
candidate-boundary hits and the histogram of later displacements. Positions
beyond an incomplete final word are reported separately through the
reached counts. The tool requires retained public CC0 hashes.
Use `--manifest samples/manifest.csv` in place of the provenance JSON to
select verified raw.pixls.us samples by numeric ID. The manifest form also
checks the stored geometry and reports the public filename and marker class.
Use `--compare-widths` to score the same queries under fixed k4 and k6
walks with the literal startup and 24-bit cap held constant.
Use `--audit-gaps` to report the bracketing k5 boundaries for missed
earliest motifs and count adjacent intervals of exactly one stored width
after projecting to the nearest candidate boundary, with earlier ties.
The opposite-bracket control changes one missed endpoint to its other
adjacent boundary, changing the source when both endpoints miss.
The same report separately counts exact-width intervals when choosing the
first literal motif actually on the walk in each tile, without projection.
For nearest projection it also reports the ordinal-step range and the
counts at stored width minus one, stored width, and stored width plus one.

    python -I -B tools/motif_overlap_boundary_audit.py samples/om3-flat-338-provenance.json --sample PA200012.ORF FILE
    python -I -B tools/motif_overlap_boundary_audit.py --manifest samples/manifest.csv --sample 7267 FILE
    python -I -B tools/test_motif_overlap_boundary_audit.py

**`horizontal_predictor_control.py`** applies fixed clamp or wrap controls
to the #961 adjacent-suffix field on complete ordinary nominal interiors.
It compares both residual polarities and row-reset seeds of zero and the
floored medians of the literal 0x0606 and 0x0600 arrays. Code occupancies
and means are reported by horizontal parity and by later checkerboard
class. These are conditional candidate states.
With `--predictor median-gradient`, the same complete candidate interior
uses left, upper and upper-left states two indices away with fixed seed
boundaries and reports later checkerboard 5th, 50th and 95th percentiles.
The default remains horizontal left prediction. `--stop-row` extends the
nominal band while keeping the starting row and columns fixed.

    python -I -B tools/horizontal_predictor_control.py samples/om3-flat-338-provenance.json --sample PA210010.ORF FILE
    python -I -B tools/test_horizontal_predictor_control.py

**`preview_value_gate.py`** tests whether numeric correlation with the
embedded preview can reject a wrong raw value recovery, using V0 files whose
values the reference decoder knows. It scores per preview DC cell means
(ranked, row-centred), picks one crop margin on development files and
compares deliberately wrong decodes on held-out files under the rule recorded
on #301. It prints aggregate correlations and writes no files.

    python -I -B tools/preview_value_gate.py FILE [FILE ...]
    python -I -B tools/test_preview_value_gate.py

**`range_gate_power.py`** measures how much a 12-bit range constraint rejects,
using V0 files whose values the reference decoder knows: residuals from a known
predictor are rebuilt by a wrong predictor or with a damaged residual stream,
and a window is rejected if any value leaves 0..4095 (plan recorded on #301).
It prints aggregates and writes no files.

    python -I -B tools/range_gate_power.py FILE [FILE ...]
    python -I -B tools/test_range_gate_power.py

**`motif_head_choice_contract.py`** tests exact whole-strip count reachability
over every ordinary/literal choice at a reached six-octet motif. It retains
count-set holes, checks every 0–7-bit fill endpoint, and also minimizes ordinary
body outputs while assigning zero outputs to selected heads. A surviving count
is an existential candidate, not an independently justified selector or codec.
Resource exhaustion is reported as inconclusive. The frozen public panel,
synthetic controls and scope are in `stats/motif-head-all-choices.md`.

    python -I -B tools/motif_head_choice_contract.py PROVENANCE --sample NAME FILE
    python -I -B tools/test_motif_head_choice_contract.py

**`cfa_order_probe.py`** checks decoded column parity on V0 files against the
declared Exif CFAPattern (0xa302): the two green sites of a cell share the
diagonal with the smaller mean difference, and swapping the pixels of a packed
unit moves it to the other diagonal (specs/V0.md G4; plan recorded on #75). It
prints aggregates and writes no files.

    python -I -B tools/cfa_order_probe.py FILE [FILE ...]
    python -I -B tools/test_cfa_order_probe.py

**`level_probe.py`** reports, per 2x2 cell position of decoded V0 files, the
largest 12-bit value, whether it forms a clipping spike, and low percentiles
that only bound the black level from above (specs/V0.md G7). It prints
aggregates and writes no files.

    python -I -B tools/level_probe.py FILE [FILE ...]
    python -I -B tools/test_level_probe.py

**`value_rule_harness.py`** gives the words of the verified two-lane framing
- `compressed_decode.py`: decodes compressed payloads under the rules of lead #1414 (unverified); prints aggregate numbers only.
(#1378) as `(side, m, long_form)` rows and scores a contributor's candidate
values (range share, same-colour roughness against random pairing). It proposes
no value rule, and passing its screens does not confirm one (#1388, #1381).

    python -I -B tools/value_rule_harness.py FILE [ROWS]
    python -I -B tools/test_value_rule_harness.py
