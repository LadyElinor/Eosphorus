import unittest

from attested_state import (
    Binding,
    Claim,
    Lifecycle,
    Receipt,
    Status,
    same_label,
    signature_confers_authority,
)


class AttestedStateTests(unittest.TestCase):
    def setUp(self):
        self.base = Binding("artifact-a", "r1", "agent-a", "grant-a", "deps-a", "cold")

    def test_exact_exported_receipt_warrants_claim(self):
        claim = Claim(Status.VALIDATED, self.base)
        self.assertTrue(Receipt(claim, exported=True).warrants(claim))

    def test_unexported_observation_is_not_warrant(self):
        claim = Claim(Status.DONE, self.base)
        self.assertFalse(Receipt(claim, exported=False).warrants(claim))

    def test_matching_label_does_not_bind_another_revision(self):
        left = Claim(Status.DONE, self.base)
        right = Claim(Status.DONE, Binding("artifact-a", "r2", "agent-a", "grant-a", "deps-a", "cold"))
        self.assertTrue(same_label(left, right))
        self.assertFalse(Receipt(left, exported=True).warrants(right))

    def test_signature_does_not_confer_authority(self):
        self.assertFalse(signature_confers_authority(signed=True, authorized=False))

    def test_integration_does_not_imply_validation(self):
        state = Lifecycle(integrated=True, validated=False)
        self.assertTrue(state.integrated)
        self.assertFalse(state.validated)

    def test_delivery_is_a_separate_state(self):
        state = Lifecycle(done=True, delivered=False)
        self.assertTrue(state.done)
        self.assertFalse(state.delivered)


if __name__ == "__main__":
    unittest.main()

