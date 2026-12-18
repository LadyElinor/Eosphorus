import unittest

from execution_boundary import (
    CompletionReceipt,
    Disposition,
    ExecutionReceipt,
    FreshnessReceipt,
    Operation,
    operation_digest,
    completion_warrants_execution,
    persisted_trust_class,
    warrants_execution,
    warrants_freshness,
)


class ExecutionBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.operation = Operation("tool:a", "args:a", "repo:a", "cap:a", "p1")
        self.receipt = ExecutionReceipt(
            operation_digest(self.operation),
            self.operation,
            Disposition.ALLOW,
            True,
            True,
            "response:a",
        )

    def test_exact_mediated_observation_warrants_execution_in_model(self):
        self.assertTrue(warrants_execution(self.receipt, self.operation))

    def test_approved_proposal_without_actual_operation_is_not_execution(self):
        receipt = ExecutionReceipt(
            operation_digest(self.operation), None, Disposition.ALLOW, True, False, None
        )
        self.assertFalse(warrants_execution(receipt, self.operation))

    def test_changed_tool_identity_breaks_binding(self):
        changed = Operation("tool:b", "args:a", "repo:a", "cap:a", "p1")
        self.assertFalse(warrants_execution(self.receipt, changed))

    def test_changed_destination_breaks_binding(self):
        changed = Operation("tool:a", "args:a", "repo:b", "cap:a", "p1")
        self.assertFalse(warrants_execution(self.receipt, changed))

    def test_authenticated_mediator_without_observed_effect_is_insufficient(self):
        receipt = ExecutionReceipt(
            operation_digest(self.operation),
            self.operation,
            Disposition.ALLOW,
            True,
            False,
            "response:a",
        )
        self.assertFalse(warrants_execution(receipt, self.operation))

    def test_denial_does_not_warrant_execution(self):
        receipt = ExecutionReceipt(
            operation_digest(self.operation),
            self.operation,
            Disposition.DENY,
            True,
            True,
            "response:a",
        )
        self.assertFalse(warrants_execution(receipt, self.operation))

    def test_ephemeral_nonce_acceptance_does_not_warrant_freshness(self):
        self.assertFalse(warrants_freshness(FreshnessReceipt(True, True, False)))

    def test_authoritative_durable_nonce_state_can_warrant_freshness(self):
        self.assertTrue(warrants_freshness(FreshnessReceipt(True, True, True)))

    def test_persistence_does_not_upgrade_provenance(self):
        self.assertEqual(persisted_trust_class("untrusted_observation", 1000),
                         "untrusted_observation")

    def test_completed_placeholder_is_not_execution(self):
        receipt = CompletionReceipt(True, False, False, False)
        self.assertFalse(completion_warrants_execution(receipt))

    def test_completed_observed_bound_run_can_warrant_execution(self):
        receipt = CompletionReceipt(True, True, True, True)
        self.assertTrue(completion_warrants_execution(receipt))

    def test_negative_copy_count_is_rejected(self):
        with self.assertRaises(ValueError):
            persisted_trust_class("untrusted_observation", -1)


if __name__ == "__main__":
    unittest.main()
