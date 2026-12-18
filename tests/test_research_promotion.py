import unittest

from research_promotion import (
    ProbeReceipt,
    examples,
    internally_promotable,
    supports_physical_claim,
)


def receipt(**changes):
    values = {
        "revision": "r7",
        "scope": "core-toy",
        "metric": "spread",
        "comparator": "matched-solver",
        "inputs_frozen": True,
        "required_gates_passed": True,
        "model_valid_in_scope": True,
        "empirical_observation": False,
        "independent_replication": False,
    }
    values.update(changes)
    return ProbeReceipt(**values)


ARGS = dict(
    revision="r7", scope="core-toy", metric="spread", comparator="matched-solver"
)


class ResearchPromotionTests(unittest.TestCase):
    def test_exact_internal_gate_can_pass(self):
        self.assertTrue(internally_promotable(receipt(), **ARGS))

    def test_failed_required_gate_blocks_internal_promotion(self):
        self.assertFalse(
            internally_promotable(receipt(required_gates_passed=False), **ARGS)
        )

    def test_scope_does_not_travel(self):
        self.assertFalse(
            internally_promotable(receipt(), **{**ARGS, "scope": "edge-toy"})
        )

    def test_metric_and_comparator_are_decisive_bindings(self):
        self.assertFalse(
            internally_promotable(receipt(), **{**ARGS, "metric": "other"})
        )
        self.assertFalse(
            internally_promotable(receipt(), **{**ARGS, "comparator": "other"})
        )

    def test_internal_promotion_is_not_physical_support(self):
        self.assertTrue(internally_promotable(receipt(), **ARGS))
        self.assertFalse(supports_physical_claim(receipt(), **ARGS))

    def test_model_validity_is_separate_from_numerical_gates(self):
        invalid = receipt(
            model_valid_in_scope=False,
            empirical_observation=True,
            independent_replication=True,
        )
        self.assertTrue(internally_promotable(invalid, **ARGS))
        self.assertFalse(supports_physical_claim(invalid, **ARGS))

    def test_all_supplied_physical_support_fields_can_pass(self):
        complete = receipt(empirical_observation=True, independent_replication=True)
        self.assertTrue(supports_physical_claim(complete, **ARGS))

    def test_replication_label_cannot_replace_an_observation(self):
        declared = receipt(
            empirical_observation=False,
            independent_replication=True,
        )
        self.assertTrue(declared.independent_replication)
        self.assertFalse(declared.empirical_observation)
        self.assertFalse(supports_physical_claim(declared, **ARGS))

    def test_examples_preserve_the_boundary(self):
        self.assertEqual(
            examples(),
            {
                "local_toy_internal": True,
                "local_toy_physical": False,
                "failed_null_internal": False,
            },
        )


if __name__ == "__main__":
    unittest.main()
