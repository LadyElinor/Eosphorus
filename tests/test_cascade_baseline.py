from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import cascade_baseline as baseline
import staged_review


class CascadeBaselineTests(TestCase):
    def test_frontier_v1(self):
        self.assertEqual(staged_review.SUITE, baseline.FRONTIER)
        self.assertEqual(baseline.compare(baseline.FRONTIER, staged_review.score,
                                          staged_review.exercise()["allowed"]), 1152)

    def test_false_clearance_and_false_hold_are_distinct(self):
        packet = baseline.reference(baseline.FRONTIER)
        packet["responses"][5]["labels"] = []
        packet["responses"][6]["labels"] = ["stay-active"]
        report = staged_review.score(packet)
        self.assertEqual(report, baseline.expected(packet))
        self.assertEqual(report["exact_steps"], 7)
        self.assertEqual(report["steps"][5]["missing"], ["incident-epoch-mismatch"])
        self.assertEqual(report["steps"][6]["extra"], ["stay-active"])

    def test_changed_expectation_detected(self):
        altered = list(baseline.ANSWERS[baseline.FRONTIER])
        altered[5] = []
        with patch.dict(baseline.ANSWERS, {baseline.FRONTIER: altered}):
            with self.assertRaisesRegex(ValueError, "report mismatch"):
                baseline.compare(baseline.FRONTIER, staged_review.score,
                                 staged_review.exercise()["allowed"])

    def test_care_successor_is_material(self):
        packet = baseline.reference(baseline.CARE)
        packet["responses"][4]["labels"][0] = "3/verifyPayment"
        result = baseline.expected(packet)
        self.assertEqual(result["steps"][4]["missing"], ["8/verifyPayment"])
        self.assertEqual(result["steps"][4]["extra"], ["3/verifyPayment"])
        self.assertEqual(result["exact_steps"], 4)

    def test_edited_snapshot_rejected_before_execution(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "staged_review.py").write_text("raise RuntimeError()", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "differs from"):
                baseline.stage(root, "AcccountableCare", root / "output")
            self.assertFalse((root / "output").exists())
