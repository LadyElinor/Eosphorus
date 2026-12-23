import itertools
import unittest
from dataclasses import replace
from service_reform import Cell, Duty, Review, screen, replace_provider, judgment, net_saving


READY = Review(1, 9, 1, 1, (1, 2), (Cell(1, 5, 5, True, True, True),
               Cell(2, 5, 5, True, True, True)), (10,), (Duty(10, True, False),),
               True, True, True, True, True, True, True)


class ServiceReformTests(unittest.TestCase):
    def test_positive(self):
        self.assertTrue(all(screen(READY).values()))

    def test_missing_cells_and_equal_aggregate(self):
        a, b = READY.cells
        for cells in ((a,), (), (replace(a, delivered=10), replace(b, delivered=0))):
            self.assertFalse(screen(replace(READY, cells=cells))["service_review"])

    def test_symmetric_and_access_gate(self):
        for field, v in itertools.product(
                ("denials_checked", "overpayments_checked", "human_review"), (False, None)):
            self.assertFalse(screen(replace(READY, cells=(replace(READY.cells[0], **{field: v}),
                                                        READY.cells[1])))["service_review"])

    def test_transition_all_gates(self):
        fields = ("roster_verified", "public_responsibility", "fallback_verified",
                  "burden_audited", "comparator_reviewed", "dissent_reviewed")
        for vals in itertools.product((None, False, True), repeat=len(fields)):
            self.assertEqual(screen(replace(READY, **dict(zip(fields, vals))))["service_review"],
                             all(v is True for v in vals))

    def test_unresolved_harm_not_cured_by_new_provider(self):
        old = replace(READY, duties=(Duty(10, None, None),))
        r = replace_provider(old, 2)
        self.assertEqual((r.public_owner, r.required_duties, r.duties),
                         (old.public_owner, old.required_duties, old.duties))
        self.assertFalse(screen(r)["service_review"])
        r = replace(r, reviewed_revision=r.revision)
        self.assertTrue(screen(r)["service_review"])
        self.assertFalse(screen(r)["closure_review"])

    def test_residual_conflicts_and_missing_roster(self):
        for resolved, conflict in itertools.product((None, False, True), repeat=2):
            r = replace(READY, duties=(Duty(10, resolved, conflict),))
            self.assertEqual(screen(r)["closure_review"], resolved is True and conflict is False)
        for r in (replace(READY, duties=()), replace(READY, duty_roster_verified=None),
                  replace(READY, required_duties=(), duties=(), duty_roster_verified=False)):
            self.assertFalse(screen(r)["closure_review"])
        self.assertTrue(screen(replace(READY, required_duties=(), duties=()))["closure_review"])

    def test_gross_net_cash_distinct(self):
        self.assertEqual(judgment(128, 49, 1, None), {"net_principal": 78, "cash_received": None})
        self.assertEqual(judgment(128, 49, 1, 90)["cash_received"], 90)
        self.assertEqual(judgment(1, 2, 0, None)["net_principal"], -1)

    def test_shifted_cost_reverses_apparent_saving(self):
        self.assertEqual(net_saving(100, 80, 5, 30, True), -15)
        self.assertIsNone(net_saving(100, 80, 5, 0, None))
        self.assertEqual(net_saving(100, 80, 5, 0, True), 15)

    def test_invalid_rosters_and_types(self):
        for kwargs in ({"required_cells": (1, 1)}, {"cells": (READY.cells[0], READY.cells[0])},
                       {"reviewed_revision": True}, {"burden_audited": 1}):
            with self.assertRaises(ValueError):
                replace(READY, **kwargs)
        with self.assertRaises(ValueError):
            replace_provider(READY, READY.provider)
        with self.assertRaises(ValueError):
            judgment(3, -1, 0, None)
