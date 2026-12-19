import unittest

from ledger_reconciliation import Repair, possible_repairs


class LedgerReconciliationTests(unittest.TestCase):
    def test_ambiguous_excess(self):
        self.assertEqual(possible_repairs((60, 50), 100),
                         (Repair(0, (50, 50), 100), Repair(1, (60, 40), 100),
                          Repair(None, (60, 50), 110)))

    def test_deficit(self):
        self.assertEqual(possible_repairs((1, 2), 5),
                         (Repair(0, (3, 2), 5), Repair(1, (1, 4), 5),
                          Repair(None, (1, 2), 3)))

    def test_nonnegative_boundary(self):
        self.assertEqual(possible_repairs((1, 9), 2),
                         (Repair(1, (1, 1), 2), Repair(None, (1, 9), 10)))

    def test_empty_ledger(self):
        self.assertEqual(possible_repairs((), 8), (Repair(None, (), 0),))

    def test_balance_is_not_truth(self):
        self.assertEqual(possible_repairs((60, 40), 100), ())
        self.assertEqual(sum((50, 50)), sum((60, 40)))

    def test_invalid_units(self):
        for rows, total in (((-1,), 0), ((True,), 1), ((1,), -1), ((1.5,), 1)):
            with self.subTest(rows=rows, total=total), self.assertRaises(ValueError):
                possible_repairs(rows, total)
