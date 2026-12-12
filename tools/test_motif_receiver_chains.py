"""Synthetic fixed-count and chain controls."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from motif_receiver_chains import chain_summary, prescribed_counts


class MotifReceiverChains(unittest.TestCase):
    def test_three_fixed_counts(self):
        bits = "0100000" + "100000" + "100000" + "0"
        match = prescribed_counts(8).match(bits)
        self.assertEqual((match.end(1), match.end(2), match.end(3)), (7, 13, 19))

    def test_chain_does_not_bridge_missing_edge(self):
        summary = chain_summary({10: 20, 20: 30, 40: 50}, lambda p: p // 10)
        self.assertEqual(summary["longest_chain"], 2)
        self.assertEqual(summary["edges"], 3)
        self.assertEqual(summary["origins_with_at_least_two"], 1)
        self.assertEqual(summary["earliest_longest_chain_start_tile"], 1)


if __name__ == "__main__":
    unittest.main()
