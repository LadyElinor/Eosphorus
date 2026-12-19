import unittest

from passage_accounting import Passage, summarize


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
