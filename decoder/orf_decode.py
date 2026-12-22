#!/usr/bin/env python3
"""Reference decoder (library + CLI) for the uncompressed V0 ORF packings.

Supports: ROADMAP.md, specs/V0.md; findings/V0/ (packed-12, packed-12.8 and
packed-16), findings/container/ (payload location and
the fixed-size rule). Standard library only (Python 3.8+). Released under CC0 1.0.

Handles the exact fixed-size payloads of VARIANTS.md V0:
  packed-12    verified (findings/V0/2026-11-20--radialmonster--packed12-independent-reproduction)
  packed-12.8  verified (findings/V0/2026-11-20--radialmonster--packed128-independent-reproduction)
  packed-16    verified (findings/V0/2026-11-20--radialmonster--packed16-independent-reproduction)
Two-field row-layout evidence is verified on the measured cohort (F_ROWLAYOUT,
partial verification of lead #77); general layout selection remains unverified.
Compressed payloads are detected and reported as "not yet specified" unless --compressed is
given; that decodes them under the self-verified finding F_COMPRESSED (no independent reference).

Output on stdout is aggregate numbers only. Nothing is written to disk unless
--output is given: it writes the values of one uncompressed file to a new 16-bit
PGM, for the user's own use. Never commit such a file.

The "output hash" is the SHA-256 of all decoded values as little-endian uint16,
row-major, rows 0..height-1 and columns 0..width-1, with the values exactly as
the layout yields them (no black level, no shift, no scaling). The pixel order
inside a two-pixel unit is not decided by the evidence (findings/V0 says so), so
the hash assumes the order written in specs/V0.md.

Usage: python decoder/orf_decode.py FILE [FILE ...] [--order ORDER]
"""
import argparse
import bisect
import hashlib
import operator
import os
import struct
import sys
from array import array

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "tools"))
import orf_signature  # noqa: E402

F_WEAK_TABLE = "2026-10-21--radialmonster--suffix-luma-table-weak-transfer"
F_QXS_TABLE = "2026-10-21--radialmonster--suffix-qxs-table-and-reverse-direction"
F_STRIDE = "2026-10-21--radialmonster--wide-row-stride-new-bodies"
F_EXTRA = "2026-10-22--radialmonster--extra-token-fields-not-fixed"
F_STRIDE_LATER = "2026-10-22--radialmonster--later-band-row-stride-drift"
F_STRIDE_OM5 = "2026-11-12--radialmonster--wide-row-stride-om5-50-own-files"
F_PHASE = "2026-10-26--radialmonster--row-phase-reproduces-two-files"
F_FIG8 = "2026-10-21--radialmonster--figure8-negative-highres-e-m1-mark-ii"
F_PACKED12 = "2026-11-20--radialmonster--packed12-independent-reproduction"
F_PACKED128 = "2026-11-20--radialmonster--packed128-independent-reproduction"
F_PACKED16 = "2026-11-20--radialmonster--packed16-independent-reproduction"
F_TOY = "2026-10-26--radialmonster--packed16-toy-envelope-reproduction"
F_TOY_SCALE = "2026-11-20--radialmonster--packed16-window-envelope-sensitivity"
F_COMPRESSED = "2026-12-22--radialmonster--state-and-switching-predictor-decode-compressed-files"
F_EXACT_MARGIN = "2026-12-22--radialmonster--zero-margin-columns-decode-exactly"
F_TWO_LANE = "2026-12-22--mszyndel--two-lane-adaptive-framing-word-count"
F_FIXED = "2026-10-19--radialmonster--fixed-size-payloads-exact-else-compressed"
F_ROWLAYOUT = "2026-10-21--radialmonster--two-field-row-layout-reproduction"
# Whole-width continuity on the same six IIRS files, Partial #77.
F_ROWLAYOUT_FULL_WIDTH = "2026-12-11--radialmonster--full-width-two-field-continuity"
F_ENDPOINT = "2026-10-21--radialmonster--token-end-and-final-run"
F_NULL_BPP = "2026-10-21--radialmonster--null-distance-tracks-bpp-within-body"
F_NULL_BPP_2 = "2026-10-21--radialmonster--remaining-om1-family-null-distance"
F_NULL_PREFIX_SENS = "2026-12-14--radialmonster--om1-family-prefix-null-sensitivity"
F_NULL_CORRECTED = "2026-10-21--radialmonster--corrected-q0-null-definitions-and-separation"
F_BRIDGE_RANGE = "2026-10-21--radialmonster--six-file-suffix-bridge-range-correction"
F_BALANCE_EM1 = "2026-10-21--radialmonster--em1-prefix-and-whole-suffix-balance"
F_DEP = "2026-10-21--radialmonster--token-dependence-new-bodies"
F_DEP_CORR = "2026-10-22--radialmonster--token-dependence-independence-wording-correction"

# what the evidence is for each layout
STATUS = {
    "packed-12": "verified (%s, independently verified by @mszyndel; pair order undecided)" % F_PACKED12,
    "packed-12.8": "verified (%s, independently verified by @mszyndel; pair order undecided)" % F_PACKED128,
    # F_TOY and F_TOY_SCALE compare construction labels on the same three files
    # (F_TOY_SCALE independently reproduced by @ruedbi in
    # 2026-12-15--radialmonster--packed16-window-envelope-sensitivity-independent).
    "packed-16": (
        "verified (%s, independently verified by @mszyndel); toy envelope: %s (construction labels only)"
        "; larger-window toy envelope: %s (same three files, independently reproduced by @ruedbi)"
    ) % (F_PACKED16, F_TOY, F_TOY_SCALE),
}
# the order choices per packing; the first one wins a tie
ORDERS = {
    "packed-12": ("plain", "word4-reversed"),
    "packed-12.8": ("lsb",),
    "packed-16": ("le", "be"),
}


LAYOUTS = ("natural", "two-field")      # measured cohort: F_ROWLAYOUT; general selector unverified


class NotSpecified(Exception):
    """The payload is not one of the specified layouts (or breaks a precondition)."""


def reverse_words4(raw):
    """Reverse the byte order inside every 4-byte word (packed-12: finding F_PACKED12)."""
    out = bytearray(len(raw))
    for k in range(4):
        out[k::4] = raw[3 - k::4]
    return bytes(out)


def row_bytes(packing, w):
    if packing == "packed-12":
        if w % 2:
            raise NotSpecified("packed-12 needs an even width")
        return w * 3 // 2
    if packing == "packed-12.8":
        if w % 10:
            raise NotSpecified("packed-12.8 needs a width that is a multiple of 10 (16-byte groups of 10 pixels)")
        return w // 10 * 16
    if packing == "packed-16":
        return w * 2
    raise NotSpecified("unknown packing %r" % packing)


def unpack_row(packing, order, raw, w):
    """Unpack one row of w values from its raw bytes; returns (array('H'), pad_nonzero)."""
    out = array("H", bytes(2 * w))
    pad = 0
    if packing == "packed-12":
        # finding F_PACKED12: two 12-bit values per 3 bytes, most-significant bit first:
        # first = b0 << 4 | b1 >> 4, second = (b1 & 15) << 8 | b2. Pixel order inside the
        # unit is not decided by the evidence (finding, last sentence of the claim).
        # The independent reproduction matches all nine reference hashes and
        # repeats the original byte-layout families on wider windows; it does
        # not establish physical pair order or general selectors (V0 S2/G6).
        if order == "word4-reversed":
            # finding F_PACKED12: XZ-2, XZ-10, SH-2 have the bytes reversed inside every
            # 4-byte word before the same unit layout (needs row bytes % 4 == 0 here).
            if len(raw) % 4:
                raise NotSpecified("word4-reversed needs row bytes divisible by 4")
            raw = reverse_words4(raw)
        b0, b1, b2 = raw[0::3], raw[1::3], raw[2::3]
        out[0::2] = array("H", [x << 4 | y >> 4 for x, y in zip(b0, b1)])
        out[1::2] = array("H", [(y & 15) << 8 | z for y, z in zip(b1, b2)])
    elif packing == "packed-12.8":
        # F_PACKED128 independently reproduces the original
        # 2026-10-20--radialmonster--packed-12-8-groups-of-ten-values claim
        # and corrects its reporting labels. Pair order remains undecided;
        # all five existing reference hashes match (V0 S3/S6).
        # F_PACKED128 (lead #70): rows are runs of 16-byte groups; bytes 0..14 are five
        # 3-byte units, each two 12-bit values least-significant bit first
        # (first = b0 | (b1 & 15) << 8, second = b1 >> 4 | b2 << 4); byte 15 is padding.
        for k in range(5):
            b0, b1, b2 = raw[3 * k::16], raw[3 * k + 1::16], raw[3 * k + 2::16]
            out[2 * k::10] = array("H", [x | (y & 15) << 8 for x, y in zip(b0, b1)])
            out[2 * k + 1::10] = array("H", [y >> 4 | z << 4 for y, z in zip(b1, b2)])
        pad = sum(1 for p in raw[15::16] if p)   # F_PACKED128: byte 15 is 0 on all 5 CC0 files
    elif packing == "packed-16":
        # F_PACKED16 independently reproduces the whole-frame stored-word
        # counts, orders and reference hashes on the same three public files;
        # the 793 E-400 low-nibble exceptions are retained (V0 S4/S6).
        # F_PACKED16: one 16-bit word per pixel (12-bit value << 4 on the three CC0
        # files); byte order per body follows the TIFF mark on 3 of 3 (F_PACKED16;
        # also measured whole-frame in 2026-10-21--radialmonster--iiro-packed12-and-packed16-whole-frame-byte-order,
        # Partial), still autodetected by smoothness. Values are the stored words,
        # not shifted back. The toy envelope result F_TOY tests construction labels;
        # it does not establish a physically correct mapping.
        out = array("H")
        out.frombytes(raw)
        if (order == "be") != (sys.byteorder == "big"):
            out.byteswap()
    else:
        raise NotSpecified("unknown packing %r" % packing)
    return out, pad


class Payload:
    """Where the raw payload of a file is, from the TIFF structure (findings/container)."""

    def __init__(self, path):
        with open(path, "rb") as f:
            data = f.read()
        self.size = len(data)
        t = orf_signature.Tiff(data)
        ifds = list(t.all_ifds())
        best = max(ifds, key=lambda d: sum(d.get(0x117) or [0]))   # largest strip byte count = raw IFD
        self.sig = orf_signature.signature(path)
        self.header = data[:4].decode("ascii", "replace")
        offs, cnts = best.get(0x111) or [], best.get(0x117) or []
        # The payload is the strips read one after another in tag order (TIFF 6.0). Strips need
        # not touch: in the 6 plain-order packed-12 CC0 files there is a gap between two strips
        # (unverified observation of this decoder, see specs/V0.md gap G1), so read per strip.
        # The frozen 100-file variable-size container audit selected only single-strip IFDs
        # (2026-10-28--radialmonster--single-strip-selected-ifds); it did not test adjacency.
        self.strips = list(zip(offs, cnts))
        self.offset = offs[0] if offs else 0
        self.nbytes = sum(cnts)
        self.gaps = sum(1 for i in range(len(offs) - 1) if offs[i + 1] != offs[i] + cnts[i])
        self.in_file = all(o + c <= self.size for o, c in self.strips)
        self.starts = [sum(cnts[:i]) for i in range(len(cnts))]   # payload position of each strip

    def read(self, f, pos, n):
        """Read n payload bytes starting at payload position pos (may span strips)."""
        out = []
        i = bisect.bisect_right(self.starts, pos) - 1
        while n > 0 and 0 <= i < len(self.strips):
            off, cnt = self.strips[i]
            inner = pos - self.starts[i]
            take = min(n, cnt - inner)
            f.seek(off + inner)
            out.append(f.read(take))
            pos, n, i = pos + take, n - take, i + 1
        return b"".join(out)


def _score(rows):
    """Roughness: mean |x - x two columns left| over the mean value (lower is smoother)."""
    num = den = cnt = 0
    for r in rows:
        num += sum(map(abs, map(operator.sub, r[2:], r[:-2])))
        den += sum(r)
        cnt += len(r) - 2
    return (num / cnt) / ((den / (cnt + 2 * len(rows))) or 1.0)


def detect_order(f, p, packing, w, h, rb):
    """Pick the order with the lowest roughness on a window (3 bands x 16 rows x up to 1200
    columns, bands spread through the frame): the method of findings F_PACKED12 and F_PACKED16
    (smoothness at same-colour distance 2). Ties go to the first order in ORDERS.
    Returns (order, margin), margin = second-best score / best score."""
    choices = ORDERS[packing]
    if packing == "packed-12" and rb % 4:
        # word4-reversed is only defined for row bytes % 4 == 0 (unpack_row); don't let it
        # fail the whole file when plain is the only order that applies.
        choices = [o for o in choices if o != "word4-reversed"]
    if len(choices) == 1:
        return choices[0], 1.0
    nb, nr = 3, min(16, h)
    cols = min(w, 1200) // 30 * 30 or w
    starts = [min((h * (2 * k + 1) // (2 * nb)) // 2 * 2, h - nr) for k in range(nb)]
    scores = {}
    for o in choices:
        rows = []
        for s in starts:
            for i in range(nr):
                rows.append(unpack_row(packing, o, p.read(f, (s + i) * rb, rb), w)[0][:cols])
        scores[o] = _score(rows)
    best = min(choices, key=lambda o: scores[o])    # min() keeps the first of equal scores
    rest = [scores[o] for o in choices if o != best]
    return best, (min(rest) / scores[best] if scores[best] else float("inf"))


def stored_row(y, h, layout):
    """Stored row holding image row y. natural: y. two-field (F_ROWLAYOUT, partial #77):
    stored rows 0..n1-1 are even image rows, n1..h-1 odd ones, n1 = ceil(h/2)."""
    if layout == "natural":
        return y
    return y // 2 if y % 2 == 0 else (h + 1) // 2 + y // 2


def detect_layout(f, p, packing, order, w, h, rb):
    """Row-layout heuristic (general selector still unverified; cohort evidence: F_ROWLAYOUT):
    mean absolute difference of stored rows 1 apart against 2 apart, on 3 bands x 8 rows x up to 400 centre columns. Rows of
    one CFA colour are 2 apart in the image, so natural order has the 2-apart rows closer;
    two-field order has the 1-apart stored rows closer. Returns (layout, margin), margin =
    larger / smaller of the two sums. Ties go to natural."""
    if h < 64:
        return "natural", 1.0
    c0 = max(0, (w - 400) // 2)
    c1 = min(w, c0 + 400)
    d1 = d2 = 0
    for k in range(3):
        s0 = (h * (2 * k + 1) // 6) // 2 * 2 - 4
        rows = [unpack_row(packing, order, p.read(f, (s0 + i) * rb, rb), w)[0][c0:c1] for i in range(10)]
        for i in range(8):
            d1 += sum(map(abs, map(operator.sub, rows[i], rows[i + 1])))
            d2 += sum(map(abs, map(operator.sub, rows[i], rows[i + 2])))
    if d1 < d2:
        return "two-field", d2 / (d1 or 1)
    return "natural", d1 / (d2 or 1)


def compressed_aggregates(feed):
    """Aggregates of the rows of a compressed payload, read with two-lane words (F_TWO_LANE) under F_COMPRESSED
    (self-verified, Partial for #1414: values stay in range; F_EXACT_MARGIN: zero margin
    columns of six large frames decode exactly; no independent reference exists).
    Sources: framing https://github.com/radialmonster/orf-cleanroom/issues/1378 (@mszyndel); low side bits
    https://github.com/radialmonster/orf-cleanroom/issues/1411; rules https://github.com/radialmonster/orf-cleanroom/issues/1414
    and https://github.com/radialmonster/orf-cleanroom/pull/1417.
    The following findings reproduce published checks for #1414 (V1 S0.4 and S0.5).
    2026-12-22--radialmonster--crop-start-preview-reproduction (horizontal start only),
    2026-12-22--radialmonster--fixed-alternatives-reproduction (12 alternatives),
    2026-12-22--radialmonster--highlight-counts-reproduction (TG-7 retains over half under three alternatives).
    These aggregates cover the stored frame without a crop.
    feed(on_row) calls on_row once per row of values, in order; no frame is held.
    Returns (min, max, SHA-256 of the values as little-endian uint16)."""
    digest = hashlib.sha256()
    bounds = [0x10000, -1]

    def on_row(row):
        low, high = min(row), max(row)
        bounds[0], bounds[1] = min(bounds[0], low), max(bounds[1], high)
        if low >= 0 and high <= 0xffff:
            values = array("H", row)
            if sys.byteorder == "big":
                values.byteswap()
            digest.update(values.tobytes())

    feed(on_row)
    lo, hi = bounds
    if lo < 0 or hi > 0xffff:
        raise NotSpecified("compressed values leave the 16-bit range (%d..%d); the rules of %s do not cover this file" % (lo, hi, F_COMPRESSED))
    return lo, hi, digest.hexdigest()


def pgm_row(row):
    """One row of values as binary PGM stores them: 16-bit, most significant byte first."""
    out = array("H", row)
    if sys.byteorder == "little":
        out.byteswap()
    return out.tobytes()


def decode_file(path, order=None, layout=None, compressed=False, output=None):
    """Decode one file (streaming). Returns a dict of aggregates; no pixel data is kept.

    With `output`, the values of an uncompressed file are also written there as a 16-bit
    PGM. An existing file is never overwritten.

    Always present: file, sha256, model, header, status, variant, packing, width, height,
    payload_offset, payload_bytes, strips, strip_gaps, notes. When a layout applies also: order, order_margin,
    row_layout, layout_margin,
    consumed_bytes, consumed_bits, exact_end, min, max, out_of_range, smooth, output_sha256,
    pad_nonzero (packed-12.8)."""
    p = Payload(path)
    sig = p.sig
    w, h, sc = sig["payload_w"], sig["payload_h"], sig["size_class"]
    r = {"file": sig["file"], "sha256": sig["sha256"], "model": sig["model"], "header": p.header,
         "width": w, "height": h, "payload_offset": p.offset, "payload_bytes": p.nbytes,
         "strips": len(p.strips), "strip_gaps": p.gaps,
         "packing": "", "order": "", "notes": []}
    if sc == "variable":
        if output is not None:
            raise NotSpecified("file output covers uncompressed files only")
        # F_FIG8 (Partial for #196) tests the literal Figure 8 category+extend
        # table; it stops at the unused code on E-M1 Mark II High Res files and
        # specifies no decoder step or value mapping.
        # 2026-10-27--radialmonster--figure8-highres-height-correction (#527)
        # corrects its preview correlations for the actual payload height;
        # this candidate test still specifies no codec (V1 S2.3).
        # 2026-10-27--radialmonster--figure8-normal-count-reproduction (Partial
        # for #196) repeats normal-file candidate counts; a separate OM-5 file
        # has higher completed correlations. No codec follows (V1 S2.3).
        # 2026-12-14--radialmonster--figure8-sign-rules-and-marker-origins
        # (Partial for #196, independently verified by @ruedbi): all 64 literal
        # Figure 8 trials across both sign rules (extend/separate) and origins
        # (45 vs marker-end 40/48) on eight 39-zero and 47-zero files stop at
        # unused 111111111 before one row with identical first-invalid bit
        # across matched origins; no syntax or decode follows (V1 S2.3).
        # F_WEAK_TABLE and F_QXS_TABLE (Partial for #155) measure weak
        # preview-luma correlates; they specify neither sensor values nor a
        # predictor or round-trip decode.
        # 2026-11-20--radialmonster--frozen-suffix-table-cross-body-transfer
        # (independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--frozen-suffix-table-cross-body-transfer-independent)
        # finds different preview associations across files at nominal alignment (V1 S1.11).
        # 2026-11-20--radialmonster--frozen-suffix-table-highres-vertical-shifts
        # compares vertical specificity of the same fixed table (V1 S1.11).
        # 2026-11-20--radialmonster--suffix-table-column-profile-and-residual
        # separates the shared column contribution from vertically varying
        # preview association (V1 S1.11).
        # 2026-11-20--radialmonster--suffix-cross-preview-residual-specificity
        # finds that two positive residuals above their shuffle controls score
        # higher against another file's preview in the expanded matrix (V1 S1.11).
        # 2026-11-20--radialmonster--em1-ii-literal-active-area-tags (independently
        # reproduced by @ruedbi in 2026-12-15--radialmonster--em1-ii-literal-active-area-tags-independent)
        # reports repeatable MakerNote values while the coordinate convention
        # and physical crop origin remain open (V1 G3/G4).
        # 2026-11-20--radialmonster--preview-outer-tiff-declaration-audit
        # (independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--preview-outer-tiff-declaration-audit-independent)
        # inventories current scanner extents on six files. The outer TIFF
        # graphs lack 513/514, and preview-to-raw registration remains open.
        # 2026-11-20--radialmonster--preview-maker-note-length-correspondence
        # (independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--preview-maker-note-length-correspondence-independent)
        # shows the 0x2020/0x0102 literals match six JPEG lengths. The start
        # convention and physical registration remain open (V1 G3/G4).
        # 2026-11-21--radialmonster--maker-note-relative-jpeg-locator
        # (independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--maker-note-relative-jpeg-locator-independent)
        # derives four exact scanner extents from 0x0101 and 0x0102. OM System
        # inputs are unresolved under that historical header lookup (V1 G3/G4).
        # 2026-11-21--radialmonster--metadata-first-jpeg-locator
        # derives six bounded preview extents before the scanner comparison.
        # Independent reproduction by @mszyndel in
        # 2026-11-22--radialmonster--preview-locator-independent-reproduction
        # matches all six using a separate metadata/marker reader and adds
        # predeclared 2856. The saved-report checksum was not reproduced;
        # measured locator results match and add no compressed decode step.
        # Applicability across layouts and physical registration remain open.
        # 2026-11-21--radialmonster--metadata-first-jpeg-cohort reports 55
        # scanner matches, three envelope contradictions and 46 unresolved
        # among 104 files. Registration and boundary cases remain open (V1 G3/G4).
        # 2026-11-21--radialmonster--preview-external-boundary finds three
        # scalar intervals beyond their MakerNote envelopes and one contained
        # control. The visited outer graph has zero positive 513/514 pairs.
        # The selected strips are disjoint. Physical geometry remains open.
        # 2026-11-21--mszyndel--om-system-maker-note-jpeg-locator (#938,
        # independently reproduced by @ruedbi in
        # 2026-12-15--mszyndel--om-system-maker-note-jpeg-locator-independent)
        # derives exact contained previews on five public OM System inputs
        # (and ten additional OM System extensions) using a separate fixed leading-header rule.
        # 2026-11-22--mszyndel--combined-preview-locator-cohort (#946)
        # extends the unchanged rules to 89 exact matches of 104 inputs,
        # retaining three envelope contradictions and twelve unknowns.
        # Official semantics and physical registration remain open; no decode step.
        # 2026-11-21--radialmonster--v0-declared-geometry (#933, independently
        # reproduced bit for bit by @ruedbi in
        # 2026-12-15--radialmonster--v0-declared-geometry-independent) reports Orientation
        # 1 on 16 V0 inputs and 6 on 2431. Their explicit DNG crop fields are
        # absent. Physical raw-to-preview geometry remains open (V0 S1.5/G1).
        # 2026-11-22--mszyndel--v0-maker-note-geometry-literals (#944, independently
        # reproduced bit for bit by @ruedbi in
        # 2026-12-15--mszyndel--v0-maker-note-geometry-literals-independent)
        # finds five fixed-path literal dimension/tuple records and twelve
        # unknown MakerNote headers; Exif dimensions are absent on all 17.
        # These declarations establish no crop origin or physical registration.
        # F_B2B4 and F_SEP (Partial for #149) measure a top-band preview-luma
        # correlate from b2/b4; they specify no sensor values or decode step
        # 2026-12-11--radialmonster--three-body-luma-shift-controls (Partial #351):
        # each of six public normal-size files loses to a nonzero shift.
        # 2026-12-14--radialmonster--highres-and-normal-luma-shift-controls
        # (Partial #351): nominal alignment loses to a nonzero shift on 10/11
        # High Res and 5/6 normal files across six bodies (V1 S1.15).
        # (V1 S1.15). F_SHIFT (Partial for #351) shows the normal-mode score is
        # not specific to preview row alignment; it also specifies no decode step.
        # F_PHASE (Partial for #356) finds a file-specific row-phase dependence of
        # the same top-band score on two further E-M1 Mark II files; it establishes
        # no phase law, physical row origin, values or decode step.
        # 2026-10-27--radialmonster--om5-phase-band-reproduction (Partial for
        # #356): unassigned OM-5 candidate phases differ across two bands; this
        # specifies no physical row origin or decode step (V1 S1.15).
        # 2026-10-27--radialmonster--phase-cpu-table-reproduction (#356): the
        # unassigned CPU search table reproduces within its coarse/refined family;
        # it establishes no physical row origin or decode step (V1 S1.15, G3/G4).
        # 2026-11-25--radialmonster--om1ii-preview-shift-reproduction (#980):
        # two fixed OM-1 Mark II comparisons favor nonzero preview shifts.
        # Physical alignment remains open (V1 S1.15/G4).
        # 2026-10-27--mszyndel--om1-topband-luma-reproduction (#368) measures
        # unassigned OM-1 top-band scores at fixed width stride and phase 0;
        # it specifies no physical rows, values or decode (V1 S1.15, G4).
        # finding F_FIXED: a payload that is not an exact 12 / 12.8 / 16 bit packing is compressed
        # 2026-12-11--radialmonster--om3-tail-endpoint-replay (#1083):
        # fixed tail cuts disagree across exact full-end cases, and terminal-one
        # trimming closes none of the eight inputs. No physical endpoint follows.
        # 2026-12-14--radialmonster--wh-cutoff-vs-exhaustion-eleven-files
        # (Partial for #30, independently verified by @ruedbi): under the
        # marker-anchored capped-prefix k=5 grammar on eleven public files from
        # seven bodies, W*H leaves 87,982..111,365,537 bits remaining while
        # exhaustion leaves 0..6 bits; no physical framing or decode (V1 S1.8/G10).
        # Startup-only zero-run census: 2026-12-12--radialmonster--startup-only-zero-run-verification
        # (#1112, independently reproduced by @ruedbi in
        # 2026-12-14--radialmonster--startup-only-zero-run-independent, V1 S1.13).
        # 2026-12-12--radialmonster--post-prefix-zero-run-verification (#1115,
        # independently reproduced by @ruedbi in
        # 2026-12-14--radialmonster--post-prefix-zero-run-independent) verifies
        # the post-prefix control on 87 files.
        # #1118 verifies arithmetic between two OM-3 ImageProcessing level tags (V1 S1.25).
        # Independently reproduced by @mszyndel in
        # 2026-12-12--radialmonster--level-tags-independent-reproduction:
        # original six plus eight Zenodo captures match 56/56 stored components.
        # The shared MakerNote reader establishes no sample scale or CFA order.
        # #1121 verifies a local value ambiguity despite word coalescence (V1 S1.26).
        # #1124 verifies the bit conditions for the candidate motif rejoin (V1 S1.26).
        # #1127 verifies local width-and-phase ambiguity on the white run (V1 S1.26).
        # #1163 verifies five- and seven-bit shifted-k4 rejoins on the white run (V1 S1.36).
        # #1130 verifies bit-64 candidate word accounting on one OM-3 file (V1 S1.27).
        # Independently reproduced by @mszyndel in
        # 2026-12-12--radialmonster--bit64-count-independent-reproduction:
        # six ORFs match; two ORIs have excess words, one at an exact strip end.
        # Shared candidate assumptions do not establish physical samples or padding.
        # #1133 verifies later candidate motif columns and changing word offsets (V1 S1.28).
        # #1136 verifies candidate signed motif-gap accounting (V1 S1.29).
        # #1139 verifies localized ORI quotient and preview contrast (V1 S1.30).
        # #1143 verifies capture-specific regional ORI row-offset sensitivity (V1 S1.31).
        # #1147 verifies the effect of overlap policy on literal motif chains (V1 S1.32).
        # #1150 verifies local literal-motif pitch and candidate advance agreement (V1 S1.33).
        # #1257 verifies conditional clamp, wrap and polarity limits (V1 S1.57).
        # #1252 verifies cross-mode limits of the fixed stored-width projection,
        # independently reproduced and extended by @ruedbi in
        # 2026-12-14--radialmonster--om1ii-ori-projection-limits-independent (V1 S1.56).
        # #1257 independently reproduced by @mszyndel in
        # 2026-12-13--radialmonster--clamp-limits-independent-reproduction:
        # fixed clamp/wrap and dark figures match; a wider white window and two
        # archive controls leave physical values and camera arithmetic open (V1 G1/G11).
        # 2026-12-14--radialmonster--b2-b4-chain-and-affine-six-bodies (Partial
        # for #29, independently verified by @ruedbi): exact 24-bit GF(2) affine
        # predictors fail in 36/36 systems across six public bodies; held-out
        # alternating b2/b4 transfer is strong on 1993 and 3588 and weaker or
        # non-uniform across 3800/5283/7262/7796. No physical rows or decode (V1 S1.6).
        # #1247 verifies nearest-boundary candidate ordinal steps (V1 S1.55).
        # Independently reproduced by @mszyndel in
        # 2026-12-20--radialmonster--nearest-boundary-independent:
        # original counts match; PB040043 companions limit transfer of the
        # nearest-projection advantage. Physical registration remains open.
        # #1242 verifies native-boundary support for first and overlapping motifs (V1 S1.54).
        # Independently reproduced by @mszyndel in
        # 2026-12-13--radialmonster--overlap-boundary-independent-reproduction:
        # all published panels match; two ORIs exclude later overlaps under k5,
        # but two disjoint PB040043 starts are native boundaries. No physical rows.
        # #1237 verifies candidate closure recurrence and anchor sensitivity (V1 S1.53).
        # Independently reproduced by @mszyndel in
        # 2026-12-13--radialmonster--closure-recurrence-independent-reproduction:
        # original counts, both sensitivity controls and the published recipient match.
        # Additional PB040038 has no failures; exact-interval flags do not locate
        # physical rows or select a repair.
        # #1232 verifies matched-ISO donor and row-order controls (V1 S1.52).
        # 2026-12-20--radialmonster--donor-controls-independent, verified by
        # @mszyndel, matches 36 drift values and the row-order control;
        # physical order and causal ISO interpretation remain open.
        # #1229 verifies cross-capture donor mean transfer on bounded grids (V1 S1.51).
        # 2026-12-20--radialmonster--donor-mean-independent, verified by
        # @mszyndel, matches 24 drift values and adds two donor assignments;
        # physical neighbors and camera arithmetic remain open.
        # #1225 corrects the drift bands for the rounding comparison in #1222 (V1 S1.50).
        # 2026-12-20--radialmonster--corrected-drift-independent, verified by
        # @mszyndel, matches 48 drift values and corrected bands; the added
        # PB040043 ORF has no sign reversal on its limited complete support.
        # Physical neighbors and camera arithmetic remain open.
        # #1213 verifies candidate state persistence after literal motif head rejoin (V1 S1.49).
        # Independently reproduced by @mszyndel in
        # 2026-12-20--radialmonster--motif-head-state-independent:
        # 81 published counts match; three further captures retain additive
        # state differences. Physical coordinates and camera state remain open.
        # #1209 verifies the motif-head candidate-value tradeoff (V1 S1.48).
        # #1205 verifies equal-ordinal rejoins of literal motif heads (V1 S1.47).
        # #1201 verifies continuous OM-3 motif and strip accounting (V1 S1.46).
        # #1197 verifies half-pitch receiver support recovery (V1 S1.45).
        # #1193 verifies OM-3 ORI receiver phase controls (V1 S1.44).
        # #1189 verifies OM-3 ORI receiver chain transfer limits (V1 S1.43).
        # #1186 verifies cross-body motif receiver count controls (V1 S1.42).
        # #1183 compares source-only literal motif receiver chains (V1 S1.41).
        # #1179 enumerates exact one-width repairs and terminal-bit ambiguity (V1 S1.40).
        # Independently reproduced by @mszyndel in
        # 2026-12-13--radialmonster--single-width-repair-independent-reproduction:
        # four original summaries and four comparisons match; six E-M5 II darks
        # have 24/26 repairable failures. Shared candidate assumptions do not
        # identify a physical width selector or a separate terminal field.
        # #1175 compares k5 and shifted k4 closure on dark and white intervals (V1 S1.39).
        # #1171 measures longer-word ordinal recurrence between dark captures (V1 S1.38).
        # #1167 finds two separated seven-bit words at exact +2 motif gaps (V1 S1.37).
        # #1159 tests fixed escape widths with ordinary k=6 on four High Res files (V1 S1.35).
        # #1154 verifies whole-strip failures of fixed motif width switches (V1 S1.34).
        # Tail counts: finding 2026-10-21--radialmonster--compressed-tail-full-cohort-reproduction
        # and terminal endpoint: finding F_ENDPOINT (both Partial, unassigned 87-file cohort)
        # specify neither tokens nor padding.
        # F_BRIDGE_RANGE corrects the six-file Partial suffix-only evidence range;
        # it establishes no value assembly or compressed decode step (V1 S1.9).
        # 2026-11-20--radialmonster--fixed-support-bridge-scale-ratios
        # (independently reproduced and extended to four further bodies by
        # @ruedbi in
        # 2026-12-15--radialmonster--fixed-support-bridge-scale-ratios-independent, #856):
        # pooled suffix bridge ratios vary by block size and file (V1 S1.9).
        # 2026-12-14--radialmonster--zigzag-u32-and-suffix-bridge-twelve-files
        # (Partial for #32, independently verified by @ruedbi): neither
        # zigzag_u32 nor signed_digit reaches 0.5 in 48 pooled bridge-energy
        # comparisons across twelve public normal/High Res files from six bodies;
        # no value assembly or compressed decode step follows (V1 S1.9).
        # 2026-10-21--radialmonster--em1mk2-full-payload-suffix-dependence
        # (Partial for #11) measures sequential association, not values or a predictor.
        # F_BALANCE (Partial for #11) measures within-token H/L MI and b0/b1
        # marginals within a predeclared tolerance on four further bodies; it
        # establishes neither exact independence nor values (V1 S1.14).
        # F_BALANCE_EM1 (self-verified, Partial for #11): one public E-M1
        # prefix and whole payload pass that tolerance, not exact independence,
        # population generality, framing or values (V1 S1.16).
        # 2026-11-17--radialmonster--local-suffix-balance: same exposed
        # E-M1 file passes the tolerance in local and overlapping windows;
        # no physical framing or exact independence is established (V1 S1.16).
        # 2026-11-17--radialmonster--local-conditional-suffix-order: fixed
        # window conditional ordering does not establish framing or a codec
        # (unassigned two-file observations, V1 S1.6).
        # 2026-11-17--radialmonster--common-candidate-row-phase:
        # conditional phase intersections reject two files, retain a necessary
        # condition on one, and leave escape windows undefined; no physical rows.
        # 2026-11-17--radialmonster--global-residual-origin-windows (#788,
        # independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--global-residual-origin-windows-independent):
        # all 1,536/1,536 original cells match, and escape-free E-M5 Mark III
        # 3588 rejects the sole surviving B16 signed_digit d2 c=3 candidate,
        # emptying joint POSSIBLE across all eight declared families (V1 G2).
        # 2026-11-17--radialmonster--free-anchor-second-order-windows:
        # conditional free-anchor counts and escape-undefined windows do not
        # specify physical framing, a predictor or decode (V1 G2).
        # F_DEP (Partial for #11, independently reproduced by
        # 2026-11-18--radialmonster--token-dependence-new-bodies): the cross-field/same-field token-dependence
        # structure appears on whole E-M1 Mark III and E-M5 Mark III payloads
        # at lower MI; it establishes no values, row stride, geometry or decode
        # (V1 S1.17). F_DEP_CORR (Partial correction for #11, corrects F_DEP):
        # the measured within-token H/L MI is small but nonzero; exact
        # independence is not established (V1 S1.17).
        # 2026-11-25--radialmonster--stride-head-sensitivity-reproduction
        # (#974): fixed candidate head winners and later signs vary. These
        # folds do not identify physical rows or headers (V1 S1.10/G3).
        # F_STRIDE (Partial for #144): a 300-row row-start q profile finds file-specific
        # token strides above W on new OM-5/OM-1 files; it establishes no physical rows
        # or values (V1 S1.10). F_STRIDE_OM5 (Partial for #144, own files not yet
        # reproducible) repeats it on 50 same-body files at one width: S 5240 to 6288
        # in 34 distinct values, 40 above W and 10 at W, none below (V1 S1.10).
        # F_EXTRA (Partial for #144): at the measured strides the extra S-W tokens are
        # not a fixed header or constant pad on five public files and three bands; their
        # origin, physical rows and any values remain open (V1 S1.10, G3).
        # F_STRIDE_LATER (self-verified, Partial for #144): later 300-row bands
        # move the candidate peak and the fixed prefix S loses the contrast; it
        # establishes no physical rows or whole-frame constant (V1 S1.10, G3).
        # 2026-12-14--radialmonster--later-band-head32-stride-contrast (Partial
        # for #144, independently verified by @ruedbi): fixed head-32 prefix-fit
        # strides beat nominal W in 9/9 prefix bands across nine public files
        # but retain positive contrast in only 12/27 later bands (10/27 beating W)
        # with strong negative reversals; no physical rows or decode (V1 S1.10/G3).
        # 2026-12-14--Hrt-Htk--public-stride-harmonics-and-controls (Partial
        # for #724): four W=5240 files with primary S0=W show 8/9 exact
        # secondary harmonics; imposed-period controls reproduce or move
        # the ladder. High Res and W=5220 panels yield no exact W*p/q
        # secondary peaks; physical framing remains open (V1 S1.10/G3).
        # 2026-11-13--mszyndel--single-period-side-peak-control (#734): a
        # fresh reproduction of all 27 cases is recorded in
        # 2026-11-20--mszyndel--single-period-side-peak-control. The
        # 2026-11-20--radialmonster--fixed-support-side-peak-control finding
        # (independently reproduced and extended to a second seed by @ruedbi in
        # 2026-12-15--radialmonster--fixed-support-side-peak-control-independent, #886)
        # reruns the same pair comparison with a fixed fitting support. The
        # fixed-period head/rest-resampling surrogate misses the public OM-1 II
        # side-peak pairs. This scoped one-seed negative does not exclude general
        # estimator artifacts or establish physical periods or a decode step.
        # F_STRIDE_OM5 repeats that loss on the same 50 files (46/50, 48/50 and
        # 46/49 below z 5.0 at candidate rows 1000, 2000 and 3000) (V1 S1.10, G3).
        # 2026-10-27--radialmonster--phase-period-heldout-reproduction (#504):
        # selected unassigned-file candidate-token
        # phase/period contrasts give mixed gains; no physical rows, period
        # change, variant assignment or decode follows (V1 S1.10, G3).
        # 2026-10-27--radialmonster--common-interval-phase-reproduction (#508):
        # the common-interval comparison preserves those signs on four
        # unassigned files; it specifies no physical rows or decode (V1 S1.10, G3).
        # 2026-10-27--radialmonster--conditional-phase-refit-reproduction (#512):
        # block-rotation reference counts are descriptive and specify no
        # significance, physical rows or decode (V1 S1.10, G3).
        # F_NULL_BPP (independently reproduced by
        # 2026-11-18--radialmonster--null-distance-tracks-bpp-within-body),
        # 2026-10-20--radialmonster--large-sensor-k5-parse-near-bernoulli-null
        # (independently reproduced and extended to OM-1 by @ruedbi in
        # 2026-12-15--radialmonster--large-sensor-k5-parse-near-bernoulli-null-independent, #86),
        # F_NULL_BPP_2 and F_NULL_PREFIX_SENS (nested 375k/1.5M/6M prefix
        # sensitivity across 16 OM-1-family files, Partial for #106) measure
        # only the k=5 tokens-per-pixel distance from a Bernoulli null and its
        # bpp/body/prefix-length behavior; they specify no value assembly or
        # compressed decode step (V2 S1.1).
        # 2026-10-28--radialmonster--synthetic-adaptive-state-recovery:
        # finite synthetic recovery does not establish camera framing or decoding.
        # 2026-10-28--radialmonster--fixed-capped-prefix-first-escape:
        # the fixed single-block candidate fails; other marker/adaptive rules remain open.
        # 2026-11-17--radialmonster--fixed-a15-capped-prefix-contract (#807):
        # the fixed A15 candidate hits an invalid escape before N on three strips.
        # Startup, control placement and termination remain open (V1 G11).
        # 2026-12-10--mszyndel--previous-value-contract-rejection (#1079):
        # a frozen previous-coded-value adaptive-k interpretation stops
        # before N on six public OM-3 strips. This rejects its full contract,
        # not a particular clause or adaptive coding generally. Exact source
        # method and independent boundary/state evidence remain open (V1 G11).
        # 2026-10-29--radialmonster--literal-long-zero-runs: literal run
        # counts and byte-shuffle controls do not identify marker syntax.
        # 2026-11-17--radialmonster--matched-boundary-coalescence (independently
        # reproduced by @ruedbi in 2026-12-15--radialmonster--matched-boundary-coalescence-independent):
        # bounded candidate shared boundaries do not establish physical
        # escape syntax or framing (V1 G3).
        # 2026-11-20--radialmonster--paired-common-end-candidate-coalescence
        # (independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--paired-common-end-candidate-coalescence-independent):
        # short common ends can leave a meeting without a complete shared word.
        # 2026-10-28--radialmonster--matched-escape-anchor-controls: matched
        # candidate skip comparisons do not establish escape syntax or framing.
        # 2026-10-28--radialmonster--previous-q-context-controls: a preceding
        # q-class match is not full context or a physical escape mechanism.
        # 2026-10-28--radialmonster--fixed-candidate-prefix-identity: fixed
        # candidate values do not establish or exclude variable header framing.
        # 2026-10-28--radialmonster--candidate-lag-bands: candidate-token
        # lag ranks do not establish stationarity or physical framing.
        # 2026-10-28--radialmonster--conditional-lag-three: conditional
        # candidate-token association does not establish a codec state.
        # 2026-10-28--radialmonster--heldout-lag-three: held-out candidate
        # comparisons do not establish a physical predictor or framing.
        # 2026-11-20--radialmonster--nominal-2w-heldout-gains (independently
        # reproduced and extended to 3588/3800/7262 by @ruedbi in
        # 2026-12-15--radialmonster--nominal-2w-heldout-gains-independent, #848):
        # fixed same-field gains vary by field and sample. Physical framing remains open.
        # 2026-10-28--radialmonster--candidate-table-transfer: cross-file
        # candidate-table losses do not establish a physical codec.
        # 2026-10-28--radialmonster--heldout-phase-three: candidate phase
        # sensitivity does not establish physical phase or codec structure.
        # 2026-10-28--radialmonster--global-loop-shuffle-controls: global and
        # within-row surrogates do not establish physical framing or a predictor.
        # 2026-10-28--radialmonster--nominal-row-difference-energy: candidate
        # offset energies do not establish physical rows or a predictor.
        # 2026-10-28--radialmonster--nominal-half-width-energy: half-width
        # candidate offsets do not establish physical rows or a predictor.
        # 2026-10-28--radialmonster--correct-6343-payload-width (#684,
        # independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--correct-6343-payload-width-independent):
        # selected payload width 6343 is 5240; earlier numeric offsets used 5240.
        # 2026-12-15--radialmonster--candidate-table-transfer-independent (#662):
        # independent reproduction plus four new bodies confirms cross-body
        # q_positive transfer worsens order-3 loss; no framing or decode follows.
        # 2026-12-15--radialmonster--recorded-day-split-94-file-preview-screen
        # (#589), 2026-12-15--radialmonster--preview-dc-94-file-counts-independent
        # (#327), and 2026-12-15--radialmonster--preview-dc-pair-screen-reproduction-independent
        # (#313): preview-DC screens and EXIF recorded-day splits are descriptive
        # metadata/preview diagnostics only; no codec or scene proof follows.
        # 2026-12-15--radialmonster--nominal-b2-donor-comb-ten-bodies,
        # 2026-12-15--radialmonster--token-phase-and-heldout-context-twelve-files,
        # 2026-12-15--radialmonster--b2-zero-runs-fifteen-files-thirty-windows
        # (Partial #30), and
        # 2026-12-15--radialmonster--single-suffix-block-permutation-thirteen-bodies
        # (Partial #31): calm E-M5 Mark III 3588 reproduces 1993's 2W comb and
        # even-parity phase gain with strong b2 zero-run under-dispersion, while
        # busy/drifting bodies do not; no physical row rule or decode follows.
        # 2026-10-28--radialmonster--nominal-centered-block-energy: nominal
        # block energies do not establish physical rows or a predictor.
        # 2026-10-28--radialmonster--nominal-haar-controls: candidate contrast
        # energies do not establish physical rows or a predictor.
        # 2026-10-28--radialmonster--em5-dark-candidate-family-counts:
        # six dark-file literal counts identify neither a codec nor pixel mapping.
        # 2026-10-28--radialmonster--om3-dark-prefix-projections: six selected
        # dark-file projections do not identify causality, framing or a decode.
        # 2026-10-28--radialmonster--om3-dark-prefix-whole: displayed prefix and
        # whole null projections agree to four decimals; exact fractions differ.
        # 2026-10-28--radialmonster--nominal-position-controls: fixed nominal
        # window rankings do not establish physical rows or token semantics.
        # 2026-10-28--radialmonster--common-q-b4-contrasts: sparse common-q
        # contrasts do not establish a physical gate or candidate-token framing.
        # 2026-10-29--radialmonster--fixed-q-mixture-decomposition: pooled
        # components do not establish a physical gate or causal adjustment.
        # 2026-12-11--radialmonster--public-byte-boundary-terminal-reference (Partial #87):
        # earlier byte boundaries match and exceed terminal runs in all 87 files.
        # 2026-12-11--radialmonster--om5-terminal-byte-boundary-reference (Partial #87).
        # 2026-12-11--radialmonster--corrected-q0-null-om3-transfer (Partial #231).
        # 2026-12-11--radialmonster--five-body-mode-design-rank (Partial #318):
        # omitting the width-derived mode preserves rank on 34 public records.
        # 2026-12-11--radialmonster--expanded-metadata-design-rank (Partial #318).
        # 2026-12-11--radialmonster--figure8-literal-stop-em1iii (Partial #196).
        # 2026-12-11--mtakemoto--om5ii-bounded-container-screen (Partial #339).
        # 2026-12-11--radialmonster--om5ii-whole-token-count (Partial #29).
        # These scoped public measurements establish no compressed decode step (V1 spec).
        # F_NULL_CORRECTED (Partial for #231): corrected fixed-prefix q0 null
        # separation specifies neither entropy-code boundaries nor values (V1 S1.12).
        # 2026-10-27--radialmonster--q-parity-lag-reproduction (#585,
        # independently reproduced and extended to 4M tokens and six further
        # files by @ruedbi in
        # 2026-12-15--radialmonster--q-parity-lag-reproduction-independent):
        # token-index parity means do not identify physical causes (V2 S1.5).
        # 2026-10-27--radialmonster--whole-q47-family-null (#581):
        # whole candidate counts do not identify a codec or V2 (V2 S1.4).
        # 2026-10-27--radialmonster--q47-family-null-reproduction (#577,
        # independently reproduced and extended to 524288-byte prefixes by
        # @ruedbi in
        # 2026-12-15--radialmonster--q47-family-null-reproduction-independent):
        # finite candidate counts do not identify a codec or V2 (V2 S1.3).
        # F_Q47 (self-verified, #246): the first payload token is q=39/suffix 0 on
        # 83 variable-size CC0 files and q=47/suffix 0 on four large-sensor files;
        # it specifies no value assembly, decode step or variant assignment
        # (V1 S1.13, V2 S1.2).
        # 2026-11-24--mszyndel--literal-group-border-fields (#958): two-value
        # IP fields are not a scalar column declaration; physical coordinates
        # and the candidate group's origin remain open (V1 S1.24/G3).
        # 2026-11-24--Hrt-Htk--flat-selected-boundary-extension (Partial #951):
        # flat candidate endpoints reproduce on two bodies, with wider-chain
        # misses/column changes and an explicit three-word tail-count scope.
        # Neither reading establishes physical rows or values (V1 S1.23/G3).
        # 2026-12-14--Hrt-Htk--busy-highres-om3-om1ii-capped-counts (Partial
        # #951): fixed capped-prefix k=5 over-counts W*H on 26/26 busy High
        # Res, OM-3 and OM-1 Mark II files (+4,455 to +15,701,942 words) with
        # 0 reference-length blocks on the 18 OM-3/OM-1 II walks (V1 S1.23/G3).
        # 2026-12-05--mszyndel--wide-motif-alignment (#1063, self-verified):
        # later aligned/off-word literal motifs occur outside the narrow search.
        # The original walker agrees; incomplete one-shuffle controls have
        # explicit denominators. Physical motif identity/framing stay open
        # (V1 S1.23/G3/G11).
        # 2026-12-05--Hrt-Htk--motif-block-independent-reproduction
        # (independently verified by @mszyndel, Partial #1051): 22 original
        # numerical tables reproduce; the unchanged E-M5 II/OM-5 extension
        # has file-dependent motif coverage and residual-bit counts.
        # Equal word columns do not ensure equal within-block bit offsets;
        # the general phase identity has three PA200010 counterexamples.
        # Physical rows, tail semantics and grammar remain open (V1 S1.23/G3).
        # 2026-11-25--radialmonster--motif-interior-width-reproduction (#976):
        # selected interiors favor the tested k=5 counts on named dark files.
        # The white file has no selected pairs and no capped escapes complete.
        # Physical rows and escape syntax remain open (V1 S1.23/G3).
        # Independently reproduced by @mszyndel in
        # 2026-12-10--radialmonster--motif-interior-independent-reproduction:
        # all original reports match; adjacent-window k5 counts extend them.
        # Two files have k4 endpoints without the target count. Shared
        # candidate assumptions do not establish physical framing or syntax.
        # 2026-11-25--radialmonster--white-all-edges-reproduction (#988):
        # shared white-file motif edges favor the tested k=5 count, with no
        # completed capped escapes. Physical anchors remain open (V1 S1.23/G3).
        # 2026-11-25--radialmonster--candidate-byte-phase-reproduction (#1039,
        # independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--candidate-byte-phase-reproduction-independent):
        # conditional byte-phase association does not fix physical starts;
        # four added 5240-wide bodies give 0/12 double-window rotation beats.
        # 2026-11-25--radialmonster--om3-alternate-phase-reproduction (#1035):
        # fit-selected alternate phases partially recover literal motif hits.
        # Physical boundaries remain open (V1 S1.23/G3).
        # 2026-11-25--radialmonster--fixed-motif-phase-reproduction (#1031):
        # whole-strip fixed-phase coverage differs across named captures.
        # Nominal bit positions are not physical rows (V1 S1.23/G3).
        # 2026-11-25--radialmonster--fixed-motif-edge-reproduction (#1027):
        # Independently reproduced by @mszyndel in
        # 2026-12-05--radialmonster--fixed-motif-edge-independent-reproduction.
        # Wider/farther windows preserve the available-edge equivalence;
        # a new-body frozen-phase control has no available edge. Missing
        # anchors are unavailable, not grammar failures (V1 S1.23/G3/G11).
        # fixed available interiors meet an equivalent six-bit budget predicate.
        # Physical framing and escape syntax remain open (V1 S1.23/G3/G11).
        # 2026-11-25--radialmonster--fixed-motif-lattice-reproduction (#1023):
        # fixed literal lattices vary across named files and windows. Physical
        # framing remains open (V1 S1.23/G3/G11).
        # 2026-11-25--radialmonster--em5-motif-escape-reproduction (#1007):
        # six supported interiors lack the specified cap-only coincidence.
        # Independently reproduced by @mszyndel in
        # 2026-11-26--radialmonster--em5-motif-escape-independent-reproduction.
        # P1010017 and added P1010018 have no supported interior or grammar
        # denominator. Physical anchors remain open (V1 G11).
        # 2026-11-25--radialmonster--motif-escape-support-reproduction (#990,
        # independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--motif-escape-support-reproduction-independent):
        # the two original windows lack qualifying zero-run support; four added
        # 5240-wide bodies supply 41 run-bearing edges on OM-5 6343 and OM-5
        # Mark II 8549 with 0/41 reaching endpoint and 5234 words under literal
        # or capped k=5. No escape rule or physical framing follows (V1 S1.23/G11).
        # 2026-11-25--radialmonster--dark-h-bridge-reproduction (#1019):
        # fixed H bridge scores show mixed control comparisons. V and physical
        # reconstruction remain open (V1 S1.23/G3).
        # 2026-11-25--radialmonster--dark-predictor-range-reproduction (#1015):
        # fixed H/V range necessity also holds for both shuffled controls.
        # A physical predictor remains open (V1 S1.23/G3).
        # 2026-11-25--radialmonster--dark-partner-permutation-reproduction
        # (#1011): fixed-field contrasts have current, row-and-q expectation
        # and pairing terms. Physical reconstruction remains open (V1 G3).
        # 2026-11-25--radialmonster--fixed-dark-field-q-accounting-reproduction
        # (#972): within-stratum effects dominate the fixed dark-field account.
        # Candidate values and physical correspondence remain open (V1 G3).
        # 2026-11-25--Hrt-Htk--fixed-value-field-dark-comparison (Partial #961)
        # reproduces 88 rounded cells and extends the fixed candidate-word
        # statistics to six E-M5 II darks. Physical rows, values and predictor
        # remain open (V1 G2).
        # 2026-11-26--Hrt-Htk--value-field-calm-reproduction (Partial #961)
        # independently reproduces the calm row and extends its nominal crop.
        # 2026-11-26--Hrt-Htk--value-field-white-constant-class (Partial #961)
        # verifies exact class-0 -4 values in both white-frame crops. The cause,
        # physical registration and predictor remain open (V1 G2).
        # 2026-11-24--Hrt-Htk--literal-makernote-prefix-correlation (Partial #949):
        # 43 variable-size public inputs match 8*IP[0x0653]-1 initial zeros.
        # Literal metadata associations specify no tag meanings, framing,
        # value assembly or variant assignment (V2 S1.7/G4).
        # 2026-12-05--mszyndel--controlled-highres-k6-budget (#1060, verified
        # by ...-controlled-highres-k6-budget-independent, which also finds the
        # budget positive on public 7267 and 7801): twelve controlled raws lack the minimum seven bits
        # per reported site for fixed k6, one-word-per-site coding with
        # twelve-zero escapes carrying 12/14 raw bits. The conditional bound
        # specifies neither actual k, adaptation, physical mapping nor a codec
        # (V2 S1.8/G1/G3/G4; V1 G6).
        # 2026-12-05--mszyndel--controlled-field-0654-variation (#1065, verified
        # by the ...-variation-independent finding): literal 0x0654 varies within each recorded bit-depth
        # group; all twelve ORF/ORI values differ. Its role and causation
        # remain unknown (V2 S1.7/G4).
        # 2026-12-05--Hrt-Htk--controlled-highres-bit-depth-prefix (Partial #949):
        # twelve new controlled public raws repeat the literal relations;
        # three 14-bit-setting ORFs have 47 zeros below 6.967 bits/stored site.
        # Stored width changes too. No codec or causal tag meaning follows.
        # 2026-12-11--Hrt-Htk--om5ii-maker-prefix-extension (Partial #949):
        # two further OM-5 Mark II files retain 39 zeros and literal 0x0653=5.
        # Neither adds a 47-zero case or establishes causation (V2 S1.7/G4).
        # 2026-12-11--Hrt-Htk--public-cohort-maker-prefix-association (Partial #949):
        # the 39/12/5 and 47/14/6 combinations hold on all 87 variable-size
        # public raw.pixls.us files in the pinned cohort (V2 G4).
        # 2026-12-11--Hrt-Htk--public-imageprocessing-vector (Partial #949):
        # the fixed literal ImageProcessing vector matches on all 87.
        # 2026-12-22--Hrt-Htk--makernote-block-and-prefix-public-cohort (closes #949):
        # on all 104 public raw.pixls.us files the block and prefix relations hold
        # on 87/87 variable-size payloads. Literal associations only (V2 S1.7/G4).
        # 2026-11-25--radialmonster--legacy-exterior-declarations-reproduction
        # (#984, independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--legacy-exterior-declarations-reproduction-independent):
        # reached outer declarations do not overlap the fixed 36-byte legacy
        # exterior intervals on 1800, 2878, 3540, and extensions E-400 2151 and E-330 3624.
        # Ownership and private layout remain unknown.
        # 2026-11-25--radialmonster--legacy-block-bases-reproduction (#982,
        # independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--legacy-block-bases-reproduction-independent):
        # both fixed envelope hypotheses fail on five legacy inputs (1800, 2878,
        # 3540, 2151, 3624) with a 36-byte absolute 0x2050 overshoot. Actual
        # base and inner layout remain unknown (V0 S1.7, V2 G4).
        # 2026-11-24--mszyndel--legacy-maker-top-byte-blocks (#964, independently
        # reproduced by @ruedbi in
        # 2026-12-15--mszyndel--legacy-maker-top-byte-blocks-independent): legacy
        # 2040/2050 entries may be UNDEFINED blocks, not modern IFD pointers.
        # 2026-11-25--radialmonster--legacy-e300-identity-correction (#977,
        # independently reproduced by @ruedbi in
        # 2026-12-15--radialmonster--legacy-e300-identity-correction-independent)
        # corrects the model label for ID 2878 to E-300.
        # Their internal fields and geometry remain unknown (V0 S1.7/V2 G4).
        # 2026-11-20--mszyndel--declared-strip-starts (#829): independent
        # reproduction 2026-11-20--mszyndel--declared-strip-starts-independent-reproduction
        # matched all twelve published rows. The independent
        # TIFF extraction agrees on all twelve tested declared strips; the
        # four 47-zero prefixes are not introduced by this locator. In-strip
        # header/padding and coded-sample boundaries remain open (V2 S1.6/G4).
        # 2026-11-20--radialmonster--direct-byte-block-choice-tag-inventory
        # reports zero exact-size BYTE candidates in visited IFDs on four
        # public files. Private MakerNotes and coded boundaries remain open (V1 G11).
        # F_FLAT_PRED31 (Partial for #31): bounded controlled-flat grids have
        # zero passes under assumed raster/value/anchor, with range stops
        # reported separately; this is not a physical predictor (V1 G2).
        # F_PRED31 (Partial for #31): a fixed 11-reading x 9-predictor probe
        # finds no cross-file preview-luma transfer on E-M1 Mark III 3800/3801
        # and OM-5 6343; it specifies no predictor, values or decode step (V1 G2).
        # 2026-12-14--radialmonster--med-predictor-negative-six-bodies (Partial
        # for #31, independently verified by @ruedbi): fixed MED with zz32,
        # sig0_32 and sig0 over 156 nominal rows falls below its four-shuffle
        # mean in 18/24 combinations across eight public CC0 files from six
        # bodies (remaining z +0.27 to +1.38); no predictor or decode (V1 G2).
        # F_RUN31 (Partial for #31): a plain per-row running-sum test on five
        # public files stays inside a predeclared 0.5..1.5 within-row-null band
        # in 15/15 cells; it specifies no values, predictor or decode (V1 G2).
        # 2026-11-20--radialmonster--two-suffix-phrase-phase-comparisons
        # (independently reproduced and extended to 1993/5283/6343/8549 by
        # @ruedbi in
        # 2026-12-15--radialmonster--two-suffix-phrase-phase-comparisons-independent, #852):
        # the W/2W phase pattern varies by file. Physical framing remains open.
        # 2026-12-11--radialmonster--frozen-context-e-m1iii-high-res-depth (Partial #332):
        # frozen order 8 beats O0 and literal in all 22 High Res windows.
        # 2026-12-14--radialmonster--em1iii-and-three-body-depth-grids (Partial
        # #332): 13-offset 0..3 MiB grids give 13/39 wins on E-M1 Mark III
        # (localized 1.5..3.0 MiB bands) and 13/39 across 3588/6343/8549 (13/13,
        # 0/13, 0/13; 0/78 shuffles); no codec or decode step follows (V1 S1.18).
        # F_CONTEXT (Partial for #332): order-8 predictive structure reproduces on
        # a named unassigned four-file cohort, but is not an identified codec or
        # reconstruction (V1 S1.18).
        # 2026-10-27--mtakemoto--rice-counts-public-files (Partial for #339):
        # candidate Rice counts on unassigned files specify no codec or pixel map
        # (V1 S1.8).
        # 2026-10-27--mtakemoto--zlib-public-prefix-reproduction (Partial for
        # #339): unassigned prefix recompression sizes specify no codec (V1 S1.8).
        # 2026-10-27--mtakemoto--public-container-screen-reproduction (Partial
        # for #339): bounded unassigned format hits do not establish framing
        # or a decode step (V1 S1.8).
        # 2026-10-27--mtakemoto--controlled-container-screen (Partial for
        # #339): bounded hit counts reproduce on controlled files and 1993;
        # signature counts are descriptive, not codec evidence (V1 S1.8).
        # 2026-10-27--radialmonster--rice-boundary-reproduction (#574):
        # literal shared endpoints do not establish a code or framing (V1 S1.8).
        # 2026-12-14--mtakemoto--public-k4-k5-rice-boundary-comparison (Partial
        # for #339): uncapped 3 MB k=4 vs k=5 prefix boundary comparisons on ten
        # public files and matched shuffles give low endpoint coincidence and
        # little discrimination; no framing or decode follows (V1 S1.8).
        # 2026-10-27--mtakemoto--remaining-public-recompression (Partial for
        # #339): public prefix ratios reproduce; sizes do not identify a codec
        # (V1 S1.8).
        # 2026-10-27--mtakemoto--controlled-flat-recompression (Partial for
        # #339): controlled-file prefix ratios reproduce; sizes do not identify
        # a codec (V1 S1.8).
        # 2026-11-24--radialmonster--white-repeat-independent-reproduction:
        # @mszyndel matches all #864 fit costs and 14 records; new dark and
        # larger windows extend literal costs, not camera syntax (V1 S1.8).
        # 2026-11-20--radialmonster--white-payload-literal-repeat-description:
        # charged six-bit repeat description covers a white strip (V1 S1.8).
        # 2026-11-20--radialmonster--six-bit-repeat-width-ambiguity:
        # both literal widths fit the ideal repeat at different phases.
        # Independently reproduced by @mszyndel in
        # 2026-12-09--radialmonster--six-bit-width-independent-reproduction:
        # a separate literal parser matches all 2880 original trajectories;
        # exhaustive length-eight templates extend synthetic cycle counts.
        # Shared grammar assumptions establish no camera syntax (V1 S1.8).
        # 2026-10-27--mtakemoto--controlled-flat-family-counts (Partial for
        # #339): candidate counts reproduce on three public controlled files;
        # the separate 7797 extension is busy, not a flat or a codec result.
        # 2026-10-27--mtakemoto--public-code-family-counts (Partial for #339):
        # unassigned candidate counts establish no codec or pixel mapping (V1 S1.8).
        # 2026-10-27--radialmonster--body-label-holdout-reproduction (#329,
        # independently reproduced and extended to 17 files / 7 bodies by
        # @ruedbi in
        # 2026-12-15--radialmonster--body-label-holdout-reproduction-independent):
        # a file-cohort label diagnostic is not variant, capture-independent
        # validation or a decode step (V1 S1.22, G6).
        # F_CONTEXT_TRANSFER (Partial for #362): the OM-5 6343 loss against
        # order 0 reproduces, while 6344 reverses it in two windows; both
        # remain unassigned and specify no codec or reconstruction (V1 S1.18).
        # 2026-12-11--radialmonster--om5ii-prefix-stride-cloud (Partial #144):
        # three prefix maxima differ and do not establish physical rows (V1 S1.10).
        # 2026-12-11--mszyndel--frozen-context-om5-two-file-extension (Partial #362):
        # 6345 loses and 6346 beats order 0 at both offsets. These are predictive
        # costs, not an identified codec (V1 S1.18).
        # 2026-12-14--mszyndel--frozen-context-order-sweep-and-order1-transfer
        # (Partial for #362): 16-window order 0..8 sweep and 24-window fixed
        # order-1 validation show non-uniform cross-body transfer (11/24 real
        # wins, 0/24 shuffles) and specify no codec or decode step (V1 S1.18).
        # 2026-10-27--radialmonster--frozen-context-six-file-reproduction (#541,
        # independently reproduced and extended to 3588/7263/7796 by @ruedbi in
        # 2026-12-15--radialmonster--frozen-context-six-file-reproduction-independent):
        # selected unassigned-file scores vary and specify no codec (V1 S1.18).
        # 2026-10-27--radialmonster--context-scalar-grid-reproduction (#545,
        # independently reproduced and extended to 3588/7262/8549 by @ruedbi in
        # 2026-12-15--radialmonster--context-scalar-grid-reproduction-independent):
        # bounded calibration scores specify no codec or decode (V1 S1.18).
        # F_OM1_GRID (Partial for #338): a parity-dependent suffix-lag pattern
        # repeats on two own OM-1 Mark II flat captures; it is unassigned token-index
        # evidence, not a physical CFA map, predictor, or decode step (V1 S1.19).
        # F_OM1_GRID_EVEN (Partial for #338): one of five additional evenly lit
        # OM-1 Mark II flats repeats lag parity; the other four and strong site-table
        # suffix concentration do not. Unassigned token-index evidence only (V1 S1.21).
        # F_OM1_DARK (Partial for #338): same-colour offset signs repeat on four
        # own lens-cap captures from two bodies and two sensitivity settings; this
        # does not identify a predictor, values or a decode step (V1 S1.20).
        # F_EM5_DARK_SIGN (#561), independently reproduced by
        # 2026-11-13--radialmonster--em5-dark-sign-independent-reproduction:
        # six public E-M5 Mark II dark files retain four token-offset signs in
        # 4M, 8M and 12M prefixes. Shared parser/locator/shuffle and the same
        # captures establish no physical rows, CFA or predictor (V1 S1.21).
        # F_WHITE_PARITY (#555): one white-file nominal profile has zero opposing
        # eligible blocks; one whole-stream block is low-information and excluded.
        # It does not establish physical rows (V1 S1.21).
        # F_OM3_FLAT (Partial for #338): seven public OM-3 controlled files
        # reproduce their 4M-token grids and retain patterns at 8M, using the
        # same captures; token coordinates do not establish a pixel map.
        # F_OM3_DARK_PUBLIC (Partial for #338): two further public OM-3 dark
        # captures reproduce the four declared 4M-token offset signs; this is
        # still token-index evidence, not physical rows, a CFA map or predictor.
        # 2026-11-17--radialmonster--fixed-rice-serialization-contracts (#799):
        # fixed whole-strip Rice contract failures do not isolate serialization
        # or establish framing or a codec (V1 G11).
        # Independently reproduced by @mszyndel in
        # 2026-11-20--radialmonster--rice-serialization-independent-reproduction:
        # all four reports match; predeclared PB040038 gives the same full-contract
        # failures. Shared parser/locator and studied captures do not identify framing.
        # 2026-11-17--radialmonster--learned-suffix-table-vertical-shifts (#803):
        # finite circular-shift results do not establish physical registration.
        # 2026-11-20--radialmonster--learned-suffix-table-horizontal-shifts (#840):
        # the declared horizontal shift loses on four fixed candidate grids;
        # physical registration remains open (V1 S1.11/G3).
        # 2026-11-20--radialmonster--synthetic-suffix-width-closure-ambiguity (#844):
        # synthetic count and endpoint ties leave camera polarity and width open (V1 G8/G9).
        # Independently reproduced by @mszyndel in
        # 2026-12-10--radialmonster--synthetic-width-independent-reproduction:
        # all original endpoints, q counts and tails match; longer repeats
        # and two new byte strings extend the same synthetic examples.
        # Camera framing and the historical row measure remain open.
        # 2026-12-22--mszyndel--two-lane-adaptive-framing-word-count (#1378):
        # a two-lane adaptive grammar consumes exactly W x H words on 142 public
        # files. Framing only; side bits, values and predictor remain open.
        if compressed:
            # F_TWO_LANE: word framing. F_COMPRESSED: difference, state and predictor.
            from compressed_decode import decode_rows
            with open(path, "rb") as f:
                payload = p.read(f, 0, p.nbytes)
            lo, hi, digest = compressed_aggregates(lambda on_row: decode_rows(payload, w, h, on_row))
            r.update(variant="compressed", status="self-verified rules (#1414); no independent reference", min=lo, max=hi, output_sha256=digest)
            r["notes"].append("compressed decode by %s and %s; no independent reference exists" % (F_TWO_LANE, F_COMPRESSED))
            return r
        r.update(variant="compressed", status=(
            'not yet specified (framing and value assembly remain open; verified #1378 two-lane W x H word count; unassigned #338/#561 dark offsets, independently reproduced #734 fixed-period control and #757 local suffix balance and #765 conditional ordering and #777 free-anchor constraints and #781 matched boundaries and #788 origin sensitivity and #792 common phase and independently reproduced #799 whole-strip contracts and #803 table shifts and '
            '#807 A15 candidate and #1079 previous-coded-value contract'
            ' and independently reproduced #829 declared-strip audit and #840 horizontal shifts and '
            'independently reproduced #844 synthetic width controls'
            ' and #848 nominal 2W gains and #852 two-suffix phrase phases and #856 bridge scale ratios and #860 common-end coalescence and independently reproduced #864 white literal repeat description and '
            'independently reproduced #868 synthetic width ambiguity'
            ' and independently reproduced #1130 bit-64 counts with ORI count/end counterexample'
            ' and independently reproduced #1118 stored-order level-tag arithmetic'
            ' and independently reproduced #1179 single-width repair counts and E-M5 II extension'
            ' and independently reproduced #1237 closure recurrence and anchor sensitivity'
            ' and independently reproduced #1242 overlap boundary support with disjoint ORI controls'
            ' and reproduced #1414 horizontal crop checks, fixed comparisons and highlight counts (three TG-7 alternatives retain over half)'
            ' and independently reproduced #1257 conditional clamp and wrap limits'
            ' and #1112 startup-only long-zero-run and #1115 post-prefix control verification and #1118 OM-3 level-tag arithmetic and #1121 local lookahead ambiguity and #1124 exact motif rejoin conditions and #1127 local width-phase ambiguity and #1130 one-file bit-64 count and #1133 ORI motif column drift and #1136 signed motif-gap accounting and #1139 localized ORI preview contrast and #1143 regional ORI row-offset sensitivity and #1147 raw motif overlap-phase chains and #1150 local motif pitch and #1154 fixed motif width-switch accounting and #1159 High Res escape-width limits and #1163 shifted-k4 white rejoins and #1167 separated +2 motif steps and #1171 recurring dark word ordinals and #1175 dark/white width contrast and #1179 single-width repair ambiguity and #1183 source-only motif receiver chains and #1186 cross-body motif receiver count controls and #1189 OM-3 ORI receiver chain transfer and #1193 OM-3 ORI receiver phase controls and #1197 half-pitch receiver support and #1201 continuous OM-3 strip accounting and #1205 literal motif head rejoins and #1209 motif-head candidate-value tradeoff and #1213 independently reproduced motif-head candidate predictor states and #1222/#1225 independently reproduced corrected candidate rounding drift and #1229 independently reproduced cross-capture donor mean transfer and #1232 independently reproduced donor and order controls and #1237 candidate closure recurrence and #1242 overlapping motif boundaries and #1247 independently reproduced nearest-boundary counts with transfer limits and #1252 cross-mode projection limits and #1257 fixed clamp limits and #87 public byte-boundary tail reference and #332 E-M1 Mark III High Res depth grids and #351 six-file nominal luma shift controls and #318 five-body metadata rank and #876 cross-body table transfer and #880 High Res vertical comparison and #886 fixed-support side-peak control and #892 suffix profile comparison and #896 cross-preview specificity and #900 direct BYTE tag inventory and #903 literal MakerNote values and #907 outer preview declaration audit and #912 MakerNote preview length correspondence and #916 MakerNote JPEG locator and #920 independently reproduced metadata-first JPEG locator and #924 locator cohort and #928 external boundary audit and #938 leading OM SYSTEM preview locator and #946 combined preview cohort and #933 V0 geometry inventory and #944 V0 MakerNote geometry and the eight-file #1083 conditional OM-3 tail check and additional public candidate-boundary, prefix-null and metadata comparisons and validated #144 prefix stride and #362 frozen context extensions and independently reproduced #949 literal prefix correlations with controlled bit-depth captures and the 87-file public startup and ImageProcessing cohort and #1065 controlled literal field variation and #1060 conditional fixed-k6 minimum-bit-budget exclusion and #951 flat selected-boundary limits and #958 literal group-border fields and #964 legacy top blocks with #977 identity correction and #982 legacy base tests and #984 exterior declaration audit and #961 dark/calm field statistics and exact white constant class and #972 q-stratum accounting and #1011 partner permutation and #1015 predictor-range controls and #1019 H-bridge comparisons and '
            'independently reproduced #976 motif-interior comparisons'
            ' and #988 white all-edge outcomes and #990 escape-support limits and independently reproduced #1007 E-M5 escape comparison and #1023 motif lattices and #1063 wider literal motif alignment and independently reproduced #1051 motif-block tables (Partial; same-column phase identity excluded) and #1039 candidate byte phases and #1035 alternate phase limits and #1031 fixed phase limits and independently reproduced #1027 fixed edge budgets and #974 stride-head sensitivity and #980 OM-1 Mark II shifts specify no codec or physical rows)'
        ))
        r["notes"].append("compressed payload (%s bits per pixel); no decoder or padding rule is specified yet; suffix associations do not specify values, see specs/V1.md S1.1-S1.2, S1.7-S1.57, S2.3, G2, specs/V2.md S1.1-S1.2 and ROADMAP.md" % sig["bpp"])
        return r
    packing = sc
    # 2026-10-27--radialmonster--whole-frame-unit-order-reproduction (#538,
    # independently reproduced by @ruedbi across all five CC0 packed-12.8 files in
    # 2026-12-15--radialmonster--whole-frame-unit-order-reproduction-independent):
    # a whole-frame smoothness comparison does not establish physical pixel order
    # or change unpacking (V0 G4).
    r.update(variant="V0", packing=packing, status=STATUS[packing])
    rb = row_bytes(packing, w)
    if not p.in_file:
        raise NotSpecified("a strip lies outside the file")
    if order is not None and order not in ORDERS[packing]:
        raise NotSpecified("order %r is not defined for %s (choose from %s)" % (order, packing, ", ".join(ORDERS[packing])))
    if layout is not None and layout not in LAYOUTS:
        raise NotSpecified("row layout %r is not defined (choose from %s)" % (layout, ", ".join(LAYOUTS)))
    digest = hashlib.sha256()
    lo, hi, bad, smooth_n, pad = 1 << 30, -1, 0, 0, 0
    # out of range: a value above 4095 for packed-12 and packed-12.8 (12-bit data); for packed-16
    # (F_PACKED16: 12-bit value << 4) a word with any of its low 4 bits set
    with open(path, "rb") as f:
        margin = None
        if order is None:
            order, margin = detect_order(f, p, packing, w, h, rb)
        layout_margin = None
        if layout is None:
            layout, layout_margin = detect_layout(f, p, packing, order, w, h, rb)
        sink = None if output is None else open(output, "xb")
        if sink:
            sink.write(b"P5\n%d %d\n65535\n" % (w, h))
        for y in range(h):
            row, pd = unpack_row(packing, order, p.read(f, stored_row(y, h, layout) * rb, rb), w)
            pad += pd
            lo, hi = min(lo, min(row)), max(hi, max(row))
            if packing == "packed-16":
                bad += sum(1 for v in row if v & 15)
            else:
                bad += sum(map((4095).__lt__, row))
            smooth_n += sum(map(abs, map(operator.sub, row[2:], row[:-2])))   # same-colour neighbour two columns left
            if sink:
                sink.write(pgm_row(row))
            if sys.byteorder == "big":
                row.byteswap()
            digest.update(row.tobytes())           # little-endian uint16, row-major
        if sink:
            sink.close()
    consumed = rb * h
    r.update(order=order, order_margin=margin, row_layout=layout, layout_margin=layout_margin, consumed_bytes=consumed, consumed_bits=consumed * 8,
             exact_end=(consumed == p.nbytes), min=lo, max=hi, out_of_range=bad,
             smooth=smooth_n / (h * (w - 2)), output_sha256=digest.hexdigest(),
             pad_nonzero=pad if packing == "packed-12.8" else "")
    if packing == "packed-12.8" and pad:
        r["notes"].append("%d group padding bytes are not zero (finding for lead #70 found zero)" % pad)
    if packing == "packed-16":
        r["notes"].append("layout is %s" % STATUS[packing])
    elif packing != "packed-12":
        r["notes"].append("layout is %s; pixel order inside a unit is undecided" % STATUS[packing])
    else:
        r["notes"].append("pixel order inside a two-pixel unit is undecided by the evidence")
    if layout == "two-field":
        r["notes"].append("rows are stored as two fields (even image rows, then odd rows); cohort evidence verified (%s and %s, partial); general layout selection remains UNVERIFIED" % (F_ROWLAYOUT, F_ROWLAYOUT_FULL_WIDTH))
    if packing == "packed-16":
        r["notes"].append("values are the stored 16-bit words (not shifted); out_of_range counts words with a low-4-bit set")
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 epilog="Aggregates on stdout. Nothing is written to disk unless --output is given.")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--compressed", action="store_true",
                    help="decode compressed payloads (self-verified rules; up to minutes per large file)")
    ap.add_argument("--order", help="force the order instead of detecting it: packed-12 plain|word4-reversed, "
                                    "packed-16 le|be (packed-12.8 has one)")
    ap.add_argument("--layout", choices=LAYOUTS, help="force the row layout instead of detecting it")
    ap.add_argument("--output", metavar="FILE.pgm",
                    help="also write the values of one uncompressed file as a 16-bit PGM (raw sensor values: "
                         "no black level, colour or demosaic); an existing file is not overwritten")
    a = ap.parse_args(argv)
    if a.output and len(a.files) != 1:
        ap.error("--output takes exactly one input file")
    code = 0
    for path in a.files:
        try:
            r = decode_file(path, a.order, a.layout, a.compressed, a.output)
        except (NotSpecified, ValueError, struct.error, OSError) as exc:
            print("== %s\nerror: %s" % (os.path.basename(path), exc))
            code = 1
            continue
        print("== %s" % r["file"])
        for k in ("sha256", "model", "header", "variant", "packing", "status", "order", "order_margin", "row_layout", "layout_margin",
                  "width", "height", "payload_offset", "payload_bytes", "strips", "strip_gaps", "consumed_bytes", "exact_end",
                  "min", "max", "out_of_range", "smooth", "pad_nonzero", "output_sha256"):
            v = r.get(k, "")
            if v == "" or v is None:
                continue
            print("%-14s %s" % (k, ("%.4f" % v) if isinstance(v, float) else v))
        for n in r["notes"]:
            print("note           %s" % n)
    return code


if __name__ == "__main__":
    sys.exit(main())
