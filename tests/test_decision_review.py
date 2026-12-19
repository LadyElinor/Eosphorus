"""Run the original evidence regressions and exercise the project command."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from decision_review import EvidenceTests, example, review

__all__ = ["EvidenceTests", "CommandTests"]


class CommandTests(unittest.TestCase):
    def invoke(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "case.json"
            path.write_text(text, encoding="utf-8")
            return subprocess.run(
                [sys.executable, *['inquiry.py', '--review'], str(path)],
                cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True,
                timeout=30,
            )

    def test_project_command(self):
        packet = example()
        packet["receipt"] = [5, 6]
        result = self.invoke(json.dumps(packet))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), review(packet))

    def test_ambiguous_input_refused(self):
        result = self.invoke('{"claims": {},' + json.dumps(example())[1:])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Duplicate field", result.stderr)

    def test_inquiry_agrees_on_every_origin_removal(self):
        from inquiry import Claim, Report, assess
        packet = example()
        packet["reports"].append(dict(claim="observed", origin="other",
                                      position="opposes", locator="minority p2"))
        claims = {k: Claim(*v, occasion=k) for k, v in packet["claims"].items()}
        records = tuple(Report(str(i), row["origin"], claims[row["claim"]],
                               row["position"] == "supports")
                        for i, row in enumerate(packet["reports"]))
        labels = {"supported": "support reported", "opposed": "opposition reported",
                  "disputed": "conflict", "unknown": "unresolved"}
        for key, result in review(packet)["findings"].items():
            finding = assess(claims[key], records)
            self.assertEqual(labels[finding.status.value], result["status"])
            for origin, status in result["without"].items():
                finding = assess(claims[key], records, frozenset([origin]))
                self.assertEqual(labels[finding.status.value], status)
