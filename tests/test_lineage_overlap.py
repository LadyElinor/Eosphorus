import itertools
import unittest

from lineage_overlap import Overlap, analyze


class LineageOverlapTests(unittest.TestCase):
    def test_bridge_changes_group_not_earlier_pair(self):
        before = analyze({"A": ["x"], "C": ["y"]})
        after = analyze({"C": ["y"], "B": ["y", "x"], "A": ["x"]})
        self.assertEqual(before.connected_families, (("A",), ("C",)))
        self.assertEqual(after.connected_families, (("A", "B", "C"),))
        self.assertEqual(after.pairs, (Overlap("A", "B", ("x",)),
                                       before.pairs[0],
                                       Overlap("B", "C", ("y",))))
        self.assertEqual(after, analyze({"A": ["x"], "B": ["x", "y"], "C": ["y"]}))

    def test_unknown_and_copies(self):
        result = analyze({"A": ["x"], "B": ["x"], "C": [], "D": []})
        self.assertEqual(result.connected_families, (("A", "B"), ("C",), ("D",)))
        self.assertEqual(result.no_listed_origins, ("C", "D"))
        self.assertEqual([p for p in result.pairs if p.shared], [Overlap("A", "B", ("x",))])
        self.assertEqual(analyze({}).pairs, ())
        self.assertEqual(analyze({}).connected_families, ())

    def test_reject_malformed(self):
        for malformed in (None, [], {"": []}, {" A": []}, {"A": "x"},
                          {"A": [None]}, {"A": [""]}, {"A": ["x", "x"]},
                          {"A": [["x"]]}):
            with self.subTest(malformed=malformed), self.assertRaises(ValueError):
                analyze(malformed)

    def test_all_512_three_contribution_assignments(self):
        subsets = [tuple(x for i, x in enumerate("xyz") if bits & (1 << i))
                   for bits in range(8)]
        for a, b, c in itertools.product(subsets, repeat=3):
            report = analyze(dict(zip("ABC", (a, b, c))))
            ab, ac, bc = (set(a) & set(b), set(a) & set(c), set(b) & set(c))
            self.assertEqual([set(p.shared) for p in report.pairs], [ab, ac, bc])
            # For exactly three vertices, connectivity needs at most two edges.
            for left, right, connected in (
                ("A", "B", bool(ab or (ac and bc))),
                ("A", "C", bool(ac or (ab and bc))),
                ("B", "C", bool(bc or (ab and ac))),
            ):
                self.assertEqual(any(left in f and right in f for f in report.connected_families),
                                 connected)
