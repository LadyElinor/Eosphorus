from dataclasses import replace
import unittest

from uncertain_effect import Approval, Duty, Observation, experiment, reconsider, trial


class Handoff(unittest.TestCase):
    def test_three_histories_one_inbox(self):
        failed, paid, pending = [trial(w, "wait") for w in ("failed", "credited", "in-flight")]
        self.assertEqual(failed["check"], paid["check"])
        self.assertEqual(failed["check"], pending["check"])
        self.assertTrue(failed["unserved"])
        self.assertFalse(paid["unserved"])
        self.assertEqual(trial("in-flight", "blind")["duplicates"], 1)

    def test_late_receipt_is_not_a_late_effect(self):
        delayed = trial("credited", "same-key", receipt_tick=9)
        self.assertTrue(delayed["open_at_due"] and delayed["escalated"])
        self.assertFalse(delayed["open_at_end"] or delayed["unserved"])
        self.assertIn((4, "successor", "duplicate suppressed"), delayed["trace"])
        self.assertIn((5, "original", "duplicate suppressed"),
                      trial("in-flight", "same-key")["trace"])

    def test_matched_grid(self):
        rows = experiment()["trials"]
        self.assertEqual(len({(r["world"],r["fresh"],r["policy"],r["receipt_tick"])
                              for r in rows}), 48)
        for r in rows:
            self.assertTrue(r["late_actor_blocked"])
            self.assertEqual((r["duty"]["owner"], r["duty"]["due"]), (8, 7))
            self.assertEqual(r["duplicates"], int(r["policy"] == "blind" and
                             r["fresh"] and r["world"] != "failed"))
            self.assertEqual(r["unserved"], r["world"] == "failed" and
                             (not r["fresh"] or r["policy"] == "wait"))
            self.assertEqual(r["open_at_due"], bool(r["duplicates"] or
                             r["unserved"] or r["receipt_tick"] > 7))

    def test_recheck_even_when_officer_returns(self):
        duty = Duty().transfer(8, 3).transfer(3, 4)
        check = Observation(duty.key, 2, 4, 6, "same-key")
        papers = Approval(check, 3, 4, 8)
        self.assertEqual(reconsider(duty, 4, check, papers), "submit-same-key")
        for observation in [replace(check, tenure=0), replace(check, key=(42,1,51,40)),
                            replace(check, seen=3), replace(check, seen=5),
                            replace(check, through=3), replace(check, finding="conflict"),
                            replace(check, finding="unknown"), replace(check, finding="credited")]:
            self.assertNotEqual(reconsider(duty, 4, observation, replace(papers, basis=observation)),
                                "submit-same-key")
        for grant in [None, replace(papers, owner=8), replace(papers, revoked=4),
                      replace(papers, issued=3), replace(papers, expires=4),
                      replace(papers, basis=replace(check, finding="fenced-failure"))]:
            self.assertNotEqual(reconsider(duty, 4, check, grant), "submit-same-key")
