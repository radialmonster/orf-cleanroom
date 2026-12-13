"""Check the continuous candidate walk and overlap accounting."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import motif_overlap_boundary_audit as audit


class TestOverlapBoundaries(unittest.TestCase):
    def test_fast_walk_preserves_hits_and_truncation(self):
        bits = "100000" * 148 + "0" * 24 + "0100000" + "101"
        probes = (0, 1, 383, 384, 385, 768, 888, 900, 912, 919, 922)
        faster = audit.boundary_locations(bits, 0, probes)
        slower = audit.boundary_locations(bits, 0, probes, fast=False)
        self.assertEqual(faster, slower)
        self.assertEqual(faster, ({0, 384, 768, 888, 912, 919}, 919))

    def test_complete_overlapping_motifs(self):
        bits = "0" * 39 + "1" + "10000111" * 8
        payload = int(bits, 2).to_bytes(len(bits) // 8, "big")
        report = audit.measure(payload, 16, 1, 40)
        self.assertEqual(report["last_displacements"], {16: 1})
        self.assertEqual(report["changed_first"]["on_boundary"], 1)
        self.assertEqual(set(report["alternatives_by_displacement"]), {8, 16})
        self.assertEqual(report["changed_last"]["reached"], 1)

    def test_width_controls_keep_the_same_cap_and_q_zero_stride(self):
        for k in (4, 6):
            with self.subTest(k=k):
                prefix = ("1" + "0" * k) * 128
                start = len(prefix)
                bits = prefix + "0" * 24 + "1" + "0" * k
                probes = (0, start - 1, start, start + 23, start + 24, len(bits))
                expected = ({0, start, start + 24, len(bits)}, len(bits))
                self.assertEqual(audit.boundary_locations(bits, 0, probes, k=k), expected)
                self.assertEqual(audit.boundary_locations(bits, 0, probes, k=k, fast=False),
                                 expected)

    def test_batch_crosses_ordinary_and_cap_words(self):
        for k in (4, 5, 6):
            with self.subTest(k=k):
                pattern = "001" + "1" * k + "0" * 24 + "1" + "0" * k
                bits = pattern * 128
                probes = (1, len(pattern) * 32, len(pattern) * 90 - 1, len(bits))
                expected = ({probes[1], probes[3]}, len(bits))
                self.assertEqual(audit.boundary_locations(bits, 0, probes, k=k), expected)
                self.assertEqual(audit.boundary_locations(bits, 0, probes, k=k, fast=False),
                                 expected)

    def test_gap_counts_keep_ties_and_adjacent_ordinals(self):
        tiles = {0: [7, 12], 1: [24], 2: [39]}
        brackets, reached = audit.boundary_brackets("100000" * 7, 0, (7, 12, 24, 39))
        self.assertEqual(reached, 42)
        self.assertEqual(brackets[7], ((6, 1), (12, 2)))
        result = audit.gap_report(tiles, brackets, 3)
        self.assertEqual(result["off_boundary_with_later_literal_hit"], 1)
        self.assertEqual(result["signed_nearest_offset"], {-1: 1, -3: 1})
        self.assertEqual(result["adjacent_interval_groups"]["source_off"],
                         {"eligible_edges": 1, "nearest_exact_width": 1,
                          "opposite_bracket_exact_width": 0})
        self.assertEqual(result["adjacent_interval_groups"]["destination_off"],
                         {"eligible_edges": 1, "opposite_bracket_exact_width": 1})
        self.assertEqual(result["nearest_ordinal_step"], {
            "minimum": 2, "maximum": 3, "width_minus_one": 1, "width": 1, "width_plus_one": 0,
        })

    def test_opposite_boundary_switches_only_source_when_both_miss(self):
        tiles = {0: [7], 1: [25]}
        brackets, _ = audit.boundary_brackets("100000" * 6, 0, (7, 25))
        row = audit.gap_report(tiles, brackets, 3)["adjacent_interval_groups"]["both_off"]
        self.assertEqual(row, {"eligible_edges": 1, "nearest_exact_width": 1,
                               "opposite_bracket_exact_width": 0})


    def test_catalogue_repeated_identity_and_conflicting_geometry(self):
        sample = {"source": "pixls", "pixls_id": "100", "licence": "CC0",
                  "pixls_name": "Camera.ORF", "sha256": "abc", "payload_w": "160",
                  "payload_h": "120"}
        self.assertEqual(audit.manifest_record([sample, sample], "100")["dimensions"], (160, 120))
        with self.assertRaises(ValueError):
            audit.manifest_record([sample, {**sample, "payload_w": "200"}], "100")
        with self.assertRaises(ValueError):
            audit.manifest_record([{**sample, "licence": "restricted"}], "100")

    def test_boundary_selection_uses_first_hit_and_respects_gaps(self):
        tiles = {0: [1, 6, 12], 1: [18], 3: [42]}
        brackets, _ = audit.boundary_brackets("100000" * 8, 0, (1, 6, 12, 18, 42))
        self.assertEqual(audit.boundary_selected_intervals(tiles, brackets, 2),
                         {"tiles_with_boundary_choice": 3, "adjacent_edges": 1,
                          "any_later_choice": 1, "exact_width": 1,
                          "exact_width_with_later_choice": 1})


if __name__ == "__main__":
    unittest.main()
