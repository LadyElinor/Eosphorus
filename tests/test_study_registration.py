import unittest

from study_registration import (
    StudyReceipt,
    has_complete_ledger,
    is_executed_registered_matrix,
    is_registered,
    supports_registered_result,
)


def receipt(**changes):
    values = {
        "protocol_ready": True,
        "externally_timestamped": True,
        "registration_id": "registry:erba-1:001",
        "model_manifest_complete": True,
        "expected_cells": 720,
        "completed_cells": 719,
        "noncompleted_cells": 1,
        "real_model_calls": 719,
        "analysis_finalized": True,
    }
    values.update(changes)
    return StudyReceipt(**values)


class StudyRegistrationTests(unittest.TestCase):
    def test_ready_protocol_is_not_registration(self):
        ready = receipt(externally_timestamped=False, registration_id="")
        self.assertFalse(is_registered(ready))
        self.assertFalse(is_executed_registered_matrix(ready))

    def test_timestamp_without_bound_identifier_is_not_registration(self):
        self.assertFalse(is_registered(receipt(registration_id="  ")))

    def test_registration_does_not_imply_execution(self):
        registered = receipt(
            model_manifest_complete=False,
            completed_cells=0,
            noncompleted_cells=0,
            real_model_calls=0,
            analysis_finalized=False,
        )
        self.assertTrue(is_registered(registered))
        self.assertFalse(is_executed_registered_matrix(registered))

    def test_dry_run_is_not_real_model_execution(self):
        dry = receipt(completed_cells=720, noncompleted_cells=0, real_model_calls=0)
        self.assertTrue(has_complete_ledger(dry))
        self.assertFalse(is_executed_registered_matrix(dry))

    def test_retained_failure_can_complete_denominator(self):
        mixed = receipt(completed_cells=719, noncompleted_cells=1)
        self.assertTrue(has_complete_ledger(mixed))
        self.assertTrue(is_executed_registered_matrix(mixed))

    def test_silent_drop_breaks_complete_ledger(self):
        dropped = receipt(completed_cells=719, noncompleted_cells=0)
        self.assertFalse(has_complete_ledger(dropped))
        self.assertFalse(supports_registered_result(dropped))

    def test_analysis_is_a_separate_boundary(self):
        executed = receipt(analysis_finalized=False)
        self.assertTrue(is_executed_registered_matrix(executed))
        self.assertFalse(supports_registered_result(executed))

    def test_complete_supplied_receipt_can_pass_narrow_gate(self):
        self.assertTrue(supports_registered_result(receipt()))

    def test_negative_counts_are_rejected(self):
        with self.assertRaises(ValueError):
            receipt(noncompleted_cells=-1)


if __name__ == "__main__":
    unittest.main()
