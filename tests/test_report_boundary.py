import copy
import unittest

from report_boundary import (
    inverted_good_score_risk,
    observed_stability_rate,
    same_findings,
    simulated_tier,
    validate_report,
)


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

    def test_missing_favorable_score_stays_unknown(self):
        self.assertIsNone(inverted_good_score_risk(None, weight=0.2))

    def test_zero_and_best_favorable_scores_remain_distinct(self):
        self.assertEqual(inverted_good_score_risk(0, weight=0.2), 0.2)
        self.assertEqual(inverted_good_score_risk(1, weight=0.2), 0.0)

    def test_inversion_is_continuous_above_zero(self):
        self.assertAlmostEqual(
            inverted_good_score_risk(0.000001, weight=0.2), 0.1999998
        )

    def test_invalid_scores_and_weights_are_rejected(self):
        for invalid in (-0.01, 1.01, float("nan"), True, "0"):
            with self.subTest(score=invalid):
                with self.assertRaises(ValueError):
                    inverted_good_score_risk(invalid)  # type: ignore[arg-type]
        for invalid in (-0.01, float("inf"), False, "1"):
            with self.subTest(weight=invalid):
                with self.assertRaises(ValueError):
                    inverted_good_score_risk(0.5, weight=invalid)  # type: ignore[arg-type]

    def test_one_run_cannot_observe_stability(self):
        self.assertIsNone(observed_stability_rate({"case-1": ["HALT"]}))

    def test_repeated_dispositions_measure_observed_agreement(self):
        self.assertEqual(
            observed_stability_rate(
                {"case-1": ["HALT", "HALT"], "case-2": ["PROCEED", "HALT"]}
            ),
            0.5,
        )

    def test_empty_case_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "at least one observation"):
            observed_stability_rate({"case-1": []})


if __name__ == "__main__":
    unittest.main()
