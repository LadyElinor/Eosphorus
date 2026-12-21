import itertools
import unittest

from collective_attribution import assess


class CollectiveAttributionTests(unittest.TestCase):
    def test_two_members_collective_act(self):
        r = assess(["a", "b"], member_performance_required=True)
        self.assertEqual(r.certain, set())
        self.assertEqual(r.possible, {"a", "b"})

    def test_explicit_observation_not_every_member(self):
        r = assess(["a", "b"], ["a"], member_performance_required=True)
        self.assertEqual(r.certain, {"a"})
        self.assertEqual(r.possible, {"a", "b"})

    def test_last_member_only_with_required_performance(self):
        self.assertEqual(assess(["a", "b"], excluded=["a"]).certain, set())
        r = assess(["a", "b"], excluded=["a"], member_performance_required=True)
        self.assertEqual(r.certain, {"b"})
        self.assertEqual(r.excluded, {"a"})

    def test_empty_roster_and_all_excluded(self):
        self.assertEqual(assess([]).possible, set())
        self.assertEqual(assess(["a"], excluded=["a"]).possible, set())
        for roster, excluded in (([], []), (["a"], ["a"])):
            with self.assertRaises(ValueError):
                assess(roster, excluded=excluded, member_performance_required=True)

    def test_preserve_conflict_and_scope(self):
        for yes, no in ((["a"], ["a"]), (["other"], []), ([], ["other"])):
            with self.assertRaises(ValueError):
                assess(["a"], yes, no)

    def test_invalid_keys(self):
        for roster in ([""], ["a", "a"], [1]):
            with self.assertRaises(ValueError):
                assess(roster)
        with self.assertRaises(TypeError):
            assess("actor")
        with self.assertRaises(TypeError):
            assess(["a"], member_performance_required=1)

    def test_exhaustive_finite_model(self):
        roster = ("a", "b", "c")
        worlds = [frozenset(a for a, bit in zip(roster, bits) if bit)
                  for bits in itertools.product((False, True), repeat=3)]
        for states in itertools.product(("yes", "no", "unknown"), repeat=3):
            yes = {a for a, state in zip(roster, states) if state == "yes"}
            no = {a for a, state in zip(roster, states) if state == "no"}
            for required in (False, True):
                consistent = [w for w in worlds if yes <= w and not no & w
                              and (not required or w)]
                if not consistent:
                    with self.assertRaises(ValueError):
                        assess(roster, yes, no, member_performance_required=required)
                    continue
                result = assess(roster, yes, no, member_performance_required=required)
                self.assertEqual(result.certain, set.intersection(*(set(w) for w in consistent)))
                self.assertEqual(result.possible, set.union(*(set(w) for w in consistent)))
                self.assertEqual(result.excluded, set(roster) - result.possible)
