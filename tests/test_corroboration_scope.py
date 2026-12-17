import unittest

from corroboration_scope import (
    Claim,
    ClaimKind,
    Effect,
    Evidence,
    SelectorAssessment,
    corroborates,
    effective_effect,
    warrants_authorized,
    warrants_high_confidence,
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


if __name__ == "__main__":
    unittest.main()
