import unittest
from dataclasses import replace

from execution_boundary import (
    Attempt, AttemptReceipt, Disposition, ExecutionReceipt, Operation,
    operation_digest, warrants_attempt, warrants_execution,
)


class AttemptBindingTests(unittest.TestCase):
    def setUp(self):
        self.op = Operation("tool", "payload", "destination", "permission", "v1")
        self.execution = ExecutionReceipt(
            operation_digest(self.op), self.op, Disposition.ALLOW,
            True, True, "response",
        )
        self.first = Attempt("request1", "attempt1", self.op)
        self.receipt = AttemptReceipt(self.first, self.execution, True)

    def test_exact_bound_attempt_warrants(self):
        self.assertTrue(warrants_attempt(self.receipt, self.first))

    def test_identical_retry_description_is_not_same_attempt(self):
        retry = replace(self.first, attempt_id="attempt2")
        self.assertTrue(warrants_execution(self.execution, retry.operation))
        self.assertFalse(warrants_attempt(self.receipt, retry))

    def test_same_retry_number_distinct_request(self):
        current = replace(self.first, request_id="request2")
        self.assertFalse(warrants_attempt(self.receipt, current))

    def test_relabel_without_verified_binding_fails(self):
        retry = replace(self.first, attempt_id="attempt2")
        relabeled = AttemptReceipt(retry, self.execution, False)
        self.assertFalse(warrants_attempt(relabeled, retry))

    def test_bound_identity_cannot_replace_observed_effect(self):
        no_effect = replace(self.execution, effect_observed=False)
        self.assertFalse(warrants_attempt(
            AttemptReceipt(self.first, no_effect, True), self.first))

    def test_changed_payload_fails_even_with_same_labels(self):
        changed = replace(self.first, operation=replace(self.op, arguments_digest="new"))
        self.assertFalse(warrants_attempt(self.receipt, changed))

    def test_blank_identity_rejected(self):
        for key in ("", "  ", None, 17):
            with self.subTest(key=key), self.assertRaises(ValueError):
                Attempt(key, "attempt1", self.op)
            with self.subTest(key=key), self.assertRaises(ValueError):
                Attempt("request1", key, self.op)

    def test_string_is_not_verified_binding(self):
        self.assertFalse(warrants_attempt(
            AttemptReceipt(self.first, self.execution, "true"), self.first))
