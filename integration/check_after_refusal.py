"""AD-002. Test refusal, institutional work and prompts at the pinned Babalon revision."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest


BABALON_REVISION = "70aa0c4cf27ba79bbc315c1d08c0d2701fd3856e"


def revision(root: Path) -> str:
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(root), "rev-parse", "HEAD"],
        text=True,
    ).strip()


class AfterRefusalComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from babalon.remedy import review
        from babalon.remedy_questions import question_guide

        fixtures = BABALON / "tests" / "fixtures" / "commonwealth"
        cls.case = json.loads((fixtures / "owed-assistance.json").read_bytes())
        cls.register = json.loads((fixtures / "receiving-register.json").read_bytes())
        cls.review = staticmethod(review)
        cls.question_guide = staticmethod(question_guide)

    def report(self, case=None):
        return self.review(case or self.case, self.register, 6)

    def test_refusal_does_not_rewrite_delivery_or_inquiry(self):
        baseline = self.report()
        self.assertEqual(baseline["participation"]["further-contact"], "declined")
        self.assertEqual(baseline["delivery"]["status"], "credited_in_fixture")
        self.assertEqual(baseline["inquiry"]["status"], "open")
        for response in ("accepted", "declined", "unanswered"):
            changed = deepcopy(self.case)
            for choice in changed["participation"]:
                changed["participation"][choice] = response
            report = self.report(changed)
            self.assertEqual(report["delivery"], baseline["delivery"])
            self.assertEqual(report["inquiry"], baseline["inquiry"])

    def test_declined_contact_generates_no_participant_prompt(self):
        report = self.report()
        for mode in ("records", "invited"):
            guide = self.question_guide(report, mode)
            self.assertIsNone(guide["participant_prompt"])
            self.assertTrue(guide["office_questions"])
            self.assertTrue(all(
                question["owner"] != self.case["award"]["recipient"]
                for question in guide["office_questions"]
            ))

    def test_person_labor_condition_returns_work_to_institution(self):
        changed = deepcopy(self.case)
        changed["work"][0].update(
            bearer="affected-person",
            required=True,
            activity="Repeat the account in public.",
        )
        guide = self.question_guide(self.report(changed), "invited")
        self.assertIsNone(guide["participant_prompt"])
        first = guide["office_questions"][0]
        self.assertEqual(first["topic"], "participation_condition")
        self.assertEqual(first["owner"], changed["institution"])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_after_refusal.py BABALON_CHECKOUT")
    BABALON = Path(sys.argv[1]).resolve()
    if revision(BABALON) != BABALON_REVISION:
        raise SystemExit("source revision differs from AD-002 pin")
    sys.path.insert(0, str(BABALON))
    unittest.main(argv=[sys.argv[0]], verbosity=2)
