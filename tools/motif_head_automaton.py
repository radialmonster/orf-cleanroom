"""Classify synthetic framing of the two motif-head models proposed in #1297.

Ordinary: capped k5 words from the first motif bit. Literal: six 100xxxxx
octets counted as six fields, then the identical capped k5 grammar. This is
candidate framing/count arithmetic only, with no sample values or predictor.
Enumerates all 2**30 heads symbolically and a finite weighted joint graph.
Reads no sample files, writes nothing, uses no network; aggregate JSON only.
"""
import argparse
from collections import Counter, deque
from hashlib import sha256
import json


# 0..11: unary zero count; 12..16: 1..5 suffix bits left;
# 17..28: 1..12 arbitrary raw bits left after twelve zero bits.
BOUNDARY = (0, 0)
MODEL = "six-100xxxxx-fields;ordinary-q<12-stop1-k5;cap12-raw12;first-common-boundary"


def step(state, bit):
    if state < 12:
        if bit:
            return 16, 0
        return (state + 1, 0) if state < 11 else (28, 0)
    if state in (12, 17):
        return 0, 1
    return state - 1, 0


def joint_step(pair, bit):
    a, na = step(pair[0], bit)
    b, nb = step(pair[1], bit)
    return (a, b), na - nb


def head_family(fields=6):
    """Count constrained heads; fields 1..3 support independent test enumeration."""
    states = {(0, 0, None): (1, "")}
    for position in range(8 * fields):
        choices = (1,) if position % 8 == 0 else (0,) if position % 8 in (1, 2) else (0, 1)
        following = {}
        for (state, words, sixth_end), (count, witness) in states.items():
            for bit in choices:
                target, emitted = step(state, bit)
                end = position + 1 if words + emitted == fields and sixth_end is None else sixth_end
                key = target, words + emitted, end
                text = witness + str(bit)
                if key in following:
                    n, old = following[key]
                    following[key] = n + count, min(old, text)
                else:
                    following[key] = count, text
        states = following
    return [{"state": s, "ordinary_words": n, "sixth_end": e,
             "heads": count, "witness": witness}
            for (s, n, e), (count, witness) in sorted(states.items())]


def reachable_graph(heads):
    sources = sorted({(r["state"], 0) for r in heads})
    graph, paths = {}, {s: "" for s in sources}
    origins = {s: s for s in sources}
    todo = deque(sources)
    while todo:
        node = todo.popleft()
        if node == BOUNDARY:
            graph[node] = []
            continue
        edges = []
        for bit in (0, 1):
            target, weight = joint_step(node, bit)
            edges.append((bit, target, weight))
            if target not in paths:
                paths[target] = paths[node] + str(bit)
                origins[target] = origins[node]
                todo.append(target)
        graph[node] = edges
    return graph, paths, origins


def components(graph):
    """Iterative Kosaraju decomposition; no continuation-length cutoff."""
    seen, order = set(), []
    for root in sorted(graph):
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(graph[root]))]
        while stack:
            node, edges = stack[-1]
            edge = next(edges, None)
            if edge is None:
                order.append(node)
                stack.pop()
            elif edge[1] not in seen:
                seen.add(edge[1])
                stack.append((edge[1], iter(graph[edge[1]])))
    reverse = {node: [] for node in graph}
    for node, edges in graph.items():
        for _, target, _ in edges:
            reverse[target].append(node)
    seen, result = set(), []
    for root in reversed(order):
        if root in seen:
            continue
        seen.add(root)
        todo, group = [root], set()
        while todo:
            node = todo.pop()
            group.add(node)
            for parent in reverse[node]:
                if parent not in seen:
                    seen.add(parent)
                    todo.append(parent)
        result.append(group)
    return result


def path_inside(graph, start, end, allowed):
    todo = deque([start])
    paths = {start: ("", 0)}
    while todo:
        node = todo.popleft()
        if node == end:
            return paths[node]
        for bit, target, weight in graph[node]:
            if target in allowed and target not in paths:
                bits, total = paths[node]
                paths[target] = bits + str(bit), total + weight
                todo.append(target)
    raise AssertionError("component is not strongly connected")


def cycle_in_component(graph, group):
    """Return a cycle and, if present, a nonzero-weight closed walk.

    Assign a path potential from a root. Every edge preserving that potential
    proves all closed walks have weight zero. A discrepant edge gives two
    root-closed walks with different weights, so at least one is nonzero.
    """
    root = min(group)
    todo, paths = deque([root]), {root: ("", 0)}
    while todo:
        node = todo.popleft()
        for bit, target, weight in graph[node]:
            if target in group and target not in paths:
                text, total = paths[node]
                paths[target] = text + str(bit), total + weight
                todo.append(target)
    cycle = None
    for node in sorted(group):
        text, total = paths[node]
        for bit, target, weight in graph[node]:
            if target not in group:
                continue
            back, back_weight = path_inside(graph, target, root, group)
            closed = text + str(bit) + back
            value = total + weight + back_weight
            if cycle is None:
                cycle = (root, closed, value)
            other, other_weight = paths[target]
            if total + weight != other_weight:
                if value:
                    return cycle, (root, closed, value)
                return cycle, (root, other + back, other_weight + back_weight)
    return cycle, None


def word_boundaries(bits, at):
    """Separate simple whole-word reader, independent of the bit-state step."""
    ends = []
    while at < len(bits):
        zero = 0
        while zero < 12 and at + zero < len(bits) and bits[at + zero] == "0":
            zero += 1
        if zero == 12:
            end = at + 24
        elif at + zero == len(bits):
            break
        else:
            end = at + zero + 6
        if end > len(bits):
            break
        ends.append(end)
        at = end
    return ends


def reference_outcome(head, tail):
    bits = head + tail
    ordinary = {end: i + 1 for i, end in enumerate(word_boundaries(bits, 0))}
    forced = {48: 6}
    forced.update({end: i + 7 for i, end in enumerate(word_boundaries(bits, 48))})
    common = sorted(end for end in forced if end in ordinary)
    if not common:
        return {"class": "unresolved_finite", "bits_after_head": len(tail)}
    end = common[0]
    delta = ordinary[end] - forced[end]
    return {"class": "equal_count" if delta == 0 else "unequal_count",
            "bits_after_head": end - 48, "count_difference": delta}


def classify(head, tail):
    state, words = 0, 0
    for char in head:
        state, emitted = step(state, int(char))
        words += emitted
    pair, delta = (state, 0), words - 6
    if pair == BOUNDARY:
        return {"class": "equal_count" if delta == 0 else "unequal_count",
                "bits_after_head": 0, "count_difference": delta}
    for index, char in enumerate(tail, 1):
        pair, weight = joint_step(pair, int(char))
        delta += weight
        if pair == BOUNDARY:
            return {"class": "equal_count" if delta == 0 else "unequal_count",
                    "bits_after_head": index, "count_difference": delta}
    return {"class": "unresolved_finite", "bits_after_head": len(tail)}


def witness_record(head, prelude, cycle, weight):
    before = classify(head, prelude)
    if before["class"] != "unresolved_finite":
        raise AssertionError("cycle prelude already coalesced")
    pair = (next_state(head), 0)
    for char in prelude:
        pair, _ = joint_step(pair, int(char))
    root = pair
    observed = 0
    for char in cycle:
        pair, delta = joint_step(pair, int(char))
        observed += delta
        if pair == BOUNDARY:
            raise AssertionError("cycle contains a common boundary")
    assert pair == root and observed == weight and cycle
    return {"head": head, "prelude": prelude, "cycle": cycle,
            "cycle_bits": len(cycle),
            "cycle_count_difference": weight, "cycle_state": list(root)}


def next_state(bits):
    state = 0
    for bit in bits:
        state, _ = step(state, int(bit))
    return state


def short_witnesses(heads, depth=16):
    """Bounded witness search only, not a proof of absent outcome classes."""
    todo, seen = deque(), set()
    for r in heads:
        key = (r["state"], 0), r["ordinary_words"] - 6
        if key not in seen:
            seen.add(key)
            todo.append((key[0], key[1], r["witness"], ""))
    found = {}
    while todo:
        pair, delta, head, tail = todo.popleft()
        if pair == BOUNDARY:
            label = "equal_count" if delta == 0 else "unequal_count"
            found.setdefault(label, {"head": head, "tail": tail,
                                     "count_difference": delta})
            continue
        if len(tail) == depth:
            continue
        for bit in (0, 1):
            target, weight = joint_step(pair, bit)
            key = target, delta + weight
            if key not in seen:
                seen.add(key)
                todo.append((target, key[1], head, tail + str(bit)))
    return found


def analyze():
    heads = head_family()
    graph, paths, origins = reachable_graph(heads)
    groups = components(graph)
    cyclic = []
    nonzero = []
    records = {}
    for r in heads:
        pair = r["state"], 0
        if pair not in records or r["witness"] < records[pair]["witness"]:
            records[pair] = r
    for group in groups:
        cycle, weighted = cycle_in_component(graph, group)
        if cycle is None:
            continue
        def certificate(data):
            root, bits, weight = data
            record = witness_record(records[origins[root]]["witness"], paths[root], bits, weight)
            try:
                exit_bits, exit_weight = path_inside(graph, root, BOUNDARY, set(graph))
                record.update(exit_to_common_boundary=exit_bits,
                              exit_count_difference=exit_weight)
            except AssertionError:
                record["exit_to_common_boundary"] = None
            return record
        cyclic.append(certificate(cycle))
        if weighted:
            nonzero.append(certificate(weighted))
    serialized = [[list(s), [[b, list(t), w] for b, t, w in graph[s]]]
                  for s in sorted(graph)]
    graph_hash = sha256(json.dumps(serialized, separators=(",", ":")).encode()).hexdigest()
    endpoint_counts = Counter()
    initial = Counter()
    for r in heads:
        endpoint_counts[r["sixth_end"]] += r["heads"]
        initial[(r["state"], r["ordinary_words"] - 6)] += r["heads"]
    return {"model": MODEL, "head_count": sum(r["heads"] for r in heads),
            "head_sixth_end_counts": dict(sorted(endpoint_counts.items())),
            "initial_states": [{"ordinary_state": s, "count_difference": d, "heads": n}
                               for (s, d), n in sorted(initial.items())],
            "reachable_joint_states": len(graph),
            "reachable_edges": sum(len(v) for v in graph.values()),
            "strong_components": len(groups), "cyclic_components": len(cyclic),
            "nonzero_weight_components": len(nonzero),
            "graph_sha256": graph_hash,
            "short_witness_search_bits": 16, "finite_witnesses": short_witnesses(heads),
            "persistent_witness": cyclic[0] if cyclic else None,
            "unbounded_count_witness": nonzero[0] if nonzero else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--analyze", action="store_true", help="enumerate the head family and joint graph")
    parser.add_argument("--head", help="one literal 48-bit six-octet head")
    parser.add_argument("--tail", default="", help="finite continuation bits, no padding")
    args = parser.parse_args()
    if args.analyze == (args.head is not None):
        parser.error("choose --analyze or --head")
    if args.head is not None:
        if len(args.head) != 48 or any(c not in "01" for c in args.head + args.tail):
            parser.error("head must contain 48 bits and tail only bits")
        if any(args.head[i:i + 3] != "100" for i in range(0, 48, 8)):
            parser.error("head must contain six 100xxxxx octets")
        result = classify(args.head, args.tail)
        if result != reference_outcome(args.head, args.tail):
            raise AssertionError("independent reader disagreement")
    else:
        result = analyze()
    print(json.dumps(result, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
