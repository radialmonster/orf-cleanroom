"""Synthetic fixed-count and chain controls."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_receiver_chains import (
    chain_summary, continuous_chain_support, earliest_longest_chain, midpoint_endpoint_summary,
    prescribed_counts, shifted_endpoint_summary,
)


class MotifReceiverChains(unittest.TestCase):
    def test_three_fixed_counts(self):
        bits = "0100000" + "100000" + "100000" + "0"
        match = prescribed_counts(8).match(bits)
        self.assertEqual((match.end(1), match.end(2), match.end(3)), (7, 13, 19))

    def test_shifted_control_uses_common_support(self):
        predictions = [(100, 6000), (6000, 10096), (200, 5000), (10096, 14200)]
        positions = {6000, 6064, 10096, 5000, 14200}
        summary = shifted_endpoint_summary(predictions, lambda p: p // 4096, positions, 15000)
        self.assertEqual(summary["opportunities"], 2)
        self.assertEqual(summary["chains"][0]["longest_chain"], 2)
        self.assertEqual(summary["chains"][64]["edges"], 1)
        self.assertEqual(summary["chains"][-64]["edges"], 0)

    def test_midpoint_control_recovers_boundary_sources(self):
        predictions = [(100, 4196), (2100, 6196), (300, 500)]
        positions = {4196, 4260, 6196}
        summary = midpoint_endpoint_summary(predictions, lambda p: p // 4096,
                                            positions, 12288, 0, 4096)
        self.assertEqual(summary["original_cross_lower"], 1)
        self.assertEqual(summary["zero_not_original_adjacent"], 1)
        panels = summary["panels"]
        self.assertEqual({name: panel["opportunities"] for name, panel in panels.items()},
                         {"original": 1, "midpoint": 1, "both": 0, "union": 2})
        self.assertEqual(panels["union"]["chains"][0]["edges"], 2)
        self.assertEqual(panels["midpoint"]["chains"][64]["edges"], 1)

    def test_continuous_walk_retains_boundary_and_count_differences(self):
        chain = [0, 6, 13, 18, 24]
        summary = continuous_chain_support("100000" * 8 + "000", 0, chain, 1, 7)
        self.assertEqual(summary["matching_chain_motifs"], 4)
        self.assertEqual(summary["adjacent_matching_word_counts"], {1: 2})
        self.assertEqual(summary["complete_words_minus_geometry"], 1)
        self.assertEqual(summary["bits_after_geometry_count"], 9)
        self.assertEqual(summary["post_geometry_word_lengths"], {6: 1})
        self.assertEqual(summary["one_bits_after_geometry_count"], 1)
        self.assertEqual(summary["residual_bits"], 3)
        self.assertEqual(summary["residual_one_bits"], 0)

    def test_longest_chain_uses_earliest_origin_on_ties(self):
        self.assertEqual(earliest_longest_chain({10: 20, 30: 40}), [10, 20])
        self.assertEqual(earliest_longest_chain({}), [])

    def test_chain_does_not_bridge_missing_edge(self):
        summary = chain_summary({10: 20, 20: 30, 40: 50}, lambda p: p // 10)
        self.assertEqual(summary["longest_chain"], 2)
        self.assertEqual(summary["edges"], 3)
        self.assertEqual(summary["origins_with_at_least_two"], 1)
        self.assertEqual(summary["earliest_longest_chain_start_tile"], 1)


if __name__ == "__main__":
    unittest.main()
