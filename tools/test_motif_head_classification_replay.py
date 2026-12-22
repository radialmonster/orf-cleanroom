"""Known equal/unequal/cyclic inputs and overlapping-roster checks."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_head_automaton import analyze, classify
from motif_head_classification_replay import joint_outcome, measure, whole_word_outcome


class MotifHeadClassificationReplayTests(unittest.TestCase):
    def test_equal_and_unequal_witnesses_without_tail_padding(self):
        report = analyze()
        for label, witness in report["finite_witnesses"].items():
            bits = witness["head"] + witness["tail"]
            expected = classify(witness["head"], witness["tail"])
            result = joint_outcome(bits, 0, {})
            self.assertEqual(result, whole_word_outcome(bits, 0))
            self.assertEqual(result, (48 + expected["bits_after_head"], expected["count_difference"]))
            self.assertEqual(expected["class"], label)

    def test_cache_on_shared_suffixes_keeps_first_boundary(self):
        bits = "10000000" * 12
        cache = {}
        for source in reversed(range(0, len(bits) - 47, 8)):
            self.assertEqual(joint_outcome(bits, source, cache), whole_word_outcome(bits, source))
        for source in range(0, len(bits) - 47, 8):
            self.assertEqual(joint_outcome(bits, source, cache), joint_outcome(bits, source, {}))

    def test_every_overlapping_complete_start_is_retained(self):
        result = measure(bytes([128]) * 7, 0)
        self.assertEqual(result["literal_starts"], 2)
        self.assertEqual(result["reference_comparisons"], 2)
        self.assertEqual(result["classes"],
                         {"equal_count": 1, "unequal_count": 0, "unresolved_finite": 1})

    def test_cycle_is_finite_unresolved_until_explicit_exit(self):
        w = analyze()["unbounded_count_witness"]
        for copies in (0, 1, 7, 32):
            bits = w["head"] + w["prelude"] + w["cycle"] * copies
            self.assertEqual(joint_outcome(bits, 0, {}), (None, None))
            self.assertEqual(whole_word_outcome(bits, 0), (None, None))
            exited = bits + w["exit_to_common_boundary"]
            result = joint_outcome(exited, 0, {})
            self.assertEqual(result, whole_word_outcome(exited, 0))
            self.assertEqual(result[1], copies + 1)
            self.assertEqual(result[0] - 48, 7 + copies * 39)


if __name__ == "__main__":
    unittest.main()
