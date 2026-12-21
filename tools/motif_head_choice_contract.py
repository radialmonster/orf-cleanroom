"""Exact whole-strip count reachability for every local motif-head choice.

Candidate only: after the literal 39/47-zero marker, choose an ordinary capped
k5 word, or six eight-bit fields at any reached six-octet 100xxxxx motif.
Ordinary words emit one unit and literal heads six; no other control or state.
N=stored width*height and 0..7 arbitrary terminal fill bits are assumptions.
Exact integer count sets retain holes. A parallel minimum ordinary-body cost
bounds arbitrary nonnegative head outputs under the same cursor choices.
An existential route does not establish a selector, physical samples or codec.
Read retained-hash-verified public CC0 inputs; print aggregates only.
"""
import argparse
from bisect import bisect_left
from hashlib import sha256
import heapq
import json
from pathlib import Path
import re
import sys
from time import monotonic

sys.path.insert(0, str(Path(__file__).resolve().parent))
from capped_prefix_counts import OCTETS, word_end
from motif_interior_probe import motif_positions
from strip_start_audit import independent_strips, startup_zeros

TOKEN = r"(?:0{0,11}1[01]{5}|0{12}[01]{12})"
BATCHES = tuple((n, re.compile(TOKEN + "{" + str(n) + "}")) for n in (4096, 64))


def contains(state, count):
    base, mask, _ = state
    delta = count - base
    return 0 <= delta < mask.bit_length() and bool((mask >> delta) & 1)


def combine(left, right):
    base = min(left[0], right[0])
    return (base, (left[1] << (left[0] - base)) | (right[1] << (right[0] - base)),
            min(left[2], right[2]))


def count_summary(state, target):
    base, mask, body = state
    width = mask.bit_length()
    return {"minimum_units": base, "maximum_units": base + width - 1,
            "distinct_counts": bin(mask).count("1"), "count_span": width,
            "target_reachable": contains(state, target),
            "minimum_body_words": body,
            "count_set_sha256": sha256(str(base).encode() + b":" +
                                       mask.to_bytes((width + 7) // 8, "little")).hexdigest()}


def replay(bits, origin, endpoint, selected, fast=True):
    """Replay a recovered choice list as a single deterministic parse."""
    at, units, index = origin, 0, 0
    while at < endpoint:
        if index < len(selected) and at == selected[index]:
            at += 48
            units += 6
            index += 1
            continue
        limit = min(endpoint, selected[index] if index < len(selected) else endpoint)
        matched = False
        if fast:
            for n, pattern in BATCHES:
                if limit - at >= 6 * n:
                    hit = pattern.match(bits, at, limit)
                    if hit is not None:
                        at = hit.end()
                        units += n
                        matched = True
                        break
        if matched:
            continue
        end = word_end(bits, at)
        if end is None or end > endpoint or (index < len(selected) and end > selected[index]):
            raise AssertionError("recovered path is not a valid complete parse")
        at = end
        units += 1
    if at != endpoint or index != len(selected):
        raise AssertionError("recovered path does not reach its declared endpoint")
    return units


def search(bits, origin, sites, starts, fast=True, max_nodes=2000000, max_span=200000):
    """Acyclic cursor graph with exact count sets and minimum body costs.

    At an identical cursor all future edges are identical, so unioning count
    sets loses no paths. Count offsets normalize masks, without interval filling.
    A deterministic jump stops before any fork, pending cursor, or fill region;
    a single word may cross an unreachable raw motif or another path's cursor.
    """
    frontier, queue = {origin: (0, 1, 0)}, [origin]
    visited, incoming, terminal, dead = {}, {}, {}, {}
    processed = forks = 0
    peak_frontier = 1
    widest = 1

    def push(source, destination, state, weight, literal=False):
        nonlocal widest, peak_frontier
        candidate = (state[0] + weight, state[1], state[2] + (0 if literal else weight))
        if destination in frontier:
            candidate = combine(frontier[destination], candidate)
        else:
            heapq.heappush(queue, destination)
        frontier[destination] = candidate
        incoming.setdefault(destination, []).append((source, weight, literal))
        widest = max(widest, candidate[1].bit_length())
        peak_frontier = max(peak_frontier, len(frontier))

    while queue:
        if processed >= max_nodes or widest > max_span:
            return {"status": "incomplete_resource_limit", "processed_nodes": processed,
                    "widest_count_span": widest, "peak_frontier": peak_frontier,
                    "count_and_byte_fill_compatible": None}, {}, {}
        at = heapq.heappop(queue)
        state = frontier.pop(at)
        visited[at] = state
        processed += 1
        if len(bits) - at <= 7:
            terminal[at] = state
        index = bisect_left(starts, at)
        if index < len(starts) and starts[index] == at:
            forks += 1
            push(at, word_end(bits, at), state, 1)
            push(at, at + 48, state, 6, True)
            continue
        position, words = at, 0
        pending = queue[0] if queue else len(bits) + 1
        while True:
            while index < len(starts) and starts[index] < position:
                index += 1
            if position != at and (position >= pending or position >= len(bits) - 7 or
                                   (index < len(starts) and starts[index] == position)):
                break
            limit = min(starts[index] if index < len(starts) else len(bits),
                        pending, max(0, len(bits) - 7))
            matched = False
            if fast:
                for n, pattern in BATCHES:
                    if limit - position >= 6 * n:
                        hit = pattern.match(bits, position, limit)
                        if hit is not None:
                            position = hit.end()
                            words += n
                            matched = True
                            break
            if matched:
                continue
            end = word_end(bits, position)
            if end is None:
                break
            position = end
            words += 1
        if words:
            push(at, position, state, words)
        else:
            dead[at] = state

    accepted = sorted((p for p, s in terminal.items() if contains(s, sites)), reverse=True)
    witness = None
    if accepted:
        endpoint = at = accepted[0]
        count, selected = sites, []
        while at != origin:
            for parent, weight, literal in incoming[at]:
                if contains(visited[parent], count - weight):
                    if literal:
                        selected.append(parent)
                    at, count = parent, count - weight
                    break
            else:
                raise AssertionError("exact count lacks a predecessor")
        if count != 0:
            raise AssertionError("witness did not return to zero outputs")
        selected.reverse()
        if replay(bits, origin, endpoint, selected, fast=fast) != sites:
            raise AssertionError("witness replay count mismatch")
        witness = {"endpoint": endpoint, "fill_bits": len(bits) - endpoint,
                   "literal_heads": len(selected), "replayed_units": sites,
                   "selected_starts_sha256": sha256("".join(str(p) + "\n" for p in selected).encode()).hexdigest()}
    body_min = min((s[2] for s in terminal.values()), default=None)
    result = {"status": "complete", "processed_nodes": processed, "reachable_motif_forks": forks,
              "widest_count_span": widest, "peak_frontier": peak_frontier,
              "count_and_byte_fill_compatible": bool(accepted),
              "minimum_body_words_at_byte_fill_endpoint": body_min,
              "body_alone_exceeds_declared_sites": None if body_min is None else body_min > sites,
              "byte_fill_endpoints": [{"fill_bits": len(bits) - p, **count_summary(s, sites)}
                                      for p, s in sorted(terminal.items())],
              "maximal_endpoints": [{"residual_bits": len(bits) - p, **count_summary(s, sites)}
                                    for p, s in sorted(dead.items())], "witness": witness}
    return result, terminal, dead


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path)
    parser.add_argument("--sample", nargs=2, action="append", required=True, metavar=("NAME", "FILE"))
    parser.add_argument("--no-batch", action="store_true")
    parser.add_argument("--max-nodes", type=int, default=2000000)
    parser.add_argument("--max-span", type=int, default=200000)
    args = parser.parse_args()
    records = {r["name"]: r for r in json.loads(args.provenance.read_text(encoding="utf-8"))}
    for name, filename in args.sample:
        record = records.get(name)
        if record is None or record.get("licence") != "CC0":
            parser.error("retained public CC0 provenance required")
        raw = Path(filename).read_bytes()
        digest = sha256(raw).hexdigest()
        if digest != record["sha256"]:
            raise ValueError("retained public sample hash mismatch")
        geometry, payload = independent_strips(raw)
        del raw
        zeros = startup_zeros(payload)
        if zeros not in (39, 47):
            raise ValueError("unexpected literal startup")
        started = monotonic()
        origin = zeros + 1
        bits = "".join(OCTETS[b] for b in payload)
        starts = motif_positions(payload, origin, len(bits))
        sites = geometry["width"] * geometry["height"]
        result, _, _ = search(bits, origin, sites, starts, fast=not args.no_batch,
                              max_nodes=args.max_nodes, max_span=args.max_span)
        print(json.dumps({"sample": name, "sha256": digest, "width": geometry["width"],
                          "height": geometry["height"], "declared_sites": sites,
                          "origin": origin, "payload_bits": len(bits), "literal_starts_available": len(starts),
                          "elapsed_seconds": round(monotonic() - started, 3), **result}, sort_keys=True), flush=True)
        del bits, payload, starts
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
