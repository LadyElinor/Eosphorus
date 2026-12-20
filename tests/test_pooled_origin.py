import unittest

from pooled_origin import OriginBounds, origin_bounds


class PooledOriginTests(unittest.TestCase):
    def test_mixed_pool(self):
        bounds = origin_bounds(80, 20, 50)
        self.assertEqual(bounds, OriginBounds(30, 50))
        self.assertTrue(bounds.permits(30))
        self.assertTrue(bounds.permits(50))
        self.assertFalse(bounds.permits(29))
        self.assertFalse(bounds.permits(51))

    def test_other_funds_can_cover_whole_payment(self):
        self.assertEqual(origin_bounds(20, 80, 50), OriginBounds(0, 20))

    def test_pure_pools(self):
        self.assertEqual(origin_bounds(0, 50, 40), OriginBounds(0, 0))
        self.assertEqual(origin_bounds(50, 0, 40), OriginBounds(40, 40))

    def test_full_withdrawal(self):
        self.assertEqual(origin_bounds(80, 20, 100), OriginBounds(80, 80))

    def test_empty_and_zero(self):
        self.assertEqual(origin_bounds(0, 0, 0), OriginBounds(0, 0))
        self.assertEqual(origin_bounds(30, 40, 0), OriginBounds(0, 0))

    def test_overdraw(self):
        for args in [(0, 0, 1), (3, 4, 8)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                origin_bounds(*args)

    def test_invalid_amounts(self):
        for position in range(3):
            for bad in (-1, True, 1.0, "1", None):
                args = [3, 4, 2]
                args[position] = bad
                with self.subTest(args=args), self.assertRaises(ValueError):
                    origin_bounds(*args)

    def test_invalid_proposed_contribution(self):
        bounds = origin_bounds(10, 10, 5)
        for bad in (True, 2.0, "2", None):
            self.assertFalse(bounds.permits(bad))

    def test_large_integer_amounts(self):
        unit = 10**100
        self.assertEqual(origin_bounds(8*unit, 2*unit, 5*unit),
                         OriginBounds(3*unit, 5*unit))

    def test_exhaustive_small_pools(self):
        for traced in range(7):
            for other in range(7):
                for paid in range(traced + other + 1):
                    bounds = origin_bounds(traced, other, paid)
                    # Independent enumeration of all two-category allocations.
                    feasible = {x for x in range(traced + 1)
                                for y in range(other + 1) if x + y == paid}
                    self.assertEqual(
                        feasible, set(range(bounds.lower, bounds.upper + 1)),
                        (traced, other, paid))
                    self.assertEqual(
                        feasible,
                        {x for x in range(paid + 1) if bounds.permits(x)})


if __name__ == "__main__":
    unittest.main()
