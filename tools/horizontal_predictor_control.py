"""Test fixed clamp/wrap controls for the #961 candidate residual field.

Use same-parity horizontal or median-gradient prediction on the nominal
interior. The default band is rows 20–599, columns 20 through W−21.
Summarize both residual polarities and three fixed initializations.
The output contains aggregate codes and counts only.
"""
import argparse
from array import array
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from statistics import median
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_head_predictor_probe import predict_left, predict_median_gradient
from orf_active_area import maker_note, olympus_tags
from strip_start_audit import independent_strips, startup_zeros
from value_field_independent_audit import assembled, parse


TOP = 20
BOTTOM = 600
MARGIN = 20
MAX_CODE = 4095
PREDICTORS = {"left": predict_left, "median-gradient": predict_median_gradient}


def summarize(values):
    count = sum(values.values())
    return {"count": count, "zero": values[0], "4095": values[MAX_CODE],
            "mean": sum(code * frequency for code, frequency in values.items()) / count
            if count else None, "occupied": len(values)}


def quantiles(values):
    count = sum(values.values())
    cumulative = 0
    ranks = iter((label, (count * percentile + 99) // 100)
                 for label, percentile in (("p05", 5), ("p50", 50), ("p95", 95)))
    target = next(ranks, None)
    report = {}
    for code, frequency in sorted(values.items()):
        cumulative += frequency
        while target and cumulative >= target[1]:
            report[target[0]] = code
            target = next(ranks, None)
        if target is None:
            break
    return report


def evaluate(rows, seed, sign, *, wrap=False, predictor=predict_left):
    full = [Counter(), Counter()]
    later = [Counter(), Counter()]
    checkerboard = [Counter(), Counter()]
    midpoint = len(rows[0]) // 2
    history = [[seed] * (len(rows[0]) + 2) for _ in range(2)]
    for row_number, residuals in enumerate(rows, TOP):
        above = history[row_number % 2]
        current = [seed, seed]
        for column, residual in enumerate(residuals):
            parity = column % 2
            value = predictor(current[column], above[column + 2], above[column]) + sign * residual
            if wrap:
                value &= MAX_CODE
            else:
                value = max(0, min(MAX_CODE, value))
            current.append(value)
            full[parity][value] += 1
            if column >= midpoint:
                later[parity][value] += 1
                checkerboard[(row_number + MARGIN + column) % 2][value] += 1
        history[row_number % 2] = current
    report = {"full": [summarize(h) for h in full],
              "later": [summarize(h) for h in later],
              "later_checkerboard": [summarize(h) for h in checkerboard]}
    if predictor != predict_left:
        report["later_checkerboard_quantiles"] = [quantiles(h) for h in checkerboard]
    return report


def measure(data, wrap, stop_row, predictor):
    info, payload = independent_strips(data)
    width, height = info["width"], info["height"]
    if width <= 2 * MARGIN or height <= stop_row or startup_zeros(payload) != 39:
        raise ValueError("fixed-row test needs a supported 39-zero payload and interior")
    words, error = parse(payload, (stop_row + 1) * width)
    if error:
        raise ValueError(error)
    rows = []
    for y in range(TOP, stop_row):
        start = y * width + MARGIN
        stop = (y + 1) * width - MARGIN
        suffixes = words[start:stop + 1]
        if -1 in suffixes:
            raise ValueError("clamp/wrap test requires complete ordinary interior support")
        rows.append(array("b", (assembled(a, b) for a, b in zip(suffixes, suffixes[1:]))))
    blob = maker_note(data)
    tags = olympus_tags(blob).get("image_processing", {}) if blob else {}
    seeds = {"zero": 0}
    for tag in (0x0606, 0x0600):
        entry = tags.get(tag)
        if entry is None or entry[:2] != (3, 4) or not entry[3]:
            raise ValueError(f"required literal ImageProcessing tag {tag:04x} missing")
        seeds[f"{tag:04x}"] = int(median(entry[3]))
    return {"seeds": seeds, "measurements": {
        f"{sign:+d}/{name}": evaluate(rows, seed, sign, wrap=wrap, predictor=predictor)
        for sign in (1, -1) for name, seed in seeds.items()
    }}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, action="append", required=True,
                        metavar=("PUBLIC_NAME", "FILE"))
    parser.add_argument("--boundary", choices=("clamp", "wrap"), default="clamp")
    parser.add_argument("--predictor", choices=tuple(PREDICTORS), default="left",
                        help="fixed two-index left or median-gradient candidate recurrence")
    parser.add_argument("--stop-row", type=int, default=BOTTOM,
                        help="exclusive endpoint of the nominal row band (default 600)")
    args = parser.parse_args()
    if args.stop_row <= TOP:
        parser.error(f"stop row must exceed {TOP}")
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = records.get(name)
        if not record or record["licence"] != "CC0":
            parser.error(f"{name}: retained public CC0 provenance required")
        data = Path(filename).read_bytes()
        digest = sha256(data).hexdigest()
        if digest != record["sha256"]:
            raise ValueError(f"{name}: SHA-256 mismatch")
        report = measure(data, args.boundary == "wrap", args.stop_row, PREDICTORS[args.predictor])
        if args.predictor != "left":
            report["predictor"] = args.predictor
        print(json.dumps({"sample": name, "sha256": digest, "boundary": args.boundary,
                          "rows": [TOP, args.stop_row],
                          **report}, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
