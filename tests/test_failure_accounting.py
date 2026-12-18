import unittest

from failure_accounting import (
    FailureTally,
    GRQM_SHOULDER_TALLY,
    ProbeOutcome,
    summarize,
)


class FailureAccountingTests(unittest.TestCase):
    def test_stable_row_can_fail_a_required_gate(self):
        tally = summarize([ProbeOutcome(True, (True, False))])
        self.assertEqual(tally, FailureTally(1, 1, 0, 0))

    def test_unstable_and_failed_are_counted_once_in_their_own_categories(self):
        tally = summarize([ProbeOutcome(False, (False, False))])
        self.assertEqual(tally, FailureTally(1, 1, 1, 0))

    def test_guard_is_not_renamed_as_instability(self):
        tally = summarize([ProbeOutcome(True, (True,), guard_hit=True)])
        self.assertEqual(tally, FailureTally(1, 0, 0, 1))

    def test_union_failure_does_not_identify_failure_reason(self):
        tally = summarize(
            [
                ProbeOutcome(True, (False, True)),
                ProbeOutcome(False, (False, False)),
                ProbeOutcome(True, (True, True), guard_hit=True),
            ]
        )
        self.assertEqual(tally.failed_gate, 2)
        self.assertEqual(tally.unstable, 1)
        self.assertEqual(tally.guard_hits, 1)

    def test_source_tally_preserves_distinct_rates(self):
        rates = GRQM_SHOULDER_TALLY.rates()
        self.assertAlmostEqual(rates["failed_gate"], 1250 / 1500)
        self.assertAlmostEqual(rates["unstable"], 439 / 1500)
        self.assertNotEqual(rates["failed_gate"], rates["unstable"])

    def test_empty_population_has_zero_display_rates(self):
        self.assertEqual(
            FailureTally(0, 0, 0, 0).rates(),
            {"failed_gate": 0.0, "unstable": 0.0, "guard_hits": 0.0},
        )

    def test_empty_required_gate_set_is_rejected(self):
        with self.assertRaises(ValueError):
            ProbeOutcome(True, ())

    def test_impossible_aggregate_is_rejected(self):
        with self.assertRaises(ValueError):
            FailureTally(2, 3, 0, 0)


if __name__ == "__main__":
    unittest.main()
