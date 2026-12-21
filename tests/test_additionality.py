from fractions import Fraction
from itertools import product
import unittest

from additionality import Additionality, compare


class AdditionalityTests(unittest.TestCase):
    def test_same_observed_ratio_different_effect(self):
        self.assertEqual(compare(10, 100, (0, 0)).observed_ratio, 10)
        self.assertEqual(compare(10, 100, (0, 0)).effect_bounds, (100, 100))
        self.assertEqual(compare(10, 100, (100, 100)).effect_bounds, (0, 0))
        self.assertEqual(compare(10, 100, (130, 130)).effect_bounds, (-30, -30))

    def test_unknown_is_not_zero(self):
        self.assertEqual(compare(10, 100), Additionality(Fraction(10), None, None))

    def test_crosses_zero(self):
        result = compare(10, 100, (80, 130))
        self.assertEqual(result.effect_bounds, (-30, 20))
        self.assertEqual(result.effect_ratio_bounds, (Fraction(-3), Fraction(2)))

    def test_exact_fraction(self):
        result = compare(3, 7, (2, 4))
        self.assertEqual(result.observed_ratio, Fraction(7, 3))
        self.assertEqual(result.effect_ratio_bounds, (Fraction(1), Fraction(5, 3)))

    def test_zero_observed_can_hide_displacement(self):
        self.assertEqual(compare(2, 0, (0, 5)).effect_bounds, (-5, 0))

    def test_exhaustive_small_intervals(self):
        for observed, lo, hi in product(range(6), repeat=3):
            if lo > hi:
                continue
            result = compare(2, observed, (lo, hi))
            effects = [observed - baseline for baseline in range(lo, hi + 1)]
            self.assertEqual(result.effect_bounds, (min(effects), max(effects)))
            self.assertEqual(result.effect_ratio_bounds,
                             (Fraction(min(effects), 2), Fraction(max(effects), 2)))

    def test_invalid_inputs(self):
        for args in [(0, 1), (-1, 1), (True, 1), (1, False), (1, -1),
                     (1, 1.0), (1, 1, (2, 1)), (1, 1, (-1, 2)),
                     (1, 1, (False, 1)), (1, 1, [0, 1]), (1, 1, (0,))]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                compare(*args)
