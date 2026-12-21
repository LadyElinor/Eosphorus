import itertools
import unittest
from collections import defaultdict

from counterparty_margins import allocation, cell_bounds, margins


class CounterpartyMarginTests(unittest.TestCase):
    def test_matching_totals_not_pairing(self):
        direct = allocation(10, 10, 10, 10, 10)
        crossed = allocation(10, 10, 10, 10, 0)
        self.assertEqual(margins(direct), margins(crossed))
        self.assertEqual((direct, crossed), ((10, 0, 0, 10), (0, 10, 10, 0)))

    def test_nonzero_lower_bound(self):
        self.assertEqual(cell_bounds(7, 2, 6, 3), (4, 6))
        self.assertEqual(allocation(7, 2, 6, 3, 4), (4, 3, 2, 0))

    def test_collapsed_bounds(self):
        self.assertEqual(cell_bounds(7, 0, 6, 1), (6, 6))
        self.assertEqual(allocation(7, 0, 6, 1, 6), (6, 1, 0, 0))

    def test_empty(self):
        self.assertEqual(cell_bounds(0, 0, 0, 0), (0, 0))
        self.assertEqual(allocation(0, 0, 0, 0, 0), (0, 0, 0, 0))

    def test_unbalanced_and_invalid(self):
        for values in ((1, 1, 1, 0), (-1, 1, 0, 0), (True, 0, 1, 0),
                       (1.0, 0, 1, 0), (None, 0, 1, 0)):
            with self.subTest(values=values), self.assertRaises(ValueError):
                cell_bounds(*values)

    def test_outside_range(self):
        for x in (3, 7, -1, 4.0, True, None):
            with self.subTest(x=x), self.assertRaises(ValueError):
                allocation(7, 2, 6, 3, x)

    def test_exhaustive_small_closed_ledger(self):
        # Every possible allocation with total <= 8, not just selected examples.
        groups = defaultdict(set)
        for cells in itertools.product(range(9), repeat=4):
            if sum(cells) <= 8:
                groups[margins(cells)].add(cells[0])
        for key, values in groups.items():
            lo, hi = cell_bounds(*key)
            self.assertEqual(values, set(range(lo, hi + 1)))
            for x in values:
                result = allocation(*key, x)
                self.assertEqual(margins(result), key)
                self.assertEqual(result[0], x)


if __name__ == "__main__":
    unittest.main()
