import itertools
import unittest
from dataclasses import replace
from forecast_warrant import Scope, Scenario, Review, supports_scope, screen

SCOPE = Scope(1, 4, "lifecycle", 10, 2)
READY = Review(SCOPE, SCOPE, 3, 2, 4, 200, (1, 2),
               (Scenario(1, False, 50, True), Scenario(2, True, 200, True)),
               True, True, True, True, True, True)


class ForecastWarrantTests(unittest.TestCase):
    def test_positive(self):
        self.assertTrue(all(screen(READY).values()))

    def test_scope_cannot_be_promoted(self):
        for field, v in (("subject", 2), ("revision", 5), ("kind", "appropriation"),
                         ("horizon", 1), ("accounting_basis", 3)):
            s = replace(SCOPE, **{field: v})
            self.assertFalse(supports_scope(s, SCOPE))
            self.assertFalse(screen(replace(READY, reviewed_scope=s))["commitment_review"])
        a = replace(SCOPE, kind="appropriation")
        self.assertTrue(supports_scope(a, a))
        self.assertFalse(screen(replace(READY, scope=a, reviewed_scope=a))["commitment_review"])

    def test_revision_and_time(self):
        for now in (1, 5):
            self.assertFalse(screen(replace(READY, now=now))["commitment_review"])
        for now in (2, 4):
            self.assertTrue(screen(replace(READY, now=now))["commitment_review"])
        self.assertFalse(screen(replace(READY, scope=replace(SCOPE, revision=5)))["commitment_review"])

    def test_adverse_scenario_cannot_disappear(self):
        base, adverse = READY.scenarios
        for scenarios in ((base,), (), (base, replace(adverse, adverse=False)),
                          (replace(base, adverse=True), adverse),
                          (base, replace(adverse, independently_examined=None))):
            self.assertFalse(screen(replace(READY, scenarios=scenarios))["scenario_review"])
        self.assertFalse(screen(replace(READY, required_scenarios=(1,), scenarios=(base,)))["commitment_review"])

    def test_adverse_exposure_must_fit_limit(self):
        base, adverse = READY.scenarios
        r = replace(READY, scenarios=(base, replace(adverse, cost=201)))
        self.assertTrue(screen(r)["scenario_review"])
        self.assertFalse(screen(r)["within_limit"])
        self.assertFalse(screen(r)["commitment_review"])

    def test_all_three_valued_gates(self):
        fields = ("assumptions_challenged", "roster_verified", "lifecycle_complete",
                  "dissent_preserved", "objections_resolved", "exposure_authority")
        for vals in itertools.product((None, False, True), repeat=len(fields)):
            self.assertEqual(screen(replace(READY, **dict(zip(fields, vals))))["commitment_review"],
                             all(v is True for v in vals))

    def test_reject_invalid(self):
        for kwargs in ({"required_scenarios": (1, 1)}, {"scenarios": (READY.scenarios[0], READY.scenarios[0])},
                       {"limit": -1}, {"now": True}, {"dissent_preserved": "yes"}):
            with self.assertRaises(ValueError):
                replace(READY, **kwargs)
        with self.assertRaises(ValueError):
            replace(READY.scenarios[0], adverse=1)
