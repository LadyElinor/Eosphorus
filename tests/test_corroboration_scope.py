import unittest

from corroboration_scope import (
    Claim,
    ClaimKind,
    Effect,
    Evidence,
    LineageAssessment,
    SelectorAssessment,
    corroborates,
    effective_effect,
    quantitative_threshold_warrant,
    warrants_authorized,
    warrants_high_confidence,
    warrants_independence,
)


class CorroborationScopeTests(unittest.TestCase):
    def setUp(self):
        self.existence = Claim("README.md", "r1", ClaimKind.EXISTS)
        self.local_existence = Evidence(self.existence, independently_observed=True)

    def test_independent_existence_check_corroborates_existence(self):
        self.assertTrue(corroborates(self.local_existence, self.existence))

    def test_existence_does_not_corroborate_change(self):
        changed = Claim("README.md", "r1", ClaimKind.CHANGED)
        self.assertFalse(corroborates(self.local_existence, changed))

    def test_unrelated_path_does_not_corroborate_content(self):
        content = Claim("policy.json", "r1", ClaimKind.CONTENT)
        self.assertFalse(corroborates(self.local_existence, content))

    def test_proposer_controlled_selector_is_not_high_confidence_by_default(self):
        assessment = SelectorAssessment(True, False, False)
        self.assertFalse(warrants_high_confidence(assessment))

    def test_authorized_and_independently_validated_selector_can_qualify(self):
        assessment = SelectorAssessment(True, True, True)
        self.assertTrue(warrants_high_confidence(assessment))

    def test_unverifiable_result_does_not_warrant_authorized(self):
        self.assertFalse(
            warrants_authorized(Effect.UNVERIFIABLE, authority_resolved=True)
        )

    def test_scope_limit_downgrades_pass_to_review(self):
        result = effective_effect(Effect.PASS, has_scope_limit=True)
        self.assertIs(result, Effect.REVIEW)
        self.assertFalse(warrants_authorized(result, authority_resolved=True))

    def test_no_detected_overlap_alone_does_not_warrant_independence(self):
        assessment = LineageAssessment(False, True)
        self.assertFalse(warrants_independence(assessment))

    def test_unknown_lineage_does_not_warrant_independence(self):
        assessment = LineageAssessment(False, False)
        self.assertFalse(warrants_independence(assessment))

    def test_external_witness_and_no_overlap_warrant_independence(self):
        assessment = LineageAssessment(True, True)
        self.assertTrue(warrants_independence(assessment))

    def test_missing_lower_bound_cannot_clear_quantitative_gate(self):
        self.assertFalse(
            quantitative_threshold_warrant(
                validated=True, lower_bound=None, threshold=0.8
            )
        )

    def test_explicit_validated_lower_bound_can_clear_quantitative_gate(self):
        self.assertTrue(
            quantitative_threshold_warrant(
                validated=True, lower_bound=0.81, threshold=0.8
            )
        )

    def test_quantitative_gate_rejects_out_of_range_values(self):
        with self.assertRaises(ValueError):
            quantitative_threshold_warrant(
                validated=True, lower_bound=1.01, threshold=0.8
            )


if __name__ == "__main__":
    unittest.main()
