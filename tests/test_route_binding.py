import itertools
import unittest
from dataclasses import replace

from route_binding import Assessment, Leg, assess


class RouteBindingTests(unittest.TestCase):
    def setUp(self):
        self.a = Leg("intake", "examiner", "case-a", "issue-a",
                     "received-v1", "referred-v2", 1, 2, True)
        self.b = Leg("examiner", "board", "case-a", "issue-a",
                     "referred-v2", "reviewed-v3", 3, 4, True)

    def test_bound_chain(self):
        self.assertEqual(assess([self.a, self.b]),
                         Assessment(True, True, True, True, True))
        self.assertTrue(assess([self.a, self.b]).chain)

    def test_different_case(self):
        r = assess([self.a, replace(self.b, case="case-b")])
        self.assertTrue(r.office_path)
        self.assertFalse(r.same_scope)
        self.assertFalse(r.chain)

    def test_same_case_different_issue(self):
        r = assess([self.a, replace(self.b, issue="issue-b")])
        self.assertTrue(r.office_path)
        self.assertFalse(r.chain)

    def test_same_scope_wrong_intermediate_state(self):
        r = assess([self.a, replace(self.b, input_state="referred-v1")])
        self.assertTrue(r.office_path and r.same_scope)
        self.assertFalse(r.state_path)
        self.assertFalse(r.chain)

    def test_wrong_intermediate_office(self):
        r = assess([self.a, replace(self.b, source="other")])
        self.assertFalse(r.office_path)
        self.assertFalse(r.chain)

    def test_overlapping_or_reversed_recorded_times(self):
        self.assertFalse(assess([self.a, replace(self.b, start=1)]).ordered)
        self.assertFalse(assess([self.b, self.a]).chain)
        self.assertTrue(assess([self.a, replace(self.b, start=2)]).chain)

    def test_unchecked_leg(self):
        r = assess([self.a, replace(self.b, checked=False)])
        self.assertTrue(r.office_path and r.same_scope and r.state_path)
        self.assertFalse(r.all_checked)
        self.assertFalse(r.chain)

    def test_third_leg_must_bind(self):
        c = Leg("board", "registry", "case-a", "issue-a",
                "reviewed-v3", "entered-v4", 5, 6, True)
        self.assertTrue(assess([self.a, self.b, c]).chain)
        self.assertFalse(assess([self.a, self.b, replace(c, issue="new")]).chain)
        self.assertFalse(assess([self.a, self.b,
                                 replace(c, input_state="received-v1")]).chain)

    def test_single_leg_and_empty(self):
        self.assertTrue(assess([self.a]).chain)
        self.assertFalse(assess([replace(self.a, checked=False)]).chain)
        with self.assertRaises(ValueError):
            assess([])

    def test_invalid_leg(self):
        for r in (replace(self.a, start=-1), replace(self.a, finish=0),
                  replace(self.a, start=True), replace(self.a, checked=1),
                  replace(self.a, case=" "), replace(self.a, issue=" x"),
                  replace(self.a, output_state=""), None):
            with self.subTest(r=r), self.assertRaises(ValueError):
                assess([r])

    def test_exhaustive_two_leg_gate(self):
        for office, case, issue, state, time, checked in itertools.product(
                (False, True), repeat=6):
            b = replace(self.b, source="examiner" if office else "elsewhere",
                        case="case-a" if case else "case-b",
                        issue="issue-a" if issue else "issue-b",
                        input_state="referred-v2" if state else "referred-v1",
                        start=3 if time else 1, checked=checked)
            self.assertEqual(assess([self.a, b]).chain,
                             all((office, case, issue, state, time, checked)))
