import unittest

from bounded_claim import (
    ClaimKind,
    IntervalCertificate,
    endpoint_record_covers_middle,
    examples,
    supports_claim,
    warrants_interval,
)


class BoundedClaimTests(unittest.TestCase):
    def setUp(self):
        self.full = IntervalCertificate("r9", 256, 1024, True, True, True)

    def test_exact_interval_and_subinterval_pass(self):
        self.assertTrue(
            warrants_interval(self.full, revision="r9", left=256, right=1024)
        )
        self.assertTrue(
            warrants_interval(self.full, revision="r9", left=400, right=800)
        )

    def test_outside_reversed_and_changed_revision_fail(self):
        self.assertFalse(
            warrants_interval(self.full, revision="r9", left=200, right=800)
        )
        self.assertFalse(
            warrants_interval(self.full, revision="r9", left=800, right=400)
        )
        self.assertFalse(
            warrants_interval(self.full, revision="r8", left=400, right=800)
        )

    def test_each_receipt_condition_is_required(self):
        for field in ("all_positions_checked", "replayed", "assumptions_recorded"):
            values = dict(
                revision="r9",
                left=256,
                right=1024,
                all_positions_checked=True,
                replayed=True,
                assumptions_recorded=True,
            )
            values[field] = False
            certificate = IntervalCertificate(**values)
            self.assertFalse(
                warrants_interval(
                    certificate, revision="r9", left=256, right=1024
                )
            )

    def test_endpoints_need_a_separate_interior_check(self):
        self.assertFalse(
            endpoint_record_covers_middle((True, True), all_positions_checked=False)
        )
        self.assertTrue(
            endpoint_record_covers_middle((True, True), all_positions_checked=True)
        )

    def test_bounded_certificate_does_not_support_recurrence(self):
        self.assertFalse(
            supports_claim(
                self.full, revision="r9", kind=ClaimKind.RECURRING
            )
        )

    def test_reversed_certificate_is_rejected(self):
        with self.assertRaises(ValueError):
            IntervalCertificate("r9", 1024, 256, True, True, True)

    def test_examples_keep_all_failures_visible(self):
        self.assertEqual(
            examples(),
            {
                "inside": True,
                "outside": False,
                "endpoints_only": False,
                "recurring": False,
            },
        )


if __name__ == "__main__":
    unittest.main()
