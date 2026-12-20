import itertools
import unittest
from fractions import Fraction

from screening_bounds import GroupOutcome, Stratum, composition_rates, screening_bounds


class ScreeningBoundsTests(unittest.TestCase):
    def test_perfect_flagged_review_leaves_misses_open(self):
        bounds = screening_bounds(Stratum(8, 8, 0), Stratum(92, 0, 0))
        self.assertEqual(bounds.true_positive, (8, 8))
        self.assertEqual(bounds.false_positive, (0, 0))
        self.assertEqual(bounds.false_negative, (0, 92))
        self.assertEqual(bounds.total_target, (8, 100))

    def test_nonresponse_is_unresolved(self):
        bounds = screening_bounds(Stratum(100, 0, 26), Stratum(0, 0, 0))
        self.assertEqual(bounds.true_positive, (0, 74))
        self.assertEqual(bounds.false_positive, (26, 100))
        self.assertEqual(bounds.total_target, (0, 74))

    def test_reference_review_on_both_strata(self):
        bounds = screening_bounds(Stratum(10, 4, 6), Stratum(90, 3, 75))
        self.assertEqual(bounds.true_positive, (4, 4))
        self.assertEqual(bounds.false_positive, (6, 6))
        self.assertEqual(bounds.false_negative, (3, 15))
        self.assertEqual(bounds.true_negative, (75, 87))
        self.assertEqual(bounds.total_target, (7, 19))
        self.assertEqual(screening_bounds(Stratum(0, 0, 0), Stratum(0, 0, 0)).total_target,
                         (0, 0))

    def test_invalid_counts_and_missing_stratum(self):
        for counts in ((True, 0, 0), (1, False, 0), (2, 1, 2), (1, -1, 0),
                       (1.0, 1, 0), (0, 1, 0), (None, 0, 0)):
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                Stratum(*counts)
        with self.assertRaises(ValueError):
            screening_bounds(Stratum(2, 1, 1), None)

    def test_sharp_bounds_for_all_small_assignments(self):
        strata = [Stratum(n, p, q) for n in range(5)
                  for p in range(n + 1) for q in range(n - p + 1)]
        for f, u in itertools.product(strata, repeat=2):
            actual = []
            for a, b in itertools.product(range(f.unknown + 1), range(u.unknown + 1)):
                tp, fn = f.confirmed_target + a, u.confirmed_target + b
                actual.append((tp, f.total - tp, fn, u.total - fn, tp + fn))
            result = screening_bounds(f, u)
            for interval, values in zip((result.true_positive, result.false_positive,
                                          result.false_negative, result.true_negative,
                                          result.total_target), zip(*actual)):
                self.assertEqual(set(values), set(range(interval[0], interval[1] + 1)))


class CompositionTests(unittest.TestCase):
    def test_same_case_share_and_overall_rate_opposite_subgroup_rates(self):
        x = composition_rates(GroupOutcome(50, 40), GroupOutcome(150, 60))
        y = composition_rates(GroupOutcome(140, 40), GroupOutcome(60, 60))
        self.assertEqual(x.case_share_a, y.case_share_a)
        self.assertEqual(x.case_share_a, Fraction(2, 5))
        self.assertEqual(x.overall_rate, y.overall_rate)
        self.assertEqual(x.overall_rate, Fraction(1, 2))
        self.assertGreater(x.rate_a, x.rate_b)
        self.assertLess(y.rate_a, y.rate_b)

    def test_no_affected_cases_has_no_case_share(self):
        x = composition_rates(GroupOutcome(3, 0), GroupOutcome(1, 0))
        self.assertIsNone(x.case_share_a)
        self.assertEqual(x.population_share_a, Fraction(3, 4))
        self.assertEqual((x.rate_a, x.rate_b, x.overall_rate), (0, 0, 0))

    def test_invalid_or_absent_population(self):
        for counts in ((0, 0), (True, 1), (1, False), (2, 3),
                       (1, -1), (1.0, 1), (None, 0)):
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                GroupOutcome(*counts)
        with self.assertRaises(ValueError):
            composition_rates(GroupOutcome(1, 1), None)

    def test_rate_and_share_comparisons_agree_for_small_partitions(self):
        groups = [GroupOutcome(n, k) for n in range(1, 8)
                  for k in range(n + 1)]
        for a, b in itertools.product(groups, repeat=2):
            rates = composition_rates(a, b)
            if rates.case_share_a is not None:
                self.assertEqual(rates.rate_a > rates.rate_b,
                                 rates.case_share_a > rates.population_share_a)
                self.assertEqual(rates.rate_a == rates.rate_b,
                                 rates.case_share_a == rates.population_share_a)
