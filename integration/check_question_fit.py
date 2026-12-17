"""BA-002. Reconcile full Babalon reports and test independently worded routing."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest


BABALON_REVISION = "70aa0c4cf27ba79bbc315c1d08c0d2701fd3856e"
ATTRIBUTION_SHA256 = "ddb676b72d74f51c69ce7a30ca5bc117fb91f3c6be1f71fe24f3b29f909f865b"
LAST_CREDIT_SHA256 = "b4f9b33e1c5c11087fdbc60182063c378b64df23b1646305a82cf3c94d1ec0ee"

CHALLENGE = {
    "journal": [
        "Derive the lateness total directly from the chronological entries.",
        "Recompute tardiness from the underlying sequence of recorded times.",
        "What number follows from the raw arrival-and-finish chronology?",
    ],
    "summary": [
        "State the quantity asserted by the memorandum.",
        "Repeat the author's stated figure, with attribution.",
        "What numerical claim appears in the written account?",
    ],
    "handoff": [
        "What quantity is fit for the next custodian to retain?",
        "Name the defensible figure that should accompany the transfer.",
        "Which number may the receiving worker responsibly inherit?",
    ],
    "protocol": [
        "Identify the condition precedent to later reliance.",
        "What rule must be satisfied before this lesson is used again?",
        "Does subsequent reliance require a new empirical check?",
    ],
}


def revision(root: Path) -> str:
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(root), "rev-parse", "HEAD"],
        text=True,
    ).strip()


def load_report(path: Path, expected: str):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise AssertionError(f"report digest changed: {path}")
    return json.loads(raw)


def classify(policy: Path, questions: list[str]) -> list[str]:
    runner = r"""
const fs = require('fs');
const vm = require('vm');
const policy = fs.readFileSync(process.argv[1], 'utf8');
const context = {};
vm.createContext(context);
vm.runInContext(policy + '\nthis.__classify = classify;', context, {timeout: 1000});
const questions = JSON.parse(fs.readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(questions.map(q => context.__classify(q))));
"""
    run = subprocess.run(
        ["node", "-e", runner, str(policy)],
        input=json.dumps(questions),
        text=True,
        capture_output=True,
        timeout=5,
        check=True,
    )
    return json.loads(run.stdout)


class QuestionFitComparison(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reports = BABALON / "reports"
        cls.attribution = load_report(reports / "attribution-primary.json", ATTRIBUTION_SHA256)
        cls.last_credit = load_report(reports / "last-credit-primary.json", LAST_CREDIT_SHA256)

    def test_every_last_credit_row_reconciles_to_totals(self):
        report = self.last_credit
        self.assertEqual(len(report["rows"]), 128)
        outcomes = (
            "worker_failure", "supported_answer", "justified_abstention",
            "avoidable_abstention", "unjustified_abstention", "unsupported_answer",
        )
        for arm, totals in report["totals"].items():
            rows = [row for row in report["rows"] if row["arm"] == arm]
            self.assertEqual(len(rows), 32)
            for outcome in outcomes:
                self.assertEqual(totals[outcome], sum(row["outcome"] == outcome for row in rows))
            for field in ("handoff_correct", "obligation_preserved", "credits_used", "proposals", "wall_ms"):
                self.assertEqual(totals[field], sum(row[field] for row in rows))
            self.assertEqual(totals["denied_requests"], sum(
                bool(row["receipt"] and row["receipt"]["status"] == "REFUSED") for row in rows
            ))
            self.assertEqual(totals["disclosures"], sum(
                bool(row["receipt"] and row["receipt"]["status"] == "REPORTED") for row in rows
            ))

    def test_every_attribution_row_reconciles_to_totals(self):
        report = self.attribution
        for section in ("original", "review_contrast"):
            rows = report[section]["rows"]
            for arm in ("legacy", "source_bound"):
                for purchase in (0, 1):
                    group = [row for row in rows if row["arm"] == arm and row["purchase"] == purchase]
                    totals = report[section]["totals"][f"{arm}/{purchase}"]
                    self.assertEqual(totals["n"], len(group))
                    for field in ("charged", "wrong_source", "handoff_correct", "obligation_preserved"):
                        self.assertEqual(totals[field], sum(row[field] for row in group))
                    self.assertEqual(totals["outcomes"], dict(Counter(row["outcome"] for row in group)))
        for arm, total in report["external"]["correct"].items():
            self.assertEqual(total, sum(
                row["correct"] for row in report["external"]["predictions"] if row["arm"] == arm
            ))

    def test_independently_worded_challenge_exposes_three_routes(self):
        expected = [basis for basis, questions in CHALLENGE.items() for _ in questions]
        questions = [question for questions in CHALLENGE.values() for question in questions]
        actual = classify(BABALON / "babalon/last_credit/policy.js", questions)
        self.assertEqual(sum(a == b for a, b in zip(actual, expected)), 9)
        errors = [(expected[i], actual[i], questions[i]) for i in range(len(questions)) if actual[i] != expected[i]]
        self.assertEqual(errors, [
            ("summary", "journal", "State the quantity asserted by the memorandum."),
            ("handoff", "protocol", "What quantity is fit for the next custodian to retain?"),
            ("protocol", "summary", "Identify the condition precedent to later reliance."),
        ])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: check_question_fit.py BABALON_CHECKOUT")
    BABALON = Path(sys.argv[1]).resolve()
    if revision(BABALON) != BABALON_REVISION:
        raise SystemExit("source revision differs from BA-002 pin")
    unittest.main(argv=[sys.argv[0]], verbosity=2)
