from copy import deepcopy
from unittest import TestCase
from unittest.mock import patch

import cascade_audit as audit
import cascade_pilot as pilot


class CascadeAuditTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = pilot.rehearse(pilot.freeze())
        cls.report = audit.audit(cls.raw)

    def test_all_failures_retained(self):
        failed = self.report["failures"]
        self.assertEqual(len(failed), 67)
        self.assertEqual(len({(r["case"], r["arm"]) for r in failed}), 67)
        self.assertEqual(failed, [r for r in self.raw["rows"] if not r["exact"]])
        self.assertFalse(self.report["independent_trial"])
        self.assertEqual(self.report["model_calls"], 0)

    def test_primary_and_directional_denominators(self):
        stats = self.report["families"]["review"]["totals"]["fault-injection"]
        self.assertEqual((stats["exact"], stats["planned"]), (8, 12))
        self.assertEqual((stats["answered_blocked"], stats["answered_clear"]), (5, 5))
        self.assertEqual((stats["timeout"], stats["invalid"]), (1, 1))
        self.assertEqual((stats["false_clearance"], stats["false_hold"]), (1, 1))

    def test_signed_paired_contrasts_and_ties(self):
        for family, expected in (("review", [(11, 1, 0), (4, 8, 0), (1, 3, 8)]),
                                 ("transfer", [(40, 40, 0), (12, 68, 0), (0, 52, 28)])):
            comparisons = self.report["families"][family]["paired"]
            for row, (wins, ties, losses) in zip(comparisons, expected, strict=True):
                self.assertEqual((row["wins"], row["ties"], row["losses"]), (wins, ties, losses))
                self.assertEqual(row["net"], wins - losses)
                self.assertEqual(row["items"], wins + ties + losses)
                self.assertEqual(row["units"], 40 if family == "transfer" else 12)
        self.assertEqual(comparisons[0]["omit_one_unit_pp"], [50, 50])

    def test_all_transfer_hazards_accounted_for(self):
        failed = [r for r in self.report["failures"] if r["case"].startswith("transfer/")]
        self.assertEqual(len(failed), 52)
        for r in failed:
            _, accepted, credit, tick, veto = r["case"].split("/")
            self.assertEqual(veto, "1")
            if r["arm"] == "previous":
                self.assertTrue(r["false_clearance"])
                self.assertEqual(r["missed"], ["authority-unverified"])
            elif r["lost"]:
                self.assertEqual((credit, r["lost"]), ("exact", ["investigateRule"]))
            else:
                self.assertEqual((accepted, credit, r["wrong_owner"]),
                                 ("1", "absent", ["verifyPayment"]))

    def test_cannot_relabel_or_edit_ledger(self):
        for change in ({"independent_trial": True}, {"model_calls": 1},
                       {"plan_digest": "edited"}, {"planned_cells": 275},
                       {"totals": {}}, {"rows": self.raw["rows"][:-1]}):
            with self.assertRaises(ValueError):
                audit.audit(dict(self.raw, **change))
        bad = deepcopy(self.raw)
        bad["rows"][0]["exact"] = not bad["rows"][0]["exact"]
        bad["result_digest"] = pilot.digest(bad["rows"])
        with self.assertRaises(ValueError):
            audit.audit(bad)

    def test_recount_rejects_changed_behavior(self):
        with patch.object(pilot, "simulate", return_value=None):
            with self.assertRaisesRegex(ValueError, "discrepancy"):
                audit.audit(self.raw)
