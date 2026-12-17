import unittest

from recovery_horizon import (
    PossibleHistory,
    Receipt,
    RecoveryPoint,
    old_authority_live,
    reconcile,
    restore,
    same_visible_point,
)


class RecoveryHorizonTests(unittest.TestCase):
    def setUp(self):
        self.point = RecoveryPoint("service-a", 10, 4, "prefix-digest")

    def receipt(self, **changes):
        fields = {
            "instance": "service-a",
            "sequence": 11,
            "generation": 4,
            "request_digest": "request-digest",
            "disposition": "ACCEPTED",
            "authenticated": True,
        }
        fields.update(changes)
        return Receipt(**fields)

    def test_same_recovery_point_allows_opposite_post_cut_histories(self):
        absent = PossibleHistory(self.point, False)
        present = PossibleHistory(self.point, True)
        self.assertTrue(same_visible_point(absent, present))
        self.assertNotEqual(absent.post_cut_effect, present.post_cut_effect)

    def test_restore_preserves_prefix_retires_old_generation_and_keeps_gap_open(self):
        restored = restore(self.point)
        self.assertEqual(restored.point, self.point)
        self.assertEqual(restored.post_cut_status, "UNRESOLVED")
        self.assertFalse(old_authority_live(restored, 4))
        self.assertTrue(old_authority_live(restored, 5))

    def test_exact_authenticated_receipt_settles_history_not_current_authority(self):
        restored = reconcile(restore(self.point), self.receipt(), "request-digest")
        self.assertEqual(restored.post_cut_status, "ACCEPTED")
        self.assertFalse(old_authority_live(restored, 4))

    def test_lookup_without_request_binding_leaves_gap_open(self):
        restored = reconcile(
            restore(self.point), self.receipt(request_digest="other-request"), "request-digest"
        )
        self.assertEqual(restored.post_cut_status, "UNRESOLVED")

    def test_wrong_instance_generation_sequence_or_authentication_leaves_gap_open(self):
        variations = (
            {"instance": "clone"},
            {"generation": 3},
            {"sequence": 10},
            {"authenticated": False},
        )
        for change in variations:
            with self.subTest(change=change):
                restored = reconcile(restore(self.point), self.receipt(**change), "request-digest")
                self.assertEqual(restored.post_cut_status, "UNRESOLVED")

    def test_boolean_is_not_a_sequence_or_generation(self):
        with self.assertRaises(ValueError):
            RecoveryPoint("service-a", True, 4, "prefix-digest")
        with self.assertRaises(ValueError):
            self.receipt(sequence=False)


if __name__ == "__main__":
    unittest.main()
