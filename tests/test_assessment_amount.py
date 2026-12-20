import unittest
from itertools import product

from assessment_amount import AmountAssessment, exact_total


class AssessmentAmountTests(unittest.TestCase):
    def test_same_display_different_determination(self):
        pending, zero = AmountAssessment(0, None), AmountAssessment(0, 0)
        self.assertEqual(pending.displayed, zero.displayed)
        self.assertIsNone(pending.exact)
        self.assertEqual(zero.exact, 0)

    def test_all_small_display_status_pairs(self):
        for display, determined in product(range(3), (None, 0, 1, 2)):
            with self.subTest(display=display, determined=determined):
                record = AmountAssessment(display, determined)
                self.assertEqual(record.exact, determined if display == determined else None)
                self.assertEqual(record.discrepancy, determined is not None and display != determined)
                self.assertEqual((record.displayed, record.determined), (display, determined))

    def test_conflict_is_preserved_not_silently_repaired(self):
        record = AmountAssessment(5, 3)
        self.assertTrue(record.discrepancy)
        self.assertIsNone(record.exact)
        self.assertEqual((record.displayed, record.determined), (5, 3))

    def test_any_unresolved_or_conflicting_item_withholds_exact_total(self):
        for record in (AmountAssessment(0, None), AmountAssessment(3, 4)):
            for rows in ((AmountAssessment(8, 8), record), (record, AmountAssessment(8, 8))):
                self.assertIsNone(exact_total(rows, roster_complete=True))

    def test_complete_resolved_roster(self):
        rows = (AmountAssessment(0, 0), AmountAssessment(8, 8), AmountAssessment(2, 2))
        self.assertEqual(exact_total(rows, roster_complete=True), 10)
        self.assertIsNone(exact_total(rows, roster_complete=False))

    def test_empty_roster_needs_completeness(self):
        self.assertEqual(exact_total((), roster_complete=True), 0)
        self.assertIsNone(exact_total((), roster_complete=False))

    def test_reject_non_natural_fields_and_missing_status(self):
        for invalid in (False, -1, 1.0, "0"):
            with self.assertRaises(ValueError):
                AmountAssessment(invalid, None)
            with self.assertRaises(ValueError):
                AmountAssessment(0, invalid)
        with self.assertRaises(TypeError):
            AmountAssessment(0)

    def test_reject_nonexplicit_roster(self):
        with self.assertRaises(ValueError):
            exact_total((), roster_complete=1)
        with self.assertRaises(ValueError):
            exact_total((0,), roster_complete=True)
