from unittest import TestCase

from validation_warrant import (
    ControlGate,
    Evaluation,
    conformance_passed,
    control_population_preserved,
    examples,
    reported_control_gate_passed,
    warranted_control_gate_passed,
    warranted_for_use,
)


class ValidationWarrantTests(TestCase):
    def test_internal_conformance_is_not_independent_validation(self):
        evaluation = Evaluation(True, True, False, True)
        self.assertTrue(conformance_passed(evaluation))
        self.assertFalse(warranted_for_use(evaluation))

    def test_same_conformance_can_have_opposite_warrants(self):
        internal = Evaluation(True, True, False, True)
        reviewed = Evaluation(True, True, True, True)
        self.assertEqual(conformance_passed(internal), conformance_passed(reviewed))
        self.assertNotEqual(warranted_for_use(internal), warranted_for_use(reviewed))

    def test_unbound_evidence_blocks_the_local_warrant(self):
        self.assertFalse(warranted_for_use(Evaluation(True, False, True, True)))

    def test_scope_mismatch_blocks_the_local_warrant(self):
        self.assertFalse(warranted_for_use(Evaluation(True, True, True, False)))

    def test_examples_keep_three_states_apart(self):
        self.assertEqual(
            examples(),
            {
                "internal_conformance": False,
                "reviewed_and_scoped": True,
                "reviewed_out_of_scope": False,
            },
        )

    def test_two_hits_fail_the_original_six_control_gate(self):
        controls = frozenset({"a", "b", "c", "d", "e", "f"})
        gate = ControlGate(controls, controls, frozenset({"a", "b"}), 5)
        self.assertFalse(reported_control_gate_passed(gate))
        self.assertFalse(warranted_control_gate_passed(gate))

    def test_narrowed_two_control_gate_can_report_pass_without_warrant(self):
        controls = frozenset({"a", "b", "c", "d", "e", "f"})
        gate = ControlGate(
            controls,
            frozenset({"a", "b"}),
            frozenset({"a", "b"}),
            2,
        )
        self.assertTrue(reported_control_gate_passed(gate))
        self.assertFalse(control_population_preserved(gate))
        self.assertFalse(warranted_control_gate_passed(gate))

    def test_full_expected_population_can_clear_the_gate(self):
        controls = frozenset({"a", "b", "c", "d", "e", "f"})
        gate = ControlGate(controls, controls, controls - {"f"}, 5)
        self.assertTrue(control_population_preserved(gate))
        self.assertTrue(warranted_control_gate_passed(gate))
