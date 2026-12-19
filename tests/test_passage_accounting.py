import unittest
from itertools import product

from passage_accounting import Passage, original_page_coverage, summarize


def passage(*atoms, units=1):
    return Passage(frozenset(atoms), units)


class PassageAccountingTests(unittest.TestCase):
    def test_equal_visits_not_equal_units(self):
        p = {"brief": passage("a", units=2), "long": passage("b", units=9)}
        a, b = (summarize(p, [key], set(p)) for key in p)
        self.assertEqual(a.inspections, b.inspections)
        self.assertEqual(a.distinct_target_passages, b.distinct_target_passages)
        self.assertNotEqual(a.units, b.units)

    def test_repeated_visit_costs_but_does_not_add_hit(self):
        p = {"x": passage("a", units=3)}
        r = summarize(p, ["x", "x"], {"x"})
        self.assertEqual((r.inspections, r.units, r.distinct_target_passages),
                         (2, 6, 1))
        self.assertEqual(r.covered_atoms, {"a"})

    def test_partition_can_reverse_passage_ranking(self):
        a = ("a1", "a2", "a3")
        b = ("b1", "b2", "b3")
        left = {"A": passage(*a, units=3), **{k: passage(k) for k in b}}
        right = {**{k: passage(k) for k in a}, "B": passage(*b, units=3)}
        l1 = summarize(left, ["A"], set(left))
        l2 = summarize(left, list(b), set(left))
        r1 = summarize(right, list(a), set(right))
        r2 = summarize(right, ["B"], set(right))
        self.assertEqual(l1.covered_atoms, r1.covered_atoms)
        self.assertEqual(l2.covered_atoms, r2.covered_atoms)
        self.assertEqual(l1.units, r1.units)
        self.assertEqual(l2.units, r2.units)
        self.assertLess(l1.distinct_target_passages, l2.distinct_target_passages)
        self.assertGreater(r1.distinct_target_passages, r2.distinct_target_passages)

    def test_duplicate_content_not_new_atom(self):
        p = {"x": passage("a"), "y": passage("a")}
        r = summarize(p, ["x", "y"], set(p))
        self.assertEqual(r.distinct_target_passages, 2)
        self.assertEqual(r.covered_atoms, {"a"})

    def test_same_extract_page_different_original(self):
        self.assertEqual(original_page_coverage(10, [2, 8], [2]), {8})
        self.assertEqual(original_page_coverage(10, [3, 9], [2]), {9})

    def test_repeat_extract_page_and_duplicate_mapping(self):
        self.assertEqual(original_page_coverage(10, [8, 8], [1, 2, 1]), {8})
        self.assertEqual(original_page_coverage(10, [2, 8], []), set())
        self.assertEqual(original_page_coverage(0, [], []), set())

    def test_invalid_page_coordinates(self):
        for args in ((-1, [], []), (True, [], []), (2.5, [], []),
                     (10, [0], []), (10, [11], []), (10, [True], []),
                     (10, [2, 8], [0]), (10, [2, 8], [3]),
                     (10, [2, 8], [True]), (10, [2, 8], [1.5]),
                     (10, [], [1])):
            with self.subTest(args=args), self.assertRaises(ValueError):
                original_page_coverage(*args)

    def test_small_page_maps_exhaustive(self):
        for n in range(4):
            for length in range(4):
                for mapping in product(range(1, n + 1), repeat=length):
                    for visits in product(range(1, length + 1), repeat=2):
                        result = original_page_coverage(n, list(mapping), list(visits))
                        expected = {p for i, p in enumerate(mapping, 1) if i in visits}
                        self.assertEqual(result, expected)
                        self.assertLessEqual(len(result), len(set(visits)))
                        self.assertEqual(original_page_coverage(
                            n, list(mapping), list(visits + visits)), result)

    def test_empty(self):
        r = summarize({}, [], set())
        self.assertEqual((r.inspections, r.units, r.distinct_target_passages,
                          r.covered_atoms), (0, 0, 0, frozenset()))

    def test_unknown_passage(self):
        for visits, targets in [(["x"], set()), ([], {"x"})]:
            with self.assertRaises(ValueError):
                summarize({}, visits, targets)

    def test_invalid_units(self):
        for units in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                passage("a", units=units)


if __name__ == "__main__":
    unittest.main()
