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
        claims = {k: Claim(*v, occasion=packet.get("occasions", {}).get(k, "packet")) for k, v in packet["claims"].items()}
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


    def test_duplicate_claim_ids_cannot_split_disagreement(self):
        packet = example()
        packet["claims"]["inference"] = list(packet["claims"]["observed"])
        packet["reports"].append(dict(claim="inference", origin="dissent",
                                      position="opposes", locator="minute p2"))
        with self.assertRaisesRegex(ValueError, "Duplicate scoped proposition"):
            review(packet)
        result = self.invoke(json.dumps(packet))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Duplicate scoped proposition", result.stderr)
        # Keep contrary testimony visible after one exact event is established.
        packet["reports"][-1]["claim"] = "observed"
        del packet["claims"]["inference"]
        self.assertEqual(review(packet)["findings"]["observed"]["status"], "conflict")

    def test_duplicate_ignores_outer_whitespace(self):
        packet = example()
        packet["claims"]["inference"] = [f" {x} " for x in packet["claims"]["observed"]]
        packet["occasions"] = {"observed": " first ", "inference": "first"}
        with self.assertRaisesRegex(ValueError, "Duplicate scoped proposition"):
            review(packet)

    def test_repeated_act_distinct_occasions(self):
        packet = example()
        packet["claims"]["inference"] = list(packet["claims"]["observed"])
        packet["occasions"] = {"observed": "session one", "inference": "session two"}
        packet["reports"].append(dict(claim="inference", origin="dissent",
                                      position="opposes", locator="later minute p2"))
        first, second = (review(packet)["findings"][k] for k in ("observed", "inference"))
        self.assertEqual((first["status"], second["status"]),
                         ("support reported", "opposition reported"))
        self.assertEqual((first["occasion"], second["occasion"]), ("session one", "session two"))

    def test_malformed_occasion_maps_fail_closed(self):
        for occasions in (None, [], {}, {"observed": "first"},
                          {"observed": "first", "inference": ""},
                          {"observed": "first", "inference": "second", "extra": "third"},
                          {"observed": "first", "inference": 2}):
            with self.subTest(occasions=occasions):
                packet = example()
                packet["occasions"] = occasions
                with self.assertRaisesRegex(ValueError, "Occasions"):
                    review(packet)

    def test_exact_key_boundary_exhaustive(self):
        from itertools import product
        for same_actor, same_action, same_object, same_occasion in product((False, True), repeat=4):
            packet = example()
            a = packet["claims"]["observed"]
            bits = same_actor, same_action, same_object
            packet["claims"]["inference"] = [v if same else v + " other" for v, same in zip(a, bits)]
            packet["occasions"] = {"observed": "one", "inference": "one" if same_occasion else "two"}
            if all((*bits, same_occasion)):
                with self.assertRaisesRegex(ValueError, "Duplicate scoped proposition"):
                    review(packet)
            else:
                self.assertEqual(len(review(packet)["findings"]), 2)

    def test_report_and_origin_omission_are_distinct(self):
        packet = example()
        packet["reports"] = [
            dict(claim="observed", origin="file-family", position=stance,
                 locator=loc)
            for stance, loc in (("supports", "draft p1"), ("opposes", "review p2"))
        ]
        finding = review(packet)["findings"]["observed"]
        self.assertEqual(finding["status"], "conflict")
        self.assertEqual(finding["without"], {"file-family": "unresolved"})
        self.assertEqual(
            [(r["row"], r["status"]) for r in finding["without_report"]],
            [(1, "opposition reported"), (2, "support reported")],
        )
        result = self.invoke(json.dumps(packet))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), review(packet))

    def test_report_scope_same_locator_cross_claims(self):
        packet = example()
        packet["reports"] = [
            dict(claim=key, origin="same", position="supports", locator="p1")
            for key in ("observed", "inference", "observed")
        ]
        findings = review(packet)["findings"]
        self.assertEqual([(r["row"], r["status"]) for r in
                          findings["observed"]["without_report"]],
                         [(1, "support reported"), (3, "support reported")])
        self.assertEqual(findings["inference"]["without_report"][0]["status"],
                         "unresolved")
        self.assertEqual(findings["inference"]["without_report"][0]["row"], 2)
        self.assertEqual(findings["observed"]["without"], {"same": "unresolved"})

    def test_report_omission_matches_replay(self):
        from itertools import product
        # All 64 ordered triples of origin/position combinations.
        for rows in product(product(("A", "B"), ("supports", "opposes")), repeat=3):
            packet = example()
            packet["reports"] = [dict(claim="observed", origin=o, position=p,
                                      locator=f"p{i}") for i, (o, p) in enumerate(rows)]
            original = review(packet)["findings"]["observed"]
            for result in original["without_report"]:
                retained = dict(packet, reports=[r for i, r in enumerate(
                    packet["reports"], start=1) if i != result["row"]])
                self.assertEqual(result["status"],
                                 review(retained)["findings"]["observed"]["status"])
                if sum(o == result["origin"] for o, _ in rows) == 1:
                    self.assertEqual(result["status"], original["without"][result["origin"]])
