import unittest
from inquiry_coverage import account, Finding


class InquiryCoverageTests(unittest.TestCase):
    def test_empty_search_in_nonempty_packet(self):
        for annotation in (True, False, None):
            r = account({"a": annotation}, [])
            self.assertEqual(r.finding, Finding.OPEN)
            self.assertEqual(r.unreviewed, {"a"})

    def test_challenge_repeats_source(self):
        r = account({"a": False, "b": True},
                    [("source", "a"), ("challenge", "a")])
        self.assertEqual((r.visits, r.challenge_returns, r.reviewed),
                         (2, 1, {"a"}))
        self.assertEqual(r.finding, Finding.OPEN)

    def test_retrieval_role_is_not_semantic_annotation(self):
        for role in ("source", "challenge", "affected"):
            self.assertEqual(account({"a": True}, [(role, "a")]).finding,
                             Finding.COUNTEREXAMPLE)
            self.assertEqual(account({"a": False}, [(role, "a")]).finding,
                             Finding.NO_DESIGNATED_COUNTEREXAMPLE)

    def test_identical_partial_receipts_different_complete_packets(self):
        a = account({"read": False, "unread": False}, [("source", "read")])
        b = account({"read": False, "unread": True}, [("source", "read")])
        self.assertEqual(a, b)
        self.assertEqual(a.finding, Finding.OPEN)

    def test_unresolved_annotation_blocks_negative(self):
        r = account({"a": None}, [("challenge", "a")])
        self.assertEqual(r.unknown, {"a"})
        self.assertEqual(r.finding, Finding.OPEN)

    def test_positive_lead_survives_incomplete_review(self):
        r = account({"a": True, "b": None}, [("source", "a")])
        self.assertEqual(r.finding, Finding.COUNTEREXAMPLE)
        self.assertEqual(r.unreviewed, {"b"})

    def test_empty_declared_packet_only(self):
        self.assertEqual(account({}, []).finding,
                         Finding.NO_DESIGNATED_COUNTEREXAMPLE)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            account({}, [("source", "absent")])
        with self.assertRaises(ValueError):
            account({"a": 0}, [])
