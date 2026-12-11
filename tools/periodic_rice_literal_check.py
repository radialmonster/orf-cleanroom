#!/usr/bin/env python3
"""Independently check #868 using finite repeated strings; generated inputs only.

No imports from the phase-orbit implementation. Optionally compare its printed
JSON with every independently generated record, then print aggregate counts.
Template lengths include shorter primitive periods. No camera data is used.
"""
import argparse
import collections
import json
import sys


def trace(template, k, start):
    period = len(template)
    # At most period distinct phases precede the first repeated phase. Each
    # word uses at most period+k bits if there is any stop. The extra period
    # also lets find() establish that an all-zero template has no stop.
    stream = template * (period + k + 2)
    position = start
    phases, words = [], []
    while True:
        phase = position % period
        if phase in phases:
            return dict(status="cycle", states=phases, words=words,
                        cycle_start=phases.index(phase))
        stop = stream.find("1", position)
        if stop < 0:
            if words:
                raise AssertionError("finite repeated-string bound exhausted")
            return dict(status="no_stop", states=[], words=[], cycle_start=None)
        end = stop + 1 + k
        if end > len(stream):
            raise AssertionError("finite suffix bound exhausted")
        phases.append(phase)
        words.append(dict(q=stop - position, bits=end - position))
        position = end


def enumerate_period(period):
    cases = []
    counts = {str(k): collections.Counter() for k in (4, 5)}
    for value in range(1 << period):
        template = format(value, "0%db" % period)
        for k in (4, 5):
            for start in range(period):
                record = trace(template, k, start)
                index = record["cycle_start"]
                if index is None:
                    key = "no_stop"
                else:
                    cycle = record["words"][index:]
                    key = "%d:%d:%d" % (index, len(cycle),
                                        sum(word["bits"] for word in cycle))
                counts[str(k)][key] += 1
                cases.append(dict(template=template, k=k, start_phase=start,
                                  **record))
    return dict(period=period, cases=cases,
                summary_transient_words_cycle_words_cycle_bits={
                    k: dict(sorted(count.items())) for k, count in counts.items()})


def aggregates(result):
    output = []
    for group in result["periods"]:
        p = group["period"]
        rows = []
        for k in (4, 5):
            cases = [case for case in group["cases"] if case["k"] == k]
            no_stop = one_period = fixed_multiple = 0
            nonconstant_transients = collections.Counter()
            cycle_counts = collections.Counter()
            for case in cases:
                index = case["cycle_start"]
                if index is None:
                    no_stop += 1
                    continue
                cycle = case["words"][index:]
                cycle_bits = sum(word["bits"] for word in cycle)
                cycle_counts["%d:%d" % (len(cycle), cycle_bits)] += 1
                if len(cycle) == 1:
                    one_period += cycle_bits == p
                    fixed_multiple += cycle_bits > p
                if "0" in case["template"] and "1" in case["template"]:
                    nonconstant_transients[index] += 1
            rows.append(dict(k=k, cases=len(cases), no_stop=no_stop,
                             one_word_one_period=one_period,
                             one_word_multiple_periods=fixed_multiple,
                             cycles_words_bits=dict(sorted(cycle_counts.items())),
                             nonconstant_transient_words=dict(sorted(
                                 nonconstant_transients.items()))))
        output.append(dict(period=p, widths=rows))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", required=True,
                        choices=("discovery", "verification", "extension"))
    parser.add_argument("--compare-json", metavar="FILE",
                        help="compare every record with orbit JSON; - reads stdin")
    args = parser.parse_args()
    periods = {"discovery": (6,), "verification": (6, 5, 7),
               "extension": (8,)}[args.phase]
    result = dict(phase=args.phase, periods=[enumerate_period(p) for p in periods])
    compared = None
    if args.compare_json:
        if args.compare_json == "-":
            reference = json.load(sys.stdin)
        else:
            with open(args.compare_json, encoding="utf-8") as source:
                reference = json.load(source)
        if reference != result:
            print("trajectory or summary mismatch", file=sys.stderr)
            return 1
        compared = sum(len(group["cases"]) for group in result["periods"])
    print(json.dumps(dict(phase=args.phase, compared_cases=compared,
                          periods=aggregates(result)), sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
