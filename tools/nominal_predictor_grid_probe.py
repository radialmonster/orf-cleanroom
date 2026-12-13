"""Audit fixed predictors on nominal blocks from an exact shared motif chain.

Assemble the existing #961 candidate residual field after the head readings
rejoin. Reconstruct bounded arrays with zero boundaries using candidate
same-parity left and upper neighbors, then report interior aggregate statistics.
A fixed even-column rotation within each residual row is the comparison.
"""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS
from motif_head_predictor_probe import (
    predict_floor_mean, predict_left, predict_median_gradient,
)
from motif_head_value_probe import assemble_window, ordinary_suffixes, shared_early_receivers
from motif_receiver_chains import earliest_longest_chain, independent_strips, startup_zeros


COLUMNS = 64
SOURCE_ORDINAL = 64
CHAIN_NODE_LIMIT = 256
MARGIN = 8
DRIFT_BAND = 4


def predict_ceil_mean(left, up, up_left):
    return (left + up + 1) // 2


def predict_unrounded_mean(left, up, up_left):
    return (left + up) / 2


MODELS = {
    "left": predict_left,
    "floor_mean": predict_floor_mean,
    "ceil_mean": predict_ceil_mean,
    "unrounded_mean": predict_unrounded_mean,
    "median_gradient": predict_median_gradient,
}


def reconstruct(residuals, predictor):
    output = []
    for y, row in enumerate(residuals):
        current = []
        above = output[y - 2] if y >= 2 else [0] * len(row)
        for x, residual in enumerate(row):
            left = current[x - 2] if x >= 2 else 0
            up_left = above[x - 2] if x >= 2 else 0
            current.append(residual + predictor(left, above[x], up_left))
        output.append(current)
    return output


def rotate_rows(residuals):
    result = []
    for row_index, row in enumerate(residuals):
        offset = 2 * ((7 * row_index + 3) % (len(row) // 2))
        result.append(row[offset:] + row[:offset])
    return result


def correlation(pairs):
    n = len(pairs)
    u, v = (sum(pair[i] for pair in pairs) / n for i in (0, 1))
    numerator = sum((a - u) * (b - v) for a, b in pairs)
    denominator = math.sqrt(sum((a - u) ** 2 for a, _ in pairs) *
                            sum((b - v) ** 2 for _, b in pairs))
    return numerator / denominator if denominator else None


def summarize(block):
    rows, cols = len(block), len(block[0])
    interior = [block[y][x] for y in range(MARGIN, rows) for x in range(MARGIN, cols)]
    mean = sum(interior) / len(interior)
    horizontal = [(block[y][x], block[y][x + 2])
                  for y in range(MARGIN, rows) for x in range(MARGIN, cols - 2)]
    vertical = [(block[y][x], block[y + 2][x])
                for y in range(MARGIN, rows - 2) for x in range(MARGIN, cols)]
    band_area = DRIFT_BAND * (cols - MARGIN)
    top = sum(sum(row[MARGIN:]) for row in block[MARGIN:MARGIN + DRIFT_BAND]) / band_area
    bottom = sum(sum(row[MARGIN:]) for row in block[-DRIFT_BAND:]) / band_area
    return {
        "mean": mean,
        "sd": math.sqrt(sum((x - mean) ** 2 for x in interior) / len(interior)),
        "horizontal_lag_2": correlation(horizontal),
        "vertical_lag_2": correlation(vertical),
        "vertical_mean_drift": bottom - top,
        "range": max(interior) - min(interior),
    }


def candidate_block(bits, sources):
    residuals = []
    words = SOURCE_ORDINAL + COLUMNS + 1
    for source in sources:
        suffixes = ordinary_suffixes(bits, source, words)
        values = suffixes[SOURCE_ORDINAL:]
        if len(values) != COLUMNS + 1 or None in values:
            return None
        residuals.append(assemble_window(values, values))
    return residuals


def grid_chain(payload, width, origin):
    bits = "".join(OCTETS[byte] for byte in payload)
    _, edges = shared_early_receivers(payload, width, origin, bits)
    return bits, earliest_longest_chain(dict(edges))


def measure(payload, width, origin, rows):
    bits, chain = grid_chain(payload, width, origin)
    reports = []
    proposed = min(len(chain), CHAIN_NODE_LIMIT) // rows
    for index in range(proposed):
        residuals = candidate_block(bits, chain[index * rows:(index + 1) * rows])
        if residuals is None:
            continue
        control = rotate_rows(residuals)
        report = {"block": index, "residuals": summarize(residuals)}
        for label, model in MODELS.items():
            report[label] = summarize(reconstruct(residuals, model))
            report[f"{label}_rotated"] = summarize(reconstruct(control, model))
        reports.append(report)
    return {
        "shared_chain_edges": max(0, len(chain) - 1),
        "rows": rows,
        "columns": COLUMNS,
        "source_ordinal": SOURCE_ORDINAL,
        "proposed_blocks": proposed,
        "complete_blocks": len(reports),
        "blocks": reports,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, action="append", required=True, metavar=("NAME", "FILE"))
    parser.add_argument("--rows", type=int, choices=(32, 64), default=32,
                        help="fixed block depth; at most 256 chain nodes are examined")
    args = parser.parse_args()
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = records.get(name)
        if record is None or record["licence"] != "CC0":
            parser.error("sample must have retained public CC0 provenance")
        raw = Path(filename).read_bytes()
        digest = sha256(raw).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("public sample SHA-256 mismatch")
        geometry, payload = independent_strips(raw)
        width, zeros = geometry["width"], startup_zeros(payload)
        if width <= SOURCE_ORDINAL + COLUMNS or zeros not in (39, 47):
            raise ValueError("unexpected width or literal marker")
        print(json.dumps({"sample": name, "sha256": digest, "width": width,
                          **measure(payload, width, zeros + 1, args.rows)},
                         sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
