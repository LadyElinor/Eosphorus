import unittest

from score_boundary import compare_scores, scope_agreement


class ScoreBoundaryTests(unittest.TestCase):
    def test_equal_order_different_threshold(self):
        result = compare_scores({"a": 82, "b": 76}, {"a": 72, "b": 66}, 80)
        self.assertTrue(result.order_agrees)
        self.assertFalse(result.scores_agree)
        self.assertFalse(result.eligibility_agrees)
        self.assertEqual(result.first_eligible, {"a"})
        self.assertEqual(result.second_eligible, set())

    def test_threshold_agreement_not_score_agreement(self):
        result = compare_scores({"a": 82, "b": 76}, {"a": 83, "b": 75}, 80)
        self.assertTrue(result.eligibility_agrees)
        self.assertFalse(result.scores_agree)

    def test_ties_are_part_of_order(self):
        result = compare_scores({"a": 1, "b": 1}, {"a": 1, "b": 2}, 0)
        self.assertFalse(result.order_agrees)
        self.assertTrue(result.eligibility_agrees)

    def test_equal_scores_with_different_insertion_orders(self):
        result = compare_scores({"a": 0, "b": -1}, {"b": -1, "a": 0}, 0)
        self.assertTrue(result.order_agrees and result.scores_agree
                        and result.eligibility_agrees)
        self.assertEqual(result.first_eligible, {"a"})

    def test_ignored_restriction(self):
        self.assertEqual(scope_agreement(frozenset({"b"}), frozenset({"a", "b"}),
                                         frozenset({"a"})), (True, False, False))

    def test_empty_scope_not_unrestricted(self):
        self.assertEqual(scope_agreement(frozenset(), frozenset(), frozenset()),
                         (True, True, True))
        self.assertEqual(scope_agreement(frozenset({"a"}), frozenset(), frozenset()),
                         (False, True, False))

    def test_accidentally_safe_not_policy_binding(self):
        self.assertEqual(scope_agreement(frozenset({"a"}), frozenset({"a", "b"}),
                                         frozenset({"a"})), (True, False, True))

    def test_population_and_type_boundaries(self):
        for a, b in [({}, {}), ({"x": 1}, {"y": 1}), ({"x": 1}, {"x": 1, "y": 2})]:
            with self.assertRaises(ValueError):
                compare_scores(a, b, 1)
        with self.assertRaises(ValueError):
            compare_scores({"x": 1}, {"x": True}, 1)


if __name__ == "__main__":
    unittest.main()
