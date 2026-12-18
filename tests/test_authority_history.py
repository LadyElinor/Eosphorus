import unittest

from authority_history import GrantInterval, resolve_at


OLD = GrantInterval("old", "approval:ride", inserted_at=0, revoked_at=60)
NEW = GrantInterval("new", "approval:ride", inserted_at=120)


class AuthorityHistoryTests(unittest.TestCase):
    def test_future_replacement_does_not_erase_past_authority(self):
        self.assertEqual(resolve_at((OLD, NEW), "approval:ride", 30), OLD)

    def test_revocation_and_replacement_leave_a_gap(self):
        self.assertIsNone(resolve_at((OLD, NEW), "approval:ride", 60))
        self.assertIsNone(resolve_at((OLD, NEW), "approval:ride", 90))

    def test_later_query_resolves_replacement(self):
        self.assertEqual(resolve_at((OLD, NEW), "approval:ride", 120), NEW)

    def test_other_reference_does_not_resolve(self):
        self.assertIsNone(resolve_at((OLD, NEW), "approval:other", 30))

    def test_overlap_is_rejected_instead_of_sorted_away(self):
        overlapping = GrantInterval("overlap", "approval:ride", inserted_at=20)
        with self.assertRaisesRegex(ValueError, "multiple active grants"):
            resolve_at((OLD, overlapping), "approval:ride", 30)


if __name__ == "__main__":
    unittest.main()
