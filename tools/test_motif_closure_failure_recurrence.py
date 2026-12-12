"""Exercise closure categories and matched donor eligibility."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import motif_closure_failure_recurrence as audit


class TestClosureRecurrence(unittest.TestCase):
    def test_classification(self):
        short = "100000"
        cap = "0" * 24
        self.assertEqual(audit.classify(short * 3, 3), audit.EXACT)
        self.assertEqual(audit.classify(short + cap + short, 3), audit.EXACT)
        self.assertEqual(audit.classify(short * 3 + "1", 3), audit.TERMINAL)
        self.assertEqual(audit.classify(short * 2 + cap + "1", 3), audit.OTHER)
        self.assertEqual(audit.classify(short * 3, 4), audit.OTHER)

    def test_common_mask_and_two_donor_vote(self):
        recipient = {24: audit.OTHER, 40: audit.TERMINAL}
        valid = {24 + shift: audit.EXACT for shift in audit.OFFSETS}
        first = {**valid, 24: audit.OTHER}
        second = {**valid, 24: audit.TERMINAL}
        third = {**valid, 24: audit.OTHER}
        result = audit.compare(recipient, [first, second, third], 2)
        self.assertEqual(result["recipient_counts"], {audit.OTHER: 1})
        self.assertEqual(result["agreements"][0], {audit.OTHER: 1, "any_failure": 1})
        self.assertFalse(result["agreements"][2])
        del third[22]
        self.assertFalse(audit.compare(recipient, [first, second, third], 2)["recipient_counts"])


if __name__ == "__main__":
    unittest.main()
