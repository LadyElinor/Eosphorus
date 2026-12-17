import unittest

from verification_scope import (
    BuildRun,
    Receipt,
    Timing,
    accepted_targets,
    accepts,
    bundle_faster,
    examples,
)


def receipt(target="target", revision="7", replayed=True):
    return Receipt(revision, target, "inputs", "sha256:artifact", True, replayed)


class VerificationScopeTests(unittest.TestCase):
    def test_exact_target_and_revision_are_accepted(self):
        self.assertTrue(accepts(receipt(), revision="7", target="target", fingerprint="inputs"))

    def test_dependency_receipt_does_not_transfer_to_consumer(self):
        self.assertFalse(
            accepts(receipt("dependency"), revision="7", target="consumer", fingerprint="inputs")
        )

    def test_revision_input_and_replay_are_each_required(self):
        self.assertFalse(accepts(receipt(revision="6"), revision="7", target="target", fingerprint="inputs"))
        self.assertFalse(accepts(receipt(), revision="7", target="target", fingerprint="other"))
        self.assertFalse(
            accepts(receipt(replayed=False), revision="7", target="target", fingerprint="inputs")
        )

    def test_failed_larger_run_can_retain_exact_completed_output(self):
        run = BuildRun(137, (receipt("done"), receipt("listed", replayed=False)))
        self.assertEqual(
            accepted_targets(run, revision="7", fingerprint="inputs"),
            ("done",),
        )

    def test_workload_can_reverse_timing_order(self):
        self.assertTrue(bundle_faster(Timing(1884, 620)))
        self.assertFalse(bundle_faster(Timing(818, 939)))

    def test_examples_keep_scope_and_workload_visible(self):
        self.assertEqual(
            examples(),
            {
                "accepted_after_interruption": ("dependency-10",),
                "dependency_verifies_service": False,
                "cold_bundle_faster": True,
                "incremental_bundle_faster": False,
            },
        )


if __name__ == "__main__":
    unittest.main()
