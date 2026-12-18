import unittest

from observation_binding import (
    InputReceipt,
    MetricReceipt,
    examples,
    observed_output,
    warrants_requested_input,
    warrants_target_value,
)


class ObservationBindingTests(unittest.TestCase):
    def test_exact_available_applied_digest_bound_input_passes(self):
        receipt = InputReceipt("corpus-a", "corpus-a", True, False, True)
        self.assertTrue(warrants_requested_input(receipt))

    def test_each_input_binding_is_required(self):
        receipts = (
            InputReceipt("corpus-a", "corpus-a", False, False, True),
            InputReceipt("corpus-a", "default", True, True, True),
            InputReceipt("corpus-a", "default", True, False, True),
            InputReceipt("corpus-a", "corpus-a", True, False, False),
            InputReceipt("", "", True, False, True),
        )
        for receipt in receipts:
            self.assertFalse(warrants_requested_input(receipt))

    def test_different_requests_can_apply_the_same_fallback(self):
        first = InputReceipt("missing-a", "default", False, True, True)
        second = InputReceipt("missing-b", "default", False, True, True)
        operation = {"default": 41, "missing-a": 12, "missing-b": 13}
        self.assertNotEqual(first.requested_input, second.requested_input)
        self.assertEqual(observed_output(first, operation), 41)
        self.assertEqual(observed_output(second, operation), 41)
        self.assertFalse(warrants_requested_input(first))
        self.assertFalse(warrants_requested_input(second))

    def test_target_time_sample_passes(self):
        self.assertTrue(warrants_target_value(MetricReceipt(12, 12, 7, False)))

    def test_earlier_sample_needs_supplied_stability(self):
        self.assertFalse(warrants_target_value(MetricReceipt(10, 12, 7, False)))
        self.assertTrue(warrants_target_value(MetricReceipt(10, 12, 7, True)))

    def test_future_sample_cannot_warrant_earlier_target(self):
        self.assertFalse(warrants_target_value(MetricReceipt(13, 12, 7, True)))

    def test_negative_ticks_are_rejected(self):
        with self.assertRaises(ValueError):
            MetricReceipt(-1, 0, 7, False)

    def test_examples_keep_failures_visible(self):
        self.assertEqual(
            examples(),
            {
                "exact_input": True,
                "fallback_input": False,
                "stale_metric": False,
                "stable_metric": True,
            },
        )


if __name__ == "__main__":
    unittest.main()
