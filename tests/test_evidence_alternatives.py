import unittest

from evidence_alternatives import assess


class EvidenceAlternativesTests(unittest.TestCase):
    def setUp(self):
        self.corpus = {"notice", "order", "minutes", "exception", "other"}
        self.targets = {"notice"}
        self.criteria = {"scope": (frozenset({"notice", "exception"}),
                                   frozenset({"order", "minutes"})),
                         "unknown": ()}

    def check(self, visits):
        return assess(self.corpus, visits, self.targets, self.criteria)

    def test_designated_hit_not_sufficient(self):
        a = self.check(["notice"])
        self.assertEqual(a.target_hits, 1)
        self.assertEqual(a.satisfied, frozenset())

    def test_alternative_complete_without_designated_target(self):
        b = self.check(["order", "minutes"])
        self.assertEqual(b.target_hits, 0)
        self.assertEqual(b.satisfied, {"scope"})

    def test_incomplete_alternative(self):
        self.assertEqual(self.check(["order", "exception"]).satisfied, set())

    def test_one_complete_route(self):
        self.assertEqual(self.check(["notice", "exception"]).satisfied, {"scope"})

    def test_multiple_routes_no_double_credit(self):
        a = self.check(["notice", "exception", "order", "minutes", "notice"])
        self.assertEqual(a.satisfied, {"scope"})
        self.assertEqual(a.target_hits, 1)

    def test_empty_visits_and_unknown_criterion(self):
        a = self.check([])
        self.assertEqual(a.unresolved, {"scope", "unknown"})

    def test_unknown_visit(self):
        with self.assertRaises(ValueError):
            self.check(["new"])

    def test_unknown_target_and_route(self):
        with self.assertRaises(ValueError):
            assess(self.corpus, [], {"absent"}, self.criteria)
        with self.assertRaises(ValueError):
            assess(self.corpus, [], set(), {"x": (frozenset({"absent"}),)})

    def test_empty_route_rejected(self):
        with self.assertRaises(ValueError):
            assess(self.corpus, [], set(), {"x": (frozenset(),)})
