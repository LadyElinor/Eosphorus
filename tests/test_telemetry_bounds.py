import unittest

from telemetry_bounds import (
    ComplianceEvidence,
    checked_field_fraction,
    fields_match_declaration,
    missing_receipts,
    receipt_population_complete,
    violation_bounds,
)


class TelemetryBoundsTests(unittest.TestCase):
    def test_perfect_observed_receipt_does_not_cover_missing_step(self):
        expected = {"s1", "s2"}
        observed = {"s1"}
        self.assertFalse(receipt_population_complete(expected, observed))
        self.assertEqual(missing_receipts(expected, observed), {"s2"})

    def test_extra_rows_do_not_hide_coverage(self):
        self.assertTrue(receipt_population_complete({"s1"}, {"s1", "s9"}))

    def test_field_fraction_uses_actual_field_names(self):
        self.assertEqual(checked_field_fraction({"a", "b"}, {"a", "c"}), 0.5)

    def test_empty_expected_field_set_is_not_a_denominator(self):
        with self.assertRaises(ValueError):
            checked_field_fraction(set(), {"a"})

    def test_declared_count_cannot_exceed_checked_fields(self):
        self.assertFalse(fields_match_declaration({"a": 1}, 3, {"a", "b"}))

    def test_unknown_candidate_widens_upper_bound(self):
        self.assertEqual(violation_bounds(ComplianceEvidence(1, 0, 1)), (0, 1))

    def test_equal_bounds_require_no_unknown_candidates(self):
        self.assertEqual(violation_bounds(ComplianceEvidence(3, 2, 0)), (2, 2))

    def test_impossible_classification_is_rejected(self):
        with self.assertRaises(ValueError):
            ComplianceEvidence(1, 1, 1)


if __name__ == "__main__":
    unittest.main()
