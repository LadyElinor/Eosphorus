import unittest

from settlement_allocation import unreconciled_amounts


class SettlementAllocationTests(unittest.TestCase):
    def test_equal_receipts_different_duty_credit(self):
        self.assertEqual(unreconciled_amounts(100, (140,), (0,)), (140,))
        self.assertEqual(unreconciled_amounts(100, (140,), (100,)), (40,))

    def test_one_receipt_cannot_fully_credit_two_distinct_debts(self):
        with self.assertRaises(ValueError):
            unreconciled_amounts(100, (100, 100), (100, 100))
        self.assertEqual(
            unreconciled_amounts(100, (100, 100), (100, 0)), (0, 100)
        )

    def test_all_small_allocations(self):
        for receipt in range(9):
            for d1 in range(9):
                for d2 in range(9):
                    for c1 in range(d1 + 1):
                        for c2 in range(d2 + 1):
                            if c1 + c2 > receipt:
                                with self.assertRaises(ValueError):
                                    unreconciled_amounts(receipt, (d1, d2), (c1, c2))
                            else:
                                r1, r2 = unreconciled_amounts(
                                    receipt, (d1, d2), (c1, c2)
                                )
                                self.assertTrue(max(0, d1-receipt) <= r1 <= d1)
                                self.assertTrue(max(0, d2-receipt) <= r2 <= d2)
                                self.assertEqual(d1 + d2 - r1 - r2, c1 + c2)

    def test_empty_partial_and_invalid(self):
        self.assertEqual(unreconciled_amounts(0, (), ()), ())
        self.assertEqual(unreconciled_amounts(100, (30, 40), (10, 20)), (20, 20))
        for args in (
            (True, (1,), (0,)), (-1, (), ()), (1, (False,), (0,)),
            (1, (1,), (0.5,)), (1, (1,), (-1,)), (10, (1,), (2,)),
            (10, (1, 2), (1,)),
        ):
            with self.assertRaises(ValueError):
                unreconciled_amounts(*args)
