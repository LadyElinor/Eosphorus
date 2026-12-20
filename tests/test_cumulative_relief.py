import itertools
import unittest

from cumulative_relief import Topup, plan_topups, recognize_one_receipt


class CumulativeReliefTests(unittest.TestCase):
    def test_same_target_different_installments(self):
        a, b = plan_topups([("a", 90, 50), ("b", 90, 0)])
        self.assertEqual((a.additional, b.additional), (40, 90))
        self.assertEqual(a.prior + a.additional, b.prior + b.additional)

    def test_same_fraction_different_losses_and_histories(self):
        a, b = plan_topups([("a", 90, 50), ("b", 180, 0)])
        self.assertEqual((a.additional, b.additional), (40, 180))
        self.assertEqual((a.prior + a.additional) * 200,
                         (b.prior + b.additional) * 100)

    def test_excess_remains_visible(self):
        self.assertEqual(plan_topups([("a", 30, 40)]),
                         (Topup("a", 30, 40, 0, 10),))

    def test_zero_and_exact_target(self):
        self.assertEqual(plan_topups([("a", 0, 0), ("b", 20, 20)]),
                         (Topup("a", 0, 0, 0, 0), Topup("b", 20, 20, 0, 0)))

    def test_exhaustive_small_targets(self):
        for target, prior in itertools.product(range(8), repeat=2):
            row, = plan_topups([("a", target, prior)])
            self.assertEqual(prior + row.additional, max(prior, target))
            self.assertEqual(target + row.excess, max(prior, target))
            self.assertFalse(row.additional and row.excess)

    def test_invalid_targets(self):
        for rows in ([("a", -1, 0)], [("a", 1, -1)], [("a", True, 0)],
                     [("a", 1, 0.0)], [("", 1, 0)], [(" a", 1, 0)],
                     [("a", 1, 0), ("a", 2, 0)]):
            with self.assertRaises(ValueError):
                plan_topups(rows)

    def test_empty_roster(self):
        self.assertEqual(plan_topups([]), ())

    def test_two_recognitions_one_receipt(self):
        r = recognize_one_receipt(100, ["office-a", "office-b"])
        self.assertEqual(r.amount, 100)
        self.assertEqual(r.recognized_by, ("office-a", "office-b"))

    def test_receipt_amount_does_not_select_recognitions(self):
        a = recognize_one_receipt(100, ["office-a"])
        b = recognize_one_receipt(100, [])
        self.assertEqual(a.amount, b.amount)
        self.assertNotEqual(a.recognized_by, b.recognized_by)

    def test_invalid_recognition(self):
        for amount, labels in ((100, ["a", "a"]), (100, [" a"]),
                               (100, "a"), (True, []), (-1, [])):
            with self.assertRaises(ValueError):
                recognize_one_receipt(amount, labels)
