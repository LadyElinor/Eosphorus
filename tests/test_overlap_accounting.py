import unittest

from overlap_accounting import Scope, Total, union_bounds, partition

S = Scope("count", "eligible population", "period 1", "received")


def total(n):
    return Total(n, S)


class OverlapAccountingTests(unittest.TestCase):
    def test_sharp_all_small_marginals(self):
        for a in range(21):
            for b in range(21):
                actual = {(a - z) + (b - z) + z for z in range(min(a, b) + 1)}
                low, high = union_bounds(total(a), total(b))
                self.assertEqual(actual, set(range(low, high + 1)))
                for u in actual:
                    x, y, z = partition(total(a), total(b), u)
                    self.assertGreaterEqual(min(x, y, z), 0)
                    self.assertEqual((x + z, y + z, x + y + z), (a, b, u))

    def test_same_marginals_two_worlds(self):
        self.assertEqual(partition(total(60), total(50), 60), (10, 0, 50))
        self.assertEqual(partition(total(60), total(50), 110), (60, 50, 0))

    def test_capacity(self):
        for a in range(6):
            for b in range(6):
                for cap in range(max(a, b), a + b + 2):
                    l, h = union_bounds(total(a), total(b), capacity=cap)
                    expected = {a + b - z for z in range(min(a, b) + 1) if a + b - z <= cap}
                    self.assertEqual(set(range(l, h + 1)), expected)
                    for u in expected:
                        self.assertEqual(sum(partition(total(a), total(b), u, capacity=cap)), u)
        with self.assertRaises(ValueError):
            union_bounds(total(6), total(5), capacity=4)

    def test_empty_and_invalid(self):
        self.assertEqual(partition(total(0), total(0), 0), (0, 0, 0))
        for n in (False, -1, None, 0.5):
            with self.assertRaises(ValueError):
                total(n)
        for n in (False, None, 1, 12):
            with self.assertRaises(ValueError):
                partition(total(6), total(5), n)
        with self.assertRaises(ValueError):
            Scope("count", "eligible population", "", "received")

    def test_stage_and_units_are_not_interchangeable(self):
        for other in (Scope("count", "eligible population", "period 1", "ordered"),
                      Scope("dollars/year", "eligible population", "period 1", "received"),
                      Scope("count", "other population", "period 1", "received"),
                      Scope("count", "eligible population", "period 2", "received")):
            with self.assertRaises(ValueError):
                union_bounds(total(5), Total(6, other))
