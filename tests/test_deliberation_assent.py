import unittest
from dataclasses import replace
from itertools import product

from deliberation_assent import Scope, Position, Response, unanimous


class DeliberationAssentTests(unittest.TestCase):
    scope = Scope(0, 1, 5, 9)
    one = Response(1, 0, 1, 8, Position.SUPPORT, True)
    two = Response(2, 0, 1, 9, Position.SUPPORT, True)

    def test_identical_first_readings_and_recorder_different_final_records(self):
        summary = (((1, Position.SUPPORT), (2, Position.SUPPORT)), 1, Position.SUPPORT)
        good = (summary, (self.one, self.two))
        silent = (summary, (self.one,))
        dissent = (summary, (self.one, replace(self.two, position=Position.OPPOSE)))
        self.assertEqual(good[0], silent[0])
        self.assertEqual(good[0], dissent[0])
        self.assertTrue(unanimous(True, self.scope, [1, 2], good[1]))
        self.assertFalse(unanimous(True, self.scope, [1, 2], silent[1]))
        self.assertFalse(unanimous(True, self.scope, [1, 2], dissent[1]))

    def test_exact_scope_and_inclusive_window(self):
        for bad in (replace(self.two, matter=1), replace(self.two, revision=0),
                    replace(self.two, day=4), replace(self.two, day=10)):
            self.assertFalse(unanimous(True, self.scope, [1, 2], [self.one, bad]))
        self.assertTrue(unanimous(True, self.scope, [1, 2], [replace(self.one, day=5), self.two]))

    def test_disputed_and_duplicate_responses(self):
        good = [self.one, self.two]
        self.assertTrue(unanimous(True, self.scope, [1, 2], good + [self.two]))
        for bad in (replace(self.two, verified=False), replace(self.two, position=Position.OPPOSE),
                    replace(self.two, position=Position.ABSTAIN)):
            self.assertFalse(unanimous(True, self.scope, [1, 2], good + [bad]))

    def test_missing_unknown_and_empty_roster(self):
        self.assertFalse(unanimous(True, self.scope, [1, 2], [self.one]))
        self.assertFalse(unanimous(True, self.scope, [1], [self.one, self.two]))
        self.assertFalse(unanimous(True, self.scope, [], []))
        self.assertFalse(unanimous(False, self.scope, [1, 2], [self.one, self.two]))

    def test_inverted_window(self):
        self.assertFalse(unanimous(True, Scope(0, 1, 9, 5), [1, 2], [self.one, self.two]))

    def test_small_exhaustive_contrasts(self):
        scope = Scope(0, 1, 1, 1)
        pool = [Response(person, 0, rev, day, pos, checked)
                for person, rev, day, pos, checked in
                product((1, 2), (0, 1), (0, 1), Position, (False, True))]
        for checked, roster in product((False, True), ((), (1,), (2,), (1, 2))):
            for n in range(3):
                for rows in product(pool, repeat=n):
                    expected = (checked and bool(roster)
                                and {r.reviewer for r in rows} == set(roster)
                                and all((r.revision, r.day, r.position, r.verified)
                                        == (1, 1, Position.SUPPORT, True) for r in rows))
                    self.assertEqual(unanimous(checked, scope, roster, rows), expected)

    def test_malformed_records(self):
        for args in ((True, 0, 1, 8, Position.SUPPORT, True),
                     (1, 0, 1, 8, "support", True),
                     (1, 0, 1, 8, Position.SUPPORT, 1)):
            with self.assertRaises(ValueError):
                Response(*args)
        with self.assertRaises(ValueError):
            unanimous(True, self.scope, [1, 2], [self.one, {}])
