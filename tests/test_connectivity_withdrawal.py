import itertools
import unittest
from fractions import Fraction

from connectivity_withdrawal import assess


class ConnectivityWithdrawalTests(unittest.TestCase):
    def test_survivor_share_can_rise_while_connectivity_falls(self):
        r = assess(list("abcd"), [("a", "b"), ("b", "c")],
                   list("ab"), [("a", "b")])
        self.assertEqual(r.before.survivor_share, Fraction(3, 4))
        self.assertEqual(r.after.survivor_share, 1)
        self.assertEqual(r.after.original_share, Fraction(1, 2))
        self.assertEqual((r.before.connected_pairs, r.after.connected_pairs), (3, 1))

    def test_unconnected_roster_and_empty(self):
        r = assess(["a", "b"], [], [], [])
        self.assertIsNone(r.after.survivor_share)
        self.assertEqual(r.after.original_share, 0)
        e = assess([], [], [], [])
        self.assertIsNone(e.before.original_share)
        self.assertIsNone(e.after.survivor_share)

    def test_cannot_silently_add_or_use_removed_endpoint(self):
        for after, edges in ((["a", "b", "c"], []), (["a", "b"], [("a", "b")]),
                             (["a"], [("a", "b")])):
            with self.assertRaises(ValueError):
                assess(["a", "b"], [], after, edges)

    def test_input_validation_and_undirected_deduplication(self):
        for roster, edges in ((["a", "a"], []), ([""], []), (["a"], [("a", "a")])):
            with self.assertRaises(ValueError):
                assess(roster, edges, [], [])
        r = assess(["a", "b"], [("a", "b"), ("b", "a")],
                   ["b", "a"], [("b", "a")])
        self.assertEqual(r.before, r.after)
        self.assertEqual(r.before.edges, 1)

    def test_exhaustive_four_node_deletions(self):
        nodes = tuple("abcd")
        pairs = tuple(itertools.combinations(nodes, 2))
        def subset(items):
            for bits in itertools.product((False, True), repeat=len(items)):
                yield tuple(x for x, keep in zip(items, bits) if keep)
        for edges in subset(pairs):
            for roster in subset(nodes):
                possible = tuple(e for e in edges if set(e) <= set(roster))
                for remaining in subset(possible):
                    r = assess(nodes, edges, roster, remaining)
                    self.assertLessEqual(r.after.largest, r.before.largest)
                    self.assertLessEqual(r.after.connected_pairs, r.before.connected_pairs)
                    self.assertLessEqual(r.after.original_share, r.before.original_share)
                    if roster == nodes:
                        self.assertLessEqual(r.after.survivor_share, r.before.survivor_share)
