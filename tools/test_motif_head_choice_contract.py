"""Independent path enumeration for the exact motif-choice count diagnostic."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import random
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_head_choice_contract import contains, replay, search


def motif(bits, at):
    return at + 48 <= len(bits) and all(bits[at + 8*i:at + 8*i + 3] == "100" for i in range(6))


def starts(bits, origin=0):
    return [at for at in range(origin, len(bits)) if motif(bits, at)]


def ordinary_end(bits, at):
    pos = at
    while pos < len(bits) and bits[pos] == "0" and pos - at < 12:
        pos += 1
    if pos - at == 12:
        pos += 12
    elif pos == len(bits):
        return None
    else:
        pos += 6
    return pos if pos <= len(bits) else None


def brute(bits, origin=0):
    """Enumerate separate complete histories, with no merging or batching."""
    terminal, dead = defaultdict(set), defaultdict(set)
    bodies = {}
    pending = [(origin, 0, 0)]
    while pending:
        at, count, body = pending.pop()
        if len(bits) - at <= 7:
            terminal[at].add(count)
            bodies[at] = min(bodies.get(at, body), body)
        end = ordinary_end(bits, at)
        if end is None:
            dead[at].add(count)
        else:
            pending.append((end, count + 1, body + 1))
        if motif(bits, at):
            pending.append((at + 48, count + 6, body))
    return dict(terminal), dict(dead), bodies


def unpack(states):
    return {p: {base + i for i in range(mask.bit_length()) if (mask >> i) & 1}
            for p, (base, mask, _) in states.items()}


def encode(words):
    return "".join("0"*q + (format(v, "012b") if q == 12 else "1" + format(v, "05b"))
                   for q, v in words)


def ambiguous_wire():
    # A planted wire with 16 ordinary outputs or 6 literal + 7 body outputs.
    words = [(0,0),(2,0),(2,0),(2,0),(1,16),(0,4),(0,0),
             (11,0),(4,8),(0,1),(0,0),(11,0),(4,8),(0,1),(0,0),(0,0)]
    literal = "".join(format(x, "08b") for x in (128,128,128,129,132,144))
    tail = [(12,2050),(0,2),(3,16),(12,2050),(0,2),(3,16),(1,0)]
    wire = encode(words)
    assert wire == literal + encode(tail)
    return wire


class MotifChoiceTests(unittest.TestCase):
    def compare(self, bits, origin=0):
        expected, maximal, bodies = brute(bits, origin)
        targets = {0, 1, 999} | set().union(*expected.values()) if expected else {0, 1, 999}
        for target in targets:
            result, actual, dead = search(bits, origin, target, starts(bits, origin))
            self.assertEqual(result["status"], "complete")
            self.assertEqual(unpack(actual), expected)
            self.assertEqual(unpack(dead), maximal)
            self.assertEqual({p: s[2] for p, s in actual.items()}, bodies)
            self.assertEqual(result["count_and_byte_fill_compatible"],
                             any(target in counts for counts in expected.values()))
            slow, _, _ = search(bits, origin, target, starts(bits, origin), fast=False)
            self.assertEqual(result, slow)

    def test_planted_mixture_survives_when_fixed_extremes_do_not(self):
        wire = ambiguous_wire() * 2
        result, endpoints, _ = search(wire, 0, 29, starts(wire))
        self.assertTrue(result["count_and_byte_fill_compatible"])
        self.assertTrue(contains(endpoints[len(wire)], 29))
        self.assertEqual(result["witness"]["literal_heads"], 1)
        self.assertEqual(result["witness"]["replayed_units"], 29)
        self.compare(wire)

    def test_count_holes_are_not_filled(self):
        wire = ambiguous_wire()
        _, states, _ = search(wire, 0, 16, starts(wire))
        values = unpack(states)[len(wire)]
        self.assertIn(13, values)
        self.assertIn(16, values)
        self.assertNotIn(14, values)
        self.assertNotIn(15, values)
        for count in (14, 15):
            _, endpoints, _ = search(wire, 0, count, starts(wire))
            self.assertFalse(contains(endpoints[len(wire)], count))
        # A long final word excludes an earlier boundary being legal byte fill.
        longer = wire + encode([(11, 0)])
        for count in (15, 16):
            result, _, _ = search(longer, 0, count, starts(longer))
            self.assertFalse(result["count_and_byte_fill_compatible"])

    def test_equivalent_and_overlapping_choices(self):
        for n in (6, 7, 12, 13):
            self.compare("10000000" * n)

    def test_all_short_tails_and_truncations(self):
        head = ambiguous_wire()[:48]
        for tail in product("01", repeat=8):
            self.compare(head + "".join(tail))
        for n in range(1, 25):
            self.compare("0" * n)
        for n in range(0, 16):
            self.compare(ambiguous_wire()[:-n] if n else ambiguous_wire())

    def test_random_heads_and_mixed_tails_against_brute_force(self):
        rng = random.Random(20261221)
        for _ in range(120):
            head = "".join("100" + format(rng.randrange(32), "05b") for _ in range(6))
            tail = "".join(rng.choice("01") for _ in range(rng.randrange(100)))
            self.compare("001" + head + tail, 3)

    def test_batch_boundaries_preserve_exact_states(self):
        wire = encode([(0,0)] * 4200) + ambiguous_wire() + encode([(12,5)] * 70)
        self.compare(wire)

    def test_fill_is_checked_at_every_reachable_boundary(self):
        for fill in range(8):
            wire = encode([(0,0)] * 5) + "1" * fill
            result, _, _ = search(wire, 0, 5, starts(wire))
            self.assertTrue(result["count_and_byte_fill_compatible"])
        result, _, _ = search(encode([(0,0)] * 5) + "1" * 8, 0, 5, [])
        self.assertFalse(result["count_and_byte_fill_compatible"])

    def test_resource_exhaustion_is_inconclusive(self):
        wire = ambiguous_wire()
        for kwargs in ({"max_nodes": 1}, {"max_span": 1}):
            result, _, _ = search(wire, 0, 16, starts(wire), **kwargs)
            self.assertEqual(result["status"], "incomplete_resource_limit")
            self.assertIsNone(result["count_and_byte_fill_compatible"])

    def test_replay_can_be_checked_word_by_word(self):
        wire = ambiguous_wire() * 2
        self.assertEqual(replay(wire, 0, len(wire), [0], fast=False), 29)


if __name__ == "__main__":
    unittest.main()
