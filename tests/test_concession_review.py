import itertools
import unittest
from dataclasses import replace
from fractions import Fraction

from concession_review import (
    Review, assess, comparison_delta, audit_cash, Payment, TollSpan,
    floor_factor, Project, attribution, funding_tag, GATES, ValuationScenario, scenario_matrix,
)


READY = Review((2,) * 8, True, True, True, True, True, True, 10, 2, 2)


class ConcessionReviewTests(unittest.TestCase):
    def test_all_complete_rubrics(self):
        for grades in itertools.product(range(3), repeat=8):
            result = assess(replace(READY, grades=grades))
            total = sum(grades)
            self.assertEqual(result["score"], total)
            self.assertEqual(result["band"], "reject" if total <= 8 else
                             "renegotiate" if total <= 12 else "guardrails")
            eligible = total >= 13 and 0 not in grades and grades[:2] == (2, 2)
            self.assertEqual(result["disposition"] == "eligible_for_guardrailed_review", eligible)

    def test_unknown_is_not_zero(self):
        for index in range(8):
            grades = list(READY.grades)
            grades[index] = None
            result = assess(replace(READY, grades=tuple(grades)))
            self.assertIsNone(result["score"])
            self.assertIsNone(result["band"])
            self.assertEqual(result["score_interval"], (14, 16))
            self.assertEqual(result["disposition"], "withhold_incomplete")

    def test_noncompensatory_gates(self):
        for gate in GATES:
            for value in (False, None):
                result = assess(replace(READY, **{gate: value}))
                self.assertEqual(result["score"], 16)
                self.assertIn(gate, result["blockers"])
                self.assertEqual(result["disposition"], "conditional_or_renegotiate")
        for delta in (None, 0, -1):
            self.assertIn("advantage_not_positive_and_known",
                          assess(replace(READY, risk_adjusted_delta=delta))["blockers"])
        for revision in (None, 1, 3):
            self.assertIn("amendment_audit_not_current",
                          assess(replace(READY, audited_revision=revision))["blockers"])

    def test_counterfactual_reversal(self):
        self.assertEqual(comparison_delta(100, 90), 10)
        self.assertEqual(comparison_delta(100, 110), -10)

    def test_matched_matrix_discloses_sign_reversal(self):
        rows = [ValuationScenario("low", 150, 100, 500, 400, 100, 110),
                ValuationScenario("base", 200, 200, 500, 400, 110, 100),
                ValuationScenario("high", 300, 300, 500, 400, 120, 100)]
        r = scenario_matrix(list(reversed(rows)), common_basis=True)
        self.assertEqual(r["comparable_deltas"], {"low": -10, "base": 10, "high": 20})
        self.assertTrue(r["sign_reversal"])
        self.assertIsNone(scenario_matrix(rows, common_basis=None)["comparable_deltas"])
        with self.assertRaises(ValueError):
            scenario_matrix([rows[0], rows[0], rows[2]], common_basis=True)
        with self.assertRaises(ValueError):
            scenario_matrix([replace(rows[0], public_toll_growth_bps=350), *rows[1:]],
                            common_basis=True)

    def test_cash_excludes_future_commitment(self):
        payments = [Payment("original", 1, 3800, "received"),
                    Payment("amendment", 2, 300, "received"),
                    Payment("later", 4, 400, "committed")]
        spans = [TollSpan(0, 2, 5500), TollSpan(2, 3, 1000)]
        result = audit_cash(0, 3, payments, spans, cash_roster_checked=True,
                            toll_scope_checked=True)
        self.assertEqual(result["received_total"], 4100)
        self.assertEqual(result["gross_toll_total"], 6500)
        self.assertEqual(result["outstanding_commitments"], (("later", 4, 400),))

    def test_cash_unresolved_and_scope(self):
        p = [Payment("receipt", 0, 3, "received"), Payment("pending", 1, None, "unresolved")]
        for cash_flag, toll_flag in itertools.product((True, False, None), repeat=2):
            r = audit_cash(0, 2, p, [TollSpan(0, 1, 4)], cash_roster_checked=cash_flag,
                           toll_scope_checked=toll_flag)
            self.assertEqual(r["known_received_subtotal"], 3)
            self.assertIsNone(r["received_total"])
            self.assertIsNone(r["gross_toll_total"])
        r = audit_cash(0, 2, [], [TollSpan(0, 2, None)], cash_roster_checked=True,
                       toll_scope_checked=True)
        self.assertEqual(r["received_total"], 0)
        self.assertIsNone(r["gross_toll_total"])

    def test_duplicate_overlap_and_future_receipt_rejected(self):
        with self.assertRaises(ValueError):
            audit_cash(0, 2, [Payment("x", 0, 2, "received")] * 2, [],
                       cash_roster_checked=True, toll_scope_checked=True)
        with self.assertRaises(ValueError):
            audit_cash(0, 3, [], [TollSpan(0, 2, 2), TollSpan(1, 3, 3)],
                       cash_roster_checked=True, toll_scope_checked=True)
        with self.assertRaises(ValueError):
            audit_cash(0, 2, [Payment("future", 2, 3, "received")], [],
                       cash_roster_checked=True, toll_scope_checked=True)

    def test_floor_ratchet_is_exact_but_not_revenue(self):
        old = floor_factor((200,))
        new = floor_factor((150, 150))
        self.assertEqual(new, Fraction(1030225, 1000000))
        self.assertGreater(new, old)
        self.assertLess(120 * 50, 100 * 100)

    def test_attribution_exclusive_and_missing(self):
        projects = [Project("lease", True, 100, 0, 0),
                    Project("cofunded", True, 50, 50, 0),
                    Project("formula", True, 0, 100, 0),
                    Project("other", True, 0, 50, 50),
                    Project("unknown", True, None, 100, 0),
                    Project("planned", False, 100, 0, 0),
                    Project("unverified", None, 100, 0, 0)]
        self.assertEqual(attribution(projects), {
            "lease": "lease_only", "cofunded": "cofunded",
            "formula": "federal_formula_only", "other": "other_nonlease",
            "unknown": "unresolved", "planned": "not_completed",
            "unverified": "completion_unverified",
        })
        with self.assertRaises(ValueError):
            attribution([projects[0], projects[0]])
        self.assertEqual(funding_tag(Project("zero", True, 0, 0, 0)), "unresolved")

    def test_invalid_input_never_coerced(self):
        for kw in ({"grades": (2,) * 7}, {"grades": (True,) * 8},
                   {"grades": (3,) * 8}, {"risk_adjusted_delta": True},
                   {"revision": -1}, {"authority": 1}):
            with self.assertRaises(ValueError):
                replace(READY, **kw)
        with self.assertRaises(ValueError):
            Payment("x", 1, -1, "received")
        with self.assertRaises(ValueError):
            floor_factor((-1,))
        with self.assertRaises(ValueError):
            Project("x", True, -1, 0, 0)
