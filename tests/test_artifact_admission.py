import unittest
from hashlib import sha256

from artifact_admission import (
    RecordContract,
    audit_manifest,
    exercises_noncompletion,
)


class ArtifactAdmissionTests(unittest.TestCase):
    def test_named_digest_does_not_make_an_absent_payload_available(self):
        expected = {
            "present.txt": sha256(b"present").hexdigest(),
            "missing.txt": sha256(b"missing").hexdigest(),
        }
        result = audit_manifest(expected, {"present.txt": b"present"})
        self.assertEqual(result.verified, ("present.txt",))
        self.assertEqual(result.missing, ("missing.txt",))
        self.assertFalse(result.complete)

    def test_mismatch_is_not_reported_as_verified(self):
        expected = {"result.json": sha256(b"old").hexdigest()}
        result = audit_manifest(expected, {"result.json": b"new"})
        self.assertEqual(result.mismatched, ("result.json",))
        self.assertEqual(result.verified, ())

    def test_unlisted_payload_does_not_repair_a_missing_declared_one(self):
        expected = {"required.py": sha256(b"required").hexdigest()}
        result = audit_manifest(expected, {"other.py": b"other"})
        self.assertEqual(result.missing, ("required.py",))
        self.assertEqual(result.unlisted, ("other.py",))
        self.assertFalse(result.complete)

    def test_exact_payload_set_can_complete_the_manifest(self):
        expected = {"run.json": sha256(b"result").hexdigest()}
        result = audit_manifest(expected, {"run.json": b"result"})
        self.assertTrue(result.complete)

    def test_retention_does_not_imply_admission(self):
        contract = RecordContract(
            version="v2",
            required_fields=frozenset({"cell_id", "status", "evidence"}),
            allowed_fields=frozenset({"cell_id", "status", "evidence"}),
            allowed_statuses=frozenset({"FAILED"}),
        )
        retained = {"cell_id": "task:F1:C0", "status": "FAILED"}
        self.assertFalse(contract.accepts(retained))
        self.assertEqual(contract.violations(retained), ("missing:evidence",))

    def test_contract_versions_can_accept_different_shapes(self):
        proposal = RecordContract(
            version="proposal",
            required_fields=frozenset({"task_id", "status"}),
            allowed_fields=frozenset({"task_id", "status"}),
            allowed_statuses=frozenset({"FAILED"}),
        )
        registered = RecordContract(
            version="v1",
            required_fields=frozenset({"cell_id", "status", "evidence"}),
            allowed_fields=frozenset({"cell_id", "status", "evidence"}),
            allowed_statuses=frozenset({"FAILED_INFRASTRUCTURE"}),
        )
        record = {
            "cell_id": "task_001:F1:C0:r0",
            "status": "FAILED_INFRASTRUCTURE",
            "evidence": {"exception": "timeout"},
        }
        self.assertFalse(proposal.accepts(record))
        self.assertTrue(registered.accepts(record))

    def test_success_only_run_does_not_exercise_noncompletion(self):
        rows = [{"status": "COMPLETED"} for _ in range(720)]
        self.assertFalse(exercises_noncompletion(rows))

    def test_constructed_failure_exercises_noncompletion_path(self):
        rows = [{"status": "FAILED_INFRASTRUCTURE"}]
        self.assertTrue(exercises_noncompletion(rows))

    def test_invalid_contract_is_rejected(self):
        with self.assertRaises(ValueError):
            RecordContract(
                version="v1",
                required_fields=frozenset({"evidence"}),
                allowed_fields=frozenset({"status"}),
                allowed_statuses=frozenset({"FAILED"}),
            )


if __name__ == "__main__":
    unittest.main()

