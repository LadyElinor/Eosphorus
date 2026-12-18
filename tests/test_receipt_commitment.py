import unittest

from receipt_commitment import (
    DecisionReceipt,
    EvidenceReference,
    FrozenItem,
    KeyMatchReceipt,
    RequiredKeyReceipt,
    RuntimeDependency,
    RelativeDependency,
    admitted_before_cutoff,
    artifact_is_closed,
    declared_record_closed,
    inventory_exact,
    key_match_has_coverage,
    recursive_config_digest,
    relative_dependency_resolves,
    resolved_relative_target,
    reviewable,
    required_keys_match,
    semantically_adequate,
    shallow_config_digest,
    unresolved_runtime_dependencies,
    warrants_field_claim,
)


class ReceiptCommitmentTests(unittest.TestCase):
    def test_shallow_digest_omits_decisive_nested_setting(self):
        first = {"analysis": {"threshold": 0.4}, "output": {"formats": ["json"]}}
        second = {"analysis": {"threshold": 0.9}, "output": {"formats": ["json"]}}
        self.assertEqual(shallow_config_digest(first), shallow_config_digest(second))

    def test_recursive_digest_changes_with_nested_setting(self):
        first = {"analysis": {"threshold": 0.4}, "output": {"formats": ["json"]}}
        second = {"analysis": {"threshold": 0.9}, "output": {"formats": ["json"]}}
        self.assertNotEqual(recursive_config_digest(first), recursive_config_digest(second))

    def test_recursive_digest_ignores_mapping_insertion_order(self):
        first = {"analysis": {"threshold": 0.4, "budget": 10}}
        second = {"analysis": {"budget": 10, "threshold": 0.4}}
        self.assertEqual(recursive_config_digest(first), recursive_config_digest(second))

    def test_named_but_missing_log_is_not_reviewable(self):
        reference = EvidenceReference("logs/run-1.json", False, True, "simulation")
        self.assertFalse(reviewable(reference))

    def test_available_but_irrelevant_item_is_not_reviewable(self):
        reference = EvidenceReference("logs/run-2.json", True, False, "field")
        self.assertFalse(reviewable(reference))

    def test_simulation_repetition_does_not_create_field_evidence(self):
        references = [
            EvidenceReference(f"sim/{index}", True, True, "simulation")
            for index in range(1200)
        ]
        self.assertFalse(warrants_field_claim(references))

    def test_resolved_relevant_field_reference_can_meet_structural_gate(self):
        references = [EvidenceReference("field/1", True, True, "field")]
        self.assertTrue(warrants_field_claim(references))

    def test_included_test_does_not_supply_its_missing_runtime_dependency(self):
        edge = RuntimeDependency(
            "tests/test_continuity_review.py", "examples/continuity_review.py"
        )
        members = {"scripts/verify.py", "tests/test_continuity_review.py"}
        self.assertEqual(unresolved_runtime_dependencies(members, [edge]), (edge,))
        self.assertFalse(artifact_is_closed(members, [edge]))

    def test_adding_the_declared_dependency_closes_this_small_artifact(self):
        edge = RuntimeDependency("tests/review.py", "examples/review.py")
        members = {"tests/review.py", "examples/review.py"}
        self.assertEqual(unresolved_runtime_dependencies(members, [edge]), ())
        self.assertTrue(artifact_is_closed(members, [edge]))

    def test_requirement_for_an_unshipped_consumer_is_not_a_runtime_gap(self):
        edge = RuntimeDependency("tests/optional.py", "examples/optional.py")
        self.assertTrue(artifact_is_closed({"scripts/verify.py"}, [edge]))

    def test_dependency_declarations_are_a_separate_input(self):
        members = {"tests/review.py"}
        self.assertTrue(artifact_is_closed(members, []))
        self.assertFalse(
            artifact_is_closed(
                members,
                [RuntimeDependency("tests/review.py", "examples/review.py")],
            )
        )

    def test_nonblank_irrelevant_reason_can_close_structural_gate(self):
        receipts = [DecisionReceipt("objection-1", "The form was blue.", False)]
        self.assertTrue(declared_record_closed({"objection-1"}, receipts))
        self.assertFalse(semantically_adequate({"objection-1"}, receipts))

    def test_closed_declared_inventory_can_omit_actual_item(self):
        receipts = [DecisionReceipt("objection-1", "Addresses its substance.", True)]
        declared = {"objection-1"}
        actual = {"objection-1", "objection-2"}
        self.assertTrue(declared_record_closed(declared, receipts))
        self.assertFalse(inventory_exact(declared, actual))

    def test_exact_inventory_and_relevant_reasons_meet_both_small_gates(self):
        receipts = [DecisionReceipt("objection-1", "Addresses its substance.", True)]
        self.assertTrue(inventory_exact({"objection-1"}, {"objection-1"}))
        self.assertTrue(semantically_adequate({"objection-1"}, receipts))

    def test_byte_identical_move_can_break_relative_reference(self):
        before = RelativeDependency(
            "tmp_moltx.mjs", "./tools/cer/index.js", "tools/cer/index.js"
        )
        after = RelativeDependency(
            "scripts/legacy/tmp_moltx.mjs",
            "./tools/cer/index.js",
            "tools/cer/index.js",
        )
        self.assertTrue(relative_dependency_resolves(before))
        self.assertFalse(relative_dependency_resolves(after))
        self.assertEqual(
            resolved_relative_target(after),
            "scripts/legacy/tools/cer/index.js",
        )

    def test_rebinding_reference_can_restore_relocated_consumer(self):
        corrected = RelativeDependency(
            "scripts/legacy/tmp_moltx.mjs",
            "../../tools/cer/index.js",
            "tools/cer/index.js",
        )
        self.assertTrue(relative_dependency_resolves(corrected))

    def test_absolute_reference_is_outside_relative_model(self):
        dependency = RelativeDependency("bin/tool.mjs", "/tools/index.js", "tools/index.js")
        with self.assertRaises(ValueError):
            resolved_relative_target(dependency)

    def test_zero_mismatches_over_zero_shared_keys_is_vacuous(self):
        receipt = KeyMatchReceipt(0, 0, 0)
        self.assertFalse(key_match_has_coverage(receipt))

    def test_positive_key_floor_can_be_met(self):
        receipt = KeyMatchReceipt(7, 0, 7)
        self.assertTrue(key_match_has_coverage(receipt))

    def test_mismatch_blocks_covered_key_match(self):
        receipt = KeyMatchReceipt(7, 1, 7)
        self.assertFalse(key_match_has_coverage(receipt))

    def test_equal_key_counts_do_not_establish_required_key_identity(self):
        receipt = RequiredKeyReceipt(
            frozenset({"seed", "samples"}),
            frozenset({"seed", "mode"}),
            frozenset({"seed", "mode"}),
            frozenset(),
        )
        self.assertFalse(required_keys_match(receipt))

    def test_every_named_required_key_can_match(self):
        receipt = RequiredKeyReceipt(
            frozenset({"seed", "samples"}),
            frozenset({"seed", "samples", "encoding"}),
            frozenset({"seed", "samples"}),
            frozenset(),
        )
        self.assertTrue(required_keys_match(receipt))

    def test_required_key_mismatch_blocks_exact_coverage(self):
        receipt = RequiredKeyReceipt(
            frozenset({"seed", "samples"}),
            frozenset({"seed", "samples"}),
            frozenset({"seed", "samples"}),
            frozenset({"samples"}),
        )
        self.assertFalse(required_keys_match(receipt))

    def test_empty_required_key_set_is_not_exact_coverage(self):
        receipt = RequiredKeyReceipt(
            frozenset(), frozenset({"seed"}), frozenset({"seed"}), frozenset()
        )
        self.assertFalse(required_keys_match(receipt))

    def test_post_cut_item_is_not_admitted_to_freeze(self):
        self.assertFalse(admitted_before_cutoff(FrozenItem("run", 21), 20))

    def test_cutoff_item_is_admitted(self):
        self.assertTrue(admitted_before_cutoff(FrozenItem("run", 20), 20))

    def test_equal_labels_do_not_transfer_chronological_admission(self):
        timely = FrozenItem("frozen", 19)
        later = FrozenItem("frozen", 21)
        self.assertEqual(timely.label, later.label)
        self.assertTrue(admitted_before_cutoff(timely, 20))
        self.assertFalse(admitted_before_cutoff(later, 20))


if __name__ == "__main__":
    unittest.main()
