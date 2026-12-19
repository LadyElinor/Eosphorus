import itertools
import unittest

from screening_bounds import Stratum, screening_bounds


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
