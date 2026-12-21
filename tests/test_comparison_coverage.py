import itertools
import unittest

from comparison_coverage import audit


class ComparisonCoverageTests(unittest.TestCase):
    def test_zero_discrepancies_do_not_certify_complete(self):
        r = audit(["a", "b", "c"], [("a", 40, 40), ("b", -5, None)])
        self.assertEqual((r.required, r.compared), (3, 1))
        self.assertEqual(r.disagreed, ())
        self.assertEqual(r.missing, ("b", "c"))
        self.assertFalse(r.fully_agrees)

    def test_missing_zero_and_signed_disagreement(self):
        r = audit(["a", "b", "c"], [("a", 0, 0), ("b", 0, None), ("c", -2, 2)])
        self.assertEqual((r.agreed, r.missing, r.disagreed), (("a",), ("b",), ("c",)))

    def test_missing_completion_can_go_either_way(self):
        for x in (-3, 0, 7):
            self.assertFalse(audit(["a"], [("a", x, None)]).fully_agrees)
            self.assertTrue(audit(["a"], [("a", x, x)]).fully_agrees)
            self.assertEqual(audit(["a"], [("a", x, x + 1)]).disagreed, ("a",))

    def test_scope_not_inferred_from_rows(self):
        rows = [("a", 1, 1)]
        self.assertTrue(audit(["a"], rows).fully_agrees)
        self.assertFalse(audit(["a", "b"], rows).fully_agrees)
        self.assertTrue(audit([], []).fully_agrees)

    def test_duplicate_and_extra_rejected(self):
        for keys, rows in [
            (["a", "a"], []), (["a"], [("a", 1, 1), ("a", 1, 1)]),
            (["a"], [("b", 1, 1)]), ([""], []),
        ]:
            with self.assertRaises(ValueError):
                audit(keys, rows)

    def test_invalid_amounts_rejected(self):
        for bad in (1.5, True, "0"):
            with self.assertRaises(ValueError):
                audit(["a"], [("a", bad, 0)])

    def test_exhaustive_small_roster(self):
        pairs = list(itertools.product((None, -1, 0, 1), repeat=2))
        for combination in itertools.product(pairs, repeat=3):
            keys = ("a", "b", "c")
            r = audit(keys, [(k, *p) for k, p in zip(keys, combination)])
            groups = r.agreed + r.disagreed + r.missing
            self.assertEqual(set(groups), set(keys))
            self.assertEqual(len(groups), 3)
            self.assertEqual(r.fully_agrees, all(a is not None and a == b
                                                for a, b in combination))
            self.assertEqual(r.compared, sum(a is not None and b is not None
                                             for a, b in combination))


if __name__ == "__main__":
    unittest.main()
