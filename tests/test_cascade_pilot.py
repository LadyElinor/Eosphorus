from copy import deepcopy
import unittest

import cascade_pilot as p


class PilotTests(unittest.TestCase):
    def setUp(self):
        self.plan = p.freeze()
        self.key, self.rows = p.deposit(self.plan)

    def test_balanced_and_synthetic(self):
        self.assertEqual(len(self.plan["order"]), 92)
        self.assertEqual(len(self.rows), 276)
        self.assertEqual(self.plan["design"]["inference_calls"], 0)
        self.assertFalse(self.plan["design"]["live"])
        self.assertTrue(all(set(r) == {"case", "alias", "reply"} for r in self.rows))
        for case in self.plan["order"]:
            self.assertEqual({self.key[case, a] for a in "ABC"}, set(p.ARMS))

    def test_replay_with_fresh_aliases(self):
        a, b = p.rehearse(self.plan), p.rehearse(self.plan)
        self.assertEqual(a, b)
        self.assertEqual(a["model_calls"], 0)
        self.assertFalse(a["independent_trial"])
        self.assertEqual(a["live_status"], "pending")
        self.assertEqual(sum(c["planned"] for c in a["totals"].values()), 276)

    def test_plan_drift(self):
        for field, value in (("order", []), ("answer_digest", "changed"), ("planned_cells", 1)):
            with self.assertRaises(ValueError):
                p.deposit(dict(self.plan, **{field: value}))
        changed = deepcopy(self.plan)
        changed["design"]["live"] = True
        with self.assertRaises(ValueError):
            p.rehearse(changed)

    def test_envelopes_fail_closed(self):
        for rows in (self.rows[:-1], self.rows + self.rows[:1],
                     [dict(self.rows[0], alias="Z")] + self.rows[1:],
                     [dict(self.rows[0], arm="current")] + self.rows[1:]):
            with self.assertRaises(ValueError):
                p.mask_score(self.plan, rows)

    def test_key_must_match_prior_assignment(self):
        scores = p.mask_score(self.plan, self.rows)
        commitment = p.digest(sorted(self.key.items()))
        case = self.plan["order"][0]
        self.key[case, "A"] = self.key[case, "B"]
        for code in (commitment, p.digest(sorted(self.key.items()))):
            with self.assertRaises(ValueError):
                p.open_scores(self.plan, scores, self.key, code, p.digest(sorted(scores.items())))

    def test_duty_vs_owner_and_direction(self):
        wanted = dict(blockers=["stay"], jobs={"pay": 8, "ask": 4})
        result = p.judge(wanted, dict(blockers=[], jobs={"pay": 3}))
        self.assertEqual(result["lost"], ["ask"])
        self.assertEqual(result["wrong_owner"], ["pay"])
        self.assertTrue(result["false_clearance"])
        self.assertFalse(result["false_hold"])
        for bad in (None, {}, dict(blockers=[], jobs={"pay": True}),
                    dict(blockers=["stay", "stay"], jobs={})):
            row = p.judge(wanted, bad)
            self.assertFalse(row["exact"])
            self.assertNotIn("false_clearance", row)

    def test_diagnostic_controls(self):
        totals = p.rehearse(self.plan)["totals"]
        self.assertEqual(totals["review/current"]["exact"], 12)
        self.assertEqual(totals["transfer/current"]["exact"], 80)
        self.assertEqual(totals["review/previous"]["false_clearance"], 4)
        self.assertEqual(totals["review/previous"]["false_hold"], 5)
        self.assertEqual(totals["transfer/previous"]["false_clearance"], 40)
        self.assertEqual(totals["review/fault-injection"]["timeout"], 1)
        self.assertEqual(totals["review/fault-injection"]["invalid"], 1)
        self.assertEqual(totals["transfer/fault-injection"]["lost"], 8)
        self.assertEqual(totals["transfer/fault-injection"]["wrong_owner"], 4)

    def test_modified_score_rejected_before_opening(self):
        scores = p.mask_score(self.plan, self.rows)
        sealed = p.digest(sorted(scores.items()))
        scores[next(iter(scores))]["exact"] = "changed"
        with self.assertRaisesRegex(ValueError, "masked scores changed"):
            p.open_scores(self.plan, scores, self.key, p.digest(sorted(self.key.items())), sealed)

    def test_v1_commitments(self):
        report = p.rehearse(self.plan)
        self.assertEqual(report["plan_digest"],
                         "40af0676a7b7bf3e6c9ac5a06ab4636507f9f93a75c3acec893090e40538201d")
        self.assertEqual(report["result_digest"],
                         "b613c52f9b86ccfa33ca4962450ca5a3784234e0ad8e9d87aa2e7fe4c4fe48f2")
