from itertools import product
import unittest

from evidence_class_coverage import assess


class EvidenceClassCoverageTests(unittest.TestCase):
    def test_identical_entity_presence_different_common_class(self):
        a = assess(["a", "b"], ["dated", "directory"],
                   [("a", "dated"), ("b", "dated")])
        b = assess(["a", "b"], ["dated", "directory"],
                   [("a", "dated"), ("b", "directory")])
        self.assertEqual(a.represented, b.represented)
        self.assertEqual(a.distinct_cells, b.distinct_cells)
        self.assertEqual(a.common_classes, {"dated"})
        self.assertFalse(b.common_classes)
        self.assertEqual(dict(b.missing_by_class)["dated"], {"b"})

    def test_duplicate_cells_do_not_fill_missing_class(self):
        a = assess(["a", "b"], ["dated"], [("a", "dated")] * 3)
        self.assertEqual(a.distinct_cells, 1)
        self.assertEqual(a.represented, {"a"})
        self.assertFalse(a.common_classes)

    def test_unknown_or_empty_rosters_rejected(self):
        for args in [([], ["dated"], []), (["a"], [], []),
                     (["a"], ["dated"], [("b", "dated")]),
                     (["a"], ["dated"], [("a", "other")]),
                     ([" "], ["dated"], [])]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                assess(*args)

    def test_all_three_by_three_relations(self):
        entities, kinds = ("a", "b", "c"), ("x", "y", "z")
        universe = tuple(product(entities, kinds))
        for mask in range(1 << len(universe)):
            cells = {cell for i, cell in enumerate(universe) if mask & (1 << i)}
            result = assess(entities, kinds, cells)
            expected = {k for k in kinds
                        if all((e, k) in cells for e in entities)}
            self.assertEqual(result.common_classes, expected)
            self.assertEqual(result.represented,
                             {e for e in entities if any((e, k) in cells for k in kinds)})
            self.assertEqual(result.distinct_cells, len(cells))
            if result.common_classes:
                self.assertEqual(result.represented, set(entities))
            for k, absent in result.missing_by_class:
                self.assertEqual(absent, {e for e in entities if (e, k) not in cells})
