import unittest

from affiliation_projection import affected, project, weights, withdraw


class AffiliationProjectionTests(unittest.TestCase):
    def test_equal_weighted_triangle_different_affiliations(self):
        one = project([("joint", "ABC")])
        three = project([("ab", "AB"), ("ac", "AC"), ("bc", "BC")])
        self.assertEqual(weights(one), weights(three))
        self.assertNotEqual(one, three)
        self.assertEqual(len(withdraw(one, ["joint"])), 0)
        self.assertEqual(len(withdraw(three, ["ab"])), 2)

    def test_touched_not_lost(self):
        graph = project([("x", "ABC"), ("y", "AB"), ("z", "DE")])
        self.assertEqual(affected(graph, ["x"]), {("A", "B"), ("A", "C"), ("B", "C")})
        self.assertEqual(withdraw(graph, ["x"]),
                         {("A", "B"): frozenset({"y"}), ("D", "E"): frozenset({"z"})})

    def test_no_self_edge_or_duplicate_support(self):
        self.assertEqual(project([("g", ["A", "A", "B"])]),
                         {("A", "B"): frozenset({"g"})})

    def test_single_group_blowup(self):
        graph = project([("group", ["A", "B", "C", "D", "E"])])
        self.assertEqual(len(graph), 10)
        self.assertEqual(sum(weights(graph).values()), 10)
        self.assertEqual(set().union(*graph.values()), {"group"})

    def test_none_and_singleton(self):
        self.assertEqual(project([("x", []), ("y", ["A"])]), {})
        self.assertEqual(withdraw({}, ["x"]), {})

    def test_duplicate_group_id_rejected(self):
        with self.assertRaises(ValueError):
            project([("same", "AB"), ("same", "BC")])

    def test_blank_ids_rejected(self):
        for records in [[("", "AB")], [("g", ["A", ""] )]]:
            with self.subTest(records=records), self.assertRaises(ValueError):
                project(records)

    def test_withdraw_unknown_preserves_graph(self):
        graph = project([("x", "AB")])
        self.assertEqual(withdraw(graph, ["z"]), graph)
        self.assertEqual(affected(graph, ["z"]), set())
