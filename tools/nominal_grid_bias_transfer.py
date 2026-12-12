"""Measure held-out candidate-grid drift after transferring a donor residual mean.

The donor is a separate hash-verified public capture. Fit on its first
complete 64-row block. Skip the first 64 recipient chain nodes, and compare
uncentered, pooled donor mean and parity-specific donor mean at both depths.
The grid and its drift statistic are the nominal ones from #1222 and #1225.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nominal_predictor_grid_probe import (
    CHAIN_NODE_LIMIT, COLUMNS, SOURCE_ORDINAL, candidate_block, grid_chain,
    independent_strips, predict_unrounded_mean, reconstruct, startup_zeros, summarize,
)


FIT_ROWS = 64


def load_chain(records, name, filename):
    record = records.get(name)
    if record is None or record["licence"] != "CC0":
        raise ValueError(f"{name}: retained public CC0 provenance required")
    raw = Path(filename).read_bytes()
    digest = sha256(raw).hexdigest()
    if digest != record["sha256"]:
        raise ValueError(f"{name}: public sample SHA-256 mismatch")
    geometry, payload = independent_strips(raw)
    width, zeros = geometry["width"], startup_zeros(payload)
    if width <= SOURCE_ORDINAL + COLUMNS or zeros not in (39, 47):
        raise ValueError(f"{name}: unexpected width or literal marker")
    bits, chain = grid_chain(payload, width, zeros + 1)
    return digest, bits, chain


def fit_means(bits, chain):
    count = FIT_ROWS * COLUMNS // 2
    limit = min(len(chain), CHAIN_NODE_LIMIT)
    for start in range(0, limit - FIT_ROWS + 1, FIT_ROWS):
        block = candidate_block(bits, chain[start:start + FIT_ROWS])
        if block is not None:
            sums = [sum(sum(row[parity::2]) for row in block) for parity in (0, 1)]
            return start, sums, count
    raise ValueError("no complete donor fit block in first 256 chain nodes")


def score_block(block, models):
    report = {}
    for label, offsets in models.items():
        centered = [[value - offsets[x % 2] for x, value in enumerate(row)]
                    for row in block]
        report[label] = summarize(reconstruct(centered, predict_unrounded_mean))
    return report


def compare_recipient(bits, chain, parity_sums, parity_count, rotate_row_order=False):
    pooled = sum(parity_sums) / (2 * parity_count)
    parity = tuple(value / parity_count for value in parity_sums)
    models = {"uncentered": (0, 0), "pooled": (pooled, pooled), "parity": parity}
    limit = min(len(chain), CHAIN_NODE_LIMIT)
    reports = {}
    for rows in (32, 64):
        proposed = max(0, (limit - FIT_ROWS) // rows)
        supports = []
        for start in range(FIT_ROWS, limit - rows + 1, rows):
            block = candidate_block(bits, chain[start:start + rows])
            if block is None:
                continue
            report = {"chain_node": start, **score_block(block, models)}
            if rotate_row_order:
                shift = rows // 2
                rotated = block[shift:] + block[:shift]
                report["row_rotated"] = score_block(rotated, models)
            supports.append(report)
        reports[rows] = {"proposed_blocks": proposed, "complete_blocks": len(supports),
                         "blocks": supports}
    return reports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--pair", nargs=4, required=True, action="append",
                        metavar=("DONOR_NAME", "DONOR_FILE", "RECIPIENT_NAME", "RECIPIENT_FILE"))
    parser.add_argument("--rotate-row-order", action="store_true",
                        help="also score a fixed half-block row rotation on matched support")
    args = parser.parse_args()
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for donor, donor_path, recipient, recipient_path in args.pair:
        if donor == recipient or (donor in records and recipient in records and
                                  records[donor]["sha256"] == records[recipient]["sha256"]):
            parser.error("donor and recipient must be separate captures")
        donor_hash, bits, chain = load_chain(records, donor, donor_path)
        start, sums, count = fit_means(bits, chain)
        del bits, chain
        recipient_hash, bits, chain = load_chain(records, recipient, recipient_path)
        reports = compare_recipient(bits, chain, sums, count, args.rotate_row_order)
        print(json.dumps({"donor": donor, "donor_sha256": donor_hash, "fit_chain_node": start,
                          "donor_parity_sums": sums, "donor_per_parity_count": count,
                          "recipient": recipient, "recipient_sha256": recipient_hash,
                          "depths": reports}, sort_keys=True), flush=True)
        del bits, chain
    return 0


if __name__ == "__main__":
    sys.exit(main())
