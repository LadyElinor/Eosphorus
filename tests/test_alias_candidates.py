import itertools
import unittest

from alias_candidates import lookup_alias


class AliasCandidatesTests(unittest.TestCase):
    def lookup(self, rows, alias="X", *, checked=True, complete=True):
        return lookup_alias(rows, alias, scope_checked=checked,
                            roster_complete=complete)

    def test_collision_never_selects_winner_in_any_order(self):
        for rows in itertools.permutations([("X", "a"), ("X", "b"), ("Q", "c")]):
            result = self.lookup(rows)
            self.assertEqual(result.candidates, frozenset({"a", "b"}))
            self.assertIsNone(result.unique_in_roster)
            self.assertIsNone(result.scoped_candidate)

    def test_repeated_same_key_not_rival(self):
        result = self.lookup([("X", "a"), ("X", "a"), ("Q", "a")])
        self.assertEqual(result.scoped_candidate, "a")

    def test_incomplete_roster_preserves_unique_observation(self):
        result = self.lookup([("X", "a")], complete=False)
        self.assertEqual(result.unique_in_roster, "a")
        self.assertIsNone(result.scoped_candidate)

    def test_unchecked_scope_blocks_candidate(self):
        self.assertIsNone(self.lookup([("X", "a")], checked=False).scoped_candidate)

    def test_empty_roster(self):
        self.assertEqual(self.lookup([]).candidates, frozenset())
        self.assertIsNone(self.lookup([]).scoped_candidate)

    def test_rival_reopens_uniqueness(self):
        rows = [("X", "a")]
        self.assertEqual(self.lookup(rows).scoped_candidate, "a")
        self.assertIsNone(self.lookup(rows + [("X", "b")]).scoped_candidate)

    def test_exact_matching_without_normalization(self):
        result = self.lookup([("x", "a"), (" X", "b"), ("X", "c")])
        self.assertEqual(result.candidates, frozenset({"c"}))

    def test_no_blank_inputs(self):
        for rows, alias in [([], " "), ([("", "a")], "X"), ([("X", "")], "X")]:
            with self.subTest(rows=rows, alias=alias), self.assertRaises(ValueError):
                self.lookup(rows, alias)

    def test_exhaustive_three_key_roster_and_flags(self):
        universe = [("X", "a"), ("X", "b"), ("X", "c")]
        for include in itertools.product([False, True], repeat=3):
            rows = [row for row, keep in zip(universe, include) if keep]
            for checked, complete in itertools.product([False, True], repeat=2):
                result = self.lookup(rows, checked=checked, complete=complete)
                expected = frozenset(key for _, key in rows)
                self.assertEqual(result.candidates, expected)
                self.assertEqual(result.scoped_candidate,
                                 next(iter(expected)) if len(expected) == 1
                                 and checked and complete else None)
