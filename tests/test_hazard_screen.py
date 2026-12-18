from unittest import TestCase

from hazard_screen import (
    HazardScreen,
    counterexample,
    established_hazards,
    review_triggered,
)


class HazardScreenTests(TestCase):
    def test_match_opens_review_without_establishing_named_hazards(self):
        screen = HazardScreen(True, False, False, False)
        self.assertTrue(review_triggered(screen))
        self.assertEqual(established_hazards(screen), ())

    def test_supported_conditions_remain_separate(self):
        screen = HazardScreen(True, True, False, True)
        self.assertEqual(
            established_hazards(screen),
            ("scale_without_consent", "amplified_under_depletion"),
        )

    def test_unmatched_record_does_not_emit_findings(self):
        screen = HazardScreen(False, True, True, True)
        self.assertFalse(review_triggered(screen))
        self.assertEqual(established_hazards(screen), ())

    def test_equal_triggers_can_have_opposite_findings(self):
        self.assertEqual(
            counterexample(),
            {
                "same_trigger": True,
                "cleared_findings": (),
                "supported_findings": (
                    "scale_without_consent",
                    "no_correction_loop",
                    "amplified_under_depletion",
                ),
            },
        )
