"""Independent short-input and witness checks for the #1297 joint model."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import motif_head_automaton as model


def whole_word_state(bits):
    """Read complete word slices, then describe the unconsumed fragment."""
    ends = model.word_boundaries(bits, 0)
    at = ends[-1] if ends else 0
    fragment = bits[at:]
    if not fragment:
        return 0, ends
    stop = fragment.find("1", 0, 12)
    if stop >= 0:
        return 11 + stop + 6 - len(fragment), ends
    if len(fragment) < 12:
        return len(fragment), ends
    return 16 + 24 - len(fragment), ends


class MotifHeadAutomatonTests(unittest.TestCase):
    def test_bit_reader_against_all_short_word_strings(self):
        for size in range(17):
            for value in range(1 << size):
                bits = format(value, f"0{size}b") if size else ""
                state, ends = 0, []
                for index, bit in enumerate(bits, 1):
                    state, emitted = model.step(state, int(bit))
                    if emitted:
                        ends.append(index)
                expected, expected_ends = whole_word_state(bits)
                self.assertEqual((state, ends), (expected, expected_ends))

    def test_dynamic_head_counts_against_explicit_shorter_heads(self):
        for fields in (1, 2, 3):
            expected = Counter()
            for suffixes in product(range(32), repeat=fields):
                bits = "".join("100" + format(s, "05b") for s in suffixes)
                state, ends = whole_word_state(bits)
                end = ends[fields - 1] if len(ends) >= fields else None
                expected[state, len(ends), end] += 1
            actual = Counter({(r["state"], r["ordinary_words"], r["sixth_end"]): r["heads"]
                              for r in model.head_family(fields)})
            self.assertEqual(actual, expected)

    def test_all_short_continuations_for_each_initial_state(self):
        heads = {}
        for r in model.head_family():
            heads.setdefault((r["state"], r["ordinary_words"]), r["witness"])
        for head in heads.values():
            for size in range(13):
                for value in range(1 << size):
                    tail = format(value, f"0{size}b") if size else ""
                    self.assertEqual(model.classify(head, tail), model.reference_outcome(head, tail))

    def test_hand_derived_equal_rejoin_and_truncation(self):
        head = "10000000" * 6
        self.assertEqual(model.classify(head, "100000"),
                         {"class": "equal_count", "bits_after_head": 6, "count_difference": 0})
        self.assertEqual(model.classify(head, "10000")["class"], "unresolved_finite")

    def test_escape_accepts_arbitrary_twelve_raw_bits(self):
        for raw in ("0" * 12, "1" * 12, "010101010101"):
            state = 0
            ends = []
            for index, bit in enumerate("0" * 12 + raw, 1):
                state, emitted = model.step(state, int(bit))
                if emitted:
                    ends.append(index)
            self.assertEqual((state, ends), (0, [24]))

    def test_cycle_weight_detection_and_zero_potential(self):
        graph = {(1, 0): [(0, (2, 0), 1)], (2, 0): [(0, (1, 0), -1)]}
        group = set(graph)
        self.assertIsNone(model.cycle_in_component(graph, group)[1])
        graph[(2, 0)] = [(0, (1, 0), 0)]
        self.assertEqual(model.cycle_in_component(graph, group)[1][2], 1)

    def test_certificates_with_separate_whole_word_reader(self):
        report = model.analyze()
        self.assertEqual(report["head_count"], 1 << 30)
        for name, witness in report["finite_witnesses"].items():
            actual = model.reference_outcome(witness["head"], witness["tail"])
            self.assertEqual(actual["class"], name)
            self.assertEqual(actual["count_difference"], witness["count_difference"])
        for key in ("persistent_witness", "unbounded_count_witness"):
            w = report[key]
            previous = None
            for copies in (0, 1, 2, 7, 32):
                tail = w["prelude"] + w["cycle"] * copies
                self.assertEqual(model.reference_outcome(w["head"], tail)["class"],
                                 "unresolved_finite")
                a, _ = whole_word_state(w["head"] + tail)
                b, _ = whole_word_state(tail)
                self.assertEqual([a, b], w["cycle_state"])
                if w["exit_to_common_boundary"] is not None:
                    actual = model.reference_outcome(w["head"], tail + w["exit_to_common_boundary"])
                    offset = actual["count_difference"] - copies * w["cycle_count_difference"]
                    if previous is not None:
                        self.assertEqual(offset, previous)
                    previous = offset


if __name__ == "__main__":
    unittest.main()
