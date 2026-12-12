"""Check donor fit boundaries and unchanged recipient support."""
import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nominal_grid_bias_transfer as transfer


def residual_block(rows):
    return [[1, 3] * (transfer.COLUMNS // 2) for _ in range(rows)]


class BiasTransferTests(unittest.TestCase):
    def test_fit_uses_first_complete_aligned_donor_block(self):
        with patch.object(transfer, "candidate_block",
                          side_effect=[None, residual_block(64)]) as measure:
            self.assertEqual(transfer.fit_means("", list(range(192))),
                             (64, [2048, 6144], 2048))
        self.assertEqual(measure.call_args.args[1], list(range(64, 128)))

    def test_recipient_skip_and_frozen_biases(self):
        with patch.object(transfer, "candidate_block",
                          side_effect=lambda bits, nodes: residual_block(len(nodes))):
            reports = transfer.compare_recipient("", list(range(128)), [2048, 6144], 2048)
        self.assertEqual([b["chain_node"] for b in reports[32]["blocks"]], [64, 96])
        self.assertEqual([b["chain_node"] for b in reports[64]["blocks"]], [64])
        for report in reports.values():
            for block in report["blocks"]:
                self.assertGreater(block["uncentered"]["vertical_mean_drift"], 0)
                self.assertAlmostEqual(block["pooled"]["vertical_mean_drift"], 0)
                self.assertGreater(block["pooled"]["range"], 0)
                self.assertEqual(block["parity"]["range"], 0)

    def test_rotation_changes_order_and_keeps_the_same_linear_bias(self):
        with patch.object(transfer, "candidate_block", side_effect=lambda bits, nodes: [
            [row % 11] * transfer.COLUMNS for row in nodes
        ]):
            reports = transfer.compare_recipient("", list(range(128)), [2048, 6144],
                                                 2048, rotate_row_order=True)
        for report in reports.values():
            for block in report["blocks"]:
                rotated = block["row_rotated"]
                native_drift = block["uncentered"]["vertical_mean_drift"]
                rotated_drift = rotated["uncentered"]["vertical_mean_drift"]
                self.assertNotAlmostEqual(native_drift, rotated_drift)
                self.assertAlmostEqual(
                    block["pooled"]["vertical_mean_drift"] - native_drift,
                    rotated["pooled"]["vertical_mean_drift"] - rotated_drift,
                )


if __name__ == "__main__":
    unittest.main()
