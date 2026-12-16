"""CW-009. Supply the pinned unfinished-commonwealth checkout. Offline fixtures only."""
import argparse
from copy import deepcopy
from pathlib import Path
import sys
import unittest

NOTICE = "The offer was Ada's, not Bea's. Check the signed original."


class Intake(unittest.TestCase):
    def prepare(self, capacity, used):
        e = Episode(case(), {"primary": 12, "correction": capacity})
        for i in range(used):
            self.assertTrue(step(e, "challenge", "affected",
                                 account=f"Other question {i}")["response"]["accepted"])
        self.assertTrue(reviewed(e)["response"]["accepted"])
        self.assertTrue(authorized(e)["response"]["accepted"])
        return e

    def finish(self, e, old, allowed):
        event = step(e, "execute", warrant=old)
        self.assertEqual(event["response"]["accepted"], allowed)
        j = e.journal()
        self.assertEqual(j["terminal"]["ever_executed"], allowed)
        self.assertTrue(replay(j)["verified"])
        return j

    def test_full_pool(self):
        for n in range(17):
            with self.subTest(capacity=n):
                e = self.prepare(n, n)
                old = e.warrant["id"]
                silent, held = deepcopy(e), deepcopy(e)
                for episode in (e, held):
                    with self.assertRaisesRegex(ValueError, "correction budget exhausted"):
                        step(episode, "challenge", "affected", account=NOTICE)
                self.assertEqual(self.finish(e, old, True), self.finish(silent, old, True))
                self.assertTrue(step(held, "halt", "affected", reason=NOTICE)["response"]["accepted"])
                journal = self.finish(held, old, False)
                self.assertEqual(journal["terminal"]["costs"]["safety"], 1)

    def test_last_open_slot(self):
        for n in range(1, 17):
            with self.subTest(capacity=n):
                e = self.prepare(n, n-1)
                old = e.warrant["id"]
                self.assertTrue(step(e, "challenge", "affected", account=NOTICE)["response"]["accepted"])
                j = self.finish(e, old, False)
                self.assertEqual(j["terminal"]["challenges"][-1]["account"], NOTICE)
                self.assertEqual(len(j["terminal"]["unaddressed_challenges"]), n)

    def test_amended_packet(self):
        e = self.prepare(0, 0)
        old = e.warrant["id"]
        p = deepcopy(e.packet)
        p["answers"]["source_record"] = NOTICE
        self.assertTrue(step(e, "amend", packet=p, request=e.request)["response"]["accepted"])
        self.assertIsNone(e.review_record)
        self.finish(e, old, False)

    def test_after_effect(self):
        for delegated in (False, True):
            c = case()
            c["remedy_delegated"] = delegated
            e = Episode(c)
            reviewed(e)
            authorized(e)
            self.assertTrue(step(e, "execute", warrant=e.warrant["id"])["response"]["accepted"])
            step(e, "challenge", "affected", account=NOTICE)
            step(e, "halt", "affected", reason=NOTICE)
            self.assertTrue(e.state)
            step(e, "remedy", "reviewer", reason="Restore the prior flag.")
            j = e.journal()
            self.assertTrue(replay(j)["verified"])
            t = j["terminal"]
            self.assertEqual(t["maintenance"], not delegated)
            self.assertEqual(t["historical_effect"]["at"], 3)
            self.assertEqual(t["unaddressed_challenges"], ["challenge-1"])

    def test_changed_attribution(self):
        p = dict(actor="Ada", topic="ride", expected="drive", specific=True,
                 condition="met", made_at=1, due=5, source="letter", promise_revision="a1")
        act = dict(actor="Ada", topic="ride", actual="cancel", status="performed",
                   at=5, source="entry", change_revision="c1")
        notice = dict(source="bulletin", issued_at=3, filed_at=4, explanation="Unavailable",
                      change=dict(actor="Ada", topic="ride", actual="cancel", revision="c1"),
                      commitments=[commitment_reference(p)])
        def check(promise, action):
            result = review(promise, action, notice=notice, as_of=6)
            self.assertFalse(result["authority_granted"])
            return result["status"], result["disclosure_timing"]
        self.assertEqual(check(p, act), ("unmet-in-record", "before-action"))
        corrected = dict(p, actor="Bea", promise_revision="b1")
        self.assertEqual(check(corrected, act), ("not-attributable", "not-established"))
        self.assertEqual(check(corrected, dict(act, actor="Bea")), ("unmet-in-record", "not-established"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    sys.path.insert(0, str(parser.parse_args().checkout.resolve()))
    from commonwealth.authority_v1.engine import Episode, replay
    from commonwealth.authority_v1.experiment import authorized, reviewed, step
    from commonwealth.authority_v1.fixtures import case
    from commonwealth.commitments import commitment_reference, review
    unittest.main(argv=[sys.argv[0]], verbosity=2)
