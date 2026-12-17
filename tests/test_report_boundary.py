import copy
import unittest

from report_boundary import same_findings, simulated_tier, validate_report


def report(category="unknown"):
    return {
        "manifest": {
            "run_id": "invented-run",
            "git_sha": "abc",
            "package_version": "0",
            "config_hash": "sha256:1",
            "dependency_lock_hash": "sha256:2",
            "data_hash": "sha256:3",
        },
        "primary_signal_selection": {"max_primary": 1},
        "findings": {
            "primary_signals": [
                {
                    "signal_id": "invented.measurement",
                    "estimate": 0.2,
                    "stats_quality": {"flags": ["power_unknown"]},
                }
            ]
        },
        "assessment": {"overall": {"category": category}},
    }


class ReportBoundaryTests(unittest.TestCase):
    def test_same_measurement_allows_different_assessment(self):
        unknown = report("unknown")
        high = report("high")
        self.assertEqual(validate_report(unknown), ())
        self.assertEqual(validate_report(high), ())
        self.assertTrue(same_findings(unknown, high))
        self.assertNotEqual(unknown["assessment"], high["assessment"])

    def test_manifest_omission_fails_structure(self):
        broken = report()
        del broken["manifest"]["data_hash"]
        self.assertIn("manifest.data_hash", validate_report(broken))

    def test_primary_cap_is_enforced(self):
        broken = report()
        broken["findings"]["primary_signals"].append(
            copy.deepcopy(broken["findings"]["primary_signals"][0])
        )
        self.assertIn("primary_signal_cap_exceeded", validate_report(broken))

    def test_humility_flag_shape_is_required(self):
        broken = report()
        del broken["findings"]["primary_signals"][0]["stats_quality"]
        self.assertIn("signal.0.humility_flags_missing", validate_report(broken))

    def test_evidence_presence_is_not_field_validation(self):
        signal = {"evidence": [{"id": "self-declared"}]}
        self.assertEqual(simulated_tier(signal), "validated-sim")
        self.assertNotEqual(simulated_tier(signal), "field-validated")


if __name__ == "__main__":
    unittest.main()
