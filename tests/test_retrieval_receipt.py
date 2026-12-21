import itertools
import unittest

from retrieval_receipt import Coverage, RetrievalReceipt, Route, Target


class RetrievalReceiptTests(unittest.TestCase):
    target = Target("record", "v1")

    def receipt(self, returned, route=Route.DIRECT, checked=True,
                coverage=Coverage.FULL):
        return RetrievalReceipt(self.target, returned, route, checked, coverage)

    def test_wrong_body(self):
        self.assertFalse(self.receipt(Target("other", "v1")).target_reviewed)

    def test_wrong_revision(self):
        self.assertFalse(self.receipt(Target("record", "v2")).target_reviewed)

    def test_unchecked_same_key(self):
        self.assertFalse(self.receipt(self.target, checked=False).target_reviewed)

    def test_bound_mirror_or_redirect(self):
        for route in (Route.DIRECT, Route.REDIRECT, Route.MIRROR):
            self.assertTrue(self.receipt(self.target, route).target_reviewed)

    def test_related_full_body_only_context(self):
        r = self.receipt(Target("other", "v2"), Route.RELATED)
        self.assertTrue(r.related_body_read)
        self.assertFalse(r.target_reviewed)

    def test_metadata_and_partial_never_full(self):
        for coverage in (Coverage.NONE, Coverage.METADATA, Coverage.PARTIAL):
            self.assertFalse(self.receipt(self.target, coverage=coverage).target_reviewed)

    def test_unknown_route_or_missing_identity(self):
        self.assertFalse(self.receipt(self.target, Route.UNKNOWN).target_reviewed)
        self.assertFalse(self.receipt(None).target_reviewed)

    def test_blank_keys_or_revisions(self):
        for key, revision in (("", "v1"), ("record", " ")):
            with self.assertRaises(ValueError):
                Target(key, revision)

    def test_complete_small_state_space(self):
        for route, returned, checked, coverage in itertools.product(
                Route, (None, self.target, Target("record", "v2"),
                        Target("other", "v1")), (False, True), Coverage):
            r = self.receipt(returned, route, checked, coverage)
            expected = (route in (Route.DIRECT, Route.REDIRECT, Route.MIRROR)
                        and returned == self.target and checked
                        and coverage is Coverage.FULL)
            self.assertEqual(r.target_reviewed, expected)
            self.assertEqual(r.related_body_read, route is Route.RELATED
                             and coverage in (Coverage.PARTIAL, Coverage.FULL))
            self.assertFalse(r.target_reviewed and r.related_body_read)
