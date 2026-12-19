import unittest
from dataclasses import replace
from comparison_cells import Cell, compare


def cell(method, aid, score):
    return Cell(method, aid, "packet-A", "rubric-A", 4, score)


class ComparisonTests(unittest.TestCase):
    def test_diagonal_is_not_method_effect(self):
        a, d = cell(False, False, 3), cell(True, True, 4)
        result = compare([a, d], 6)
        self.assertEqual(result.diagonal, 1)
        self.assertIsNone(result.method_with_aid)
        self.assertIsNone(result.method_without_aid)
        self.assertIsNone(result.interaction)

    def test_same_diagonal_opposite_method_contrasts(self):
        a, d = cell(False, False, 3), cell(True, True, 4)
        positive = compare([a, cell(True, False, 4), cell(False, True, 3), d], 6)
        negative = compare([a, cell(True, False, 2), cell(False, True, 5), d], 6)
        self.assertEqual(positive.diagonal, negative.diagonal)
        self.assertEqual((positive.method_without_aid, positive.method_with_aid), (1, 1))
        self.assertEqual((negative.method_without_aid, negative.method_with_aid), (-1, -1))

    def test_fixed_method_aid_compare(self):
        result = compare([cell(True, False, 2), cell(True, True, 5)], 6)
        self.assertEqual(result.aid_candidate, 3)
        self.assertIsNone(result.method_with_aid)
        self.assertIsNone(result.diagonal)

    def test_four_cells_decompose_both_ways(self):
        result = compare([cell(False, False, 1), cell(True, False, 3),
                          cell(False, True, 2), cell(True, True, 6)], 6)
        self.assertEqual(result.diagonal, result.method_without_aid + result.aid_candidate)
        self.assertEqual(result.diagonal, result.aid_reference + result.method_with_aid)
        self.assertEqual(result.interaction, 2)

    def test_zero_is_observed_not_missing(self):
        result = compare([cell(False, False, 0), cell(True, False, 0)], 6)
        self.assertEqual(result.method_without_aid, 0)

    def test_empty_matrix_reports_unknown(self):
        result = compare([], 6)
        self.assertTrue(all(v is None for v in vars(result).values()))

    def test_changed_binding_rejected(self):
        a, b = cell(False, False, 2), cell(True, False, 3)
        for change in ({"packet": "different"}, {"rubric": "different"}, {"budget": 8}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                compare([a, replace(b, **change)], 6)

    def test_duplicate_cell_rejected(self):
        a = cell(False, False, 1)
        with self.assertRaises(ValueError):
            compare([a, a], 6)

    def test_invalid_values_rejected(self):
        a = cell(False, False, 1)
        for change in ({"score": -1}, {"score": 7}, {"score": True}, {"budget": 0},
                       {"packet": ""}, {"rubric": " "}, {"method": 1}, {"aid": 0}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                compare([replace(a, **change)], 6)
        with self.assertRaises(ValueError):
            compare([], 0)
