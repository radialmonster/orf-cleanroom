"""Measure shifted k4 departures from a frozen six-bit clock on CC0 OM-3 bands.

Each interval uses two literal motif anchors. Start the candidate walk one bit
before the first motif and bound it one bit before the next motif. Separately
count literal ones on the unshifted six-bit clock in the fixed interior.
A rejoin requires a shared shifted-clock start following a missing clock start.
These clocks describe bit positions and candidate counts.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from fixed_motif_edge_budget import PHASES, SAMPLES, motif
from strip_start_audit import independent_strips, startup_zeros

DEFAULT_BANDS = ((186, 360), (360, 537))
TRIM = 36


def trace(bits, width, trim):
    interior_start = trim * 6
    interior_end = (width - trim) * 6
    literal_sites = bits[interior_start + 1:interior_end:6]
    matched = Counter()
    rejoins = Counter()
    quotients = Counter()
    two_step_lengths = Counter()
    at = words = 0
    older_length = previous_length = None
    previous_grid = previous_word = None
    while at < len(bits):
        end = word_end(bits, at, 4)
        if end is None:
            break
        length = end - at
        if interior_start <= at < interior_end:
            quotients[12 if length == 24 else length - 5] += 1
            grid, remainder = divmod(at, 6)
            if remainder == 0:
                matched[bits[at]] += 1
                if previous_grid is not None and grid > previous_grid + 1:
                    gap = grid - previous_grid
                    delta = words - previous_word - gap
                    rejoins[gap, delta] += 1
                    if gap == 2 and delta == 0:
                        two_step_lengths[older_length, previous_length] += 1
                previous_grid, previous_word = grid, words
        older_length, previous_length = previous_length, length
        at = end
        words += 1
    return {
        "residual": len(bits) - at, "word_surplus": words - width,
        "sites": len(literal_sites), "ones": literal_sites.count("1"),
        "matched": matched, "rejoins": rejoins, "quotients": quotients,
        "two_step_lengths": two_step_lengths,
    }


def analyze(payload, width, height, phase, start_row, stop_row):
    if not 0 <= start_row < stop_row < height or width <= TRIM * 2:
        raise ValueError("invalid interior or row window")
    pitch = 6 * width + 12
    residuals = Counter()
    matched = Counter()
    rejoins = Counter()
    quotients = Counter()
    two_step_lengths = Counter()
    sites = ones = 0
    for row in range(start_row, stop_row):
        first = 40 + phase + row * pitch
        second = first + pitch
        if second + 48 > len(payload) * 8 or not all(motif(payload, p) for p in (first, second)):
            raise ValueError(f"missing fixed motif for candidate interval {row}")
        shifted = first - 1
        last = second - 1
        base = shifted // 8
        text = "".join(OCTETS[b] for b in payload[base:(last + 7) // 8])
        bits = text[shifted - base * 8:last - base * 8]
        result = trace(bits, width, TRIM)
        sites += result["sites"]
        ones += result["ones"]
        residuals[result["residual"], result["word_surplus"]] += 1
        matched.update(result["matched"])
        rejoins.update(result["rejoins"])
        quotients.update(result["quotients"])
        two_step_lengths.update(result["two_step_lengths"])
    return {
        "rows": [start_row, stop_row], "literal_sites": sites, "literal_ones": ones,
        "shifted_clock_starts_by_bit": matched,
        "shifted_word_quotients": quotients,
        "shifted_residual_bits_word_surplus_intervals": [
            [residual, delta, count] for (residual, delta), count in sorted(residuals.items())
        ],
        "two_step_equal_count_rejoin_word_lengths": [
            [first, second, count] for (first, second), count in sorted(two_step_lengths.items())
        ],
        "rejoin_six_bit_steps_word_surplus_events": [
            [steps, delta, count] for (steps, delta), count in sorted(rejoins.items())
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", nargs=2, action="append", required=True, metavar=("NAME", "FILE"))
    parser.add_argument("--rows", nargs=2, type=int, action="append", metavar=("FIRST", "STOP"),
                        help="override the default two half-open candidate interval windows")
    parser.add_argument("--phase", type=int, help="use a previously published phase for one sample")
    args = parser.parse_args()
    if args.phase is not None and (len(args.sample) != 1 or not 0 <= args.phase < 31332):
        parser.error("a phase override needs one sample and a phase in [0, 31332)")
    for name, filename in args.sample:
        if name not in PHASES:
            parser.error("sample must have a frozen literal phase")
        data = Path(filename).read_bytes()
        if sha256(data).hexdigest() != SAMPLES[name]:
            raise ValueError("public sample SHA-256 mismatch")
        geometry, payload = independent_strips(data)
        if (geometry["width"], geometry["height"]) != (5220, 3912) or startup_zeros(payload) != 39:
            raise ValueError("unexpected geometry or literal marker")
        phase = PHASES[name] if args.phase is None else args.phase
        bands = [analyze(payload, 5220, 3912, phase, first, stop)
                 for first, stop in args.rows or DEFAULT_BANDS]
        print(json.dumps({"sample": name, "sha256": SAMPLES[name], "phase": phase, "bands": bands}, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
