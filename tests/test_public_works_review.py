import itertools
import unittest

from public_works_review import ScopeBridge, prefix_coverage, scheduled_coverage


class PublicWorksReviewTests(unittest.TestCase):
    def test_headline_reduction_same_totals_opposite_common_change(self):
        reduced_cost = ScopeBridge(100, 80, 0, 0, True)
        reduced_scope = ScopeBridge(60, 80, 40, 0, True)
        self.assertEqual(reduced_cost.totals(), reduced_scope.totals())
        self.assertEqual(reduced_cost.common_scope_change(), -20)
        self.assertEqual(reduced_scope.common_scope_change(), 20)

    def test_incomparable_and_unknown_not_zero(self):
        for basis in (False, None):
            self.assertIsNone(ScopeBridge(40, 40, 0, 0, basis).common_scope_change())
        self.assertEqual(ScopeBridge(40, 40, 0, 0, True).common_scope_change(), 0)

    def test_same_total_late_cash(self):
        self.assertEqual(prefix_coverage(0, (5, 5), (5, 5)), (True, True))
        self.assertEqual(prefix_coverage(0, (0, 10), (5, 5)), (False, True))
        self.assertFalse(scheduled_coverage(0, (0, 10), (5, 5)))

    def test_financing_fee_can_move_shortfall(self):
        self.assertFalse(scheduled_coverage(0, (0, 10), (5, 5)))
        self.assertTrue(scheduled_coverage(0, (5, 5), (5, 5)))
        self.assertEqual(prefix_coverage(0, (5, 5), (5, 6)), (True, False))

    def test_missing_fields(self):
        self.assertEqual(prefix_coverage(0, (0, None), (1, 0)), (False, None))
        self.assertFalse(scheduled_coverage(0, (0, None), (1, 0)))
        self.assertIsNone(scheduled_coverage(1, (0, None), (1, 0)))
        self.assertIsNone(scheduled_coverage(1, (0,), (None,)))

    def test_exhaustive_three_cutoffs(self):
        for seq in itertools.product(range(3), repeat=7):
            opening, *flows = seq
            available = tuple(flows[:3])
            due = tuple(flows[3:])
            expected = tuple(opening + sum(available[:i]) >= sum(due[:i])
                             for i in range(1, 4))
            self.assertEqual(prefix_coverage(opening, available, due), expected)
            self.assertEqual(scheduled_coverage(opening, available, due),
                             all(expected))

    def test_bridge_accounting_exhaustive(self):
        for before, after, removed, added in itertools.product(range(5), repeat=4):
            b = ScopeBridge(before, after, removed, added, True)
            old, new = b.totals()
            self.assertEqual(new-old, b.common_scope_change()+added-removed)
            if new < old and after > before:
                self.assertGreater(removed, added)

    def test_empty_complete_scope_and_opening(self):
        self.assertEqual(prefix_coverage(0, (), ()), ())
        self.assertTrue(scheduled_coverage(0, (), ()))
        self.assertTrue(scheduled_coverage(5, (0, 1), (5, 1)))

    def test_invalid_values(self):
        for value in (-1, True, 1.5, "5"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    ScopeBridge(value, 0, 0, 0, True)
                with self.assertRaises(ValueError):
                    prefix_coverage(0, (value,), (0,))
        with self.assertRaises(ValueError):
            ScopeBridge(0, 0, 0, 0, 1)
        with self.assertRaises(ValueError):
            prefix_coverage(0, (1,), (1, 0))
