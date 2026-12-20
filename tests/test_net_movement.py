import unittest

from net_movement import Entry, Movement, summarize


class NetMovementTests(unittest.TestCase):
    def test_balanced_changes_differ_from_empty(self):
        active = summarize([Entry("a", 100), Entry("b", -100)], complete=True)
        empty = summarize([], complete=True)
        self.assertEqual(active.net, empty.net)
        self.assertEqual(active.gross, 200)
        self.assertEqual(empty.gross, 0)

    def test_same_nonzero_net_different_gross(self):
        a = summarize([Entry("a", 10)], complete=True)
        b = summarize([Entry("a", 110), Entry("b", -100)], complete=True)
        self.assertEqual(a.net, b.net)
        self.assertEqual((a.gross, b.gross), (10, 210))

    def test_zero_value_can_have_action_label(self):
        rows = [Entry("a", 0, "amend terms")]
        self.assertEqual(summarize(rows, complete=True), Movement(0, 0, 1, 1))
        self.assertEqual(rows[0].action, "amend terms")

    def test_unresolved_distinct_from_zero(self):
        self.assertIsNone(summarize([Entry("a", None)], complete=True))

    def test_incomplete_even_if_empty(self):
        self.assertIsNone(summarize([], complete=False))

    def test_duplicate_identity_rejected(self):
        with self.assertRaises(ValueError):
            summarize([Entry("a", 10), Entry("a", -10)], complete=True)

    def test_no_coercion(self):
        for invalid in (True, 1.5, "10"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                Entry("a", invalid)
        with self.assertRaises(ValueError):
            Entry(" ", 0)
        with self.assertRaises(ValueError):
            summarize([], complete=1)

    def test_aggregate_does_not_bind_recipient(self):
        a = [Entry("north", 20), Entry("south", -20)]
        b = [Entry("north", -20), Entry("south", 20)]
        self.assertEqual(summarize(a, complete=True), summarize(b, complete=True))
        self.assertNotEqual(a[0].amount, b[0].amount)

    def test_order_invariant(self):
        a = [Entry("a", 4), Entry("b", -2), Entry("c", 0)]
        self.assertEqual(summarize(a, complete=True),
                         summarize(reversed(a), complete=True))
        self.assertEqual(summarize(a, complete=True), Movement(4, 2, 3, 1))
