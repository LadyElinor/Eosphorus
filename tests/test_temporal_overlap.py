import itertools
import unittest

from temporal_overlap import PeriodBounds, Overlap, classify


def completions(p):
    return [(s, e)
            for s in range(p.start_low, p.start_high + 1)
            for e in range(p.end_low, p.end_high + 1) if s <= e]


class TemporalOverlapTests(unittest.TestCase):
    def test_all_small_bound_pairs(self):
        periods = []
        for endpoints in itertools.product(range(4), repeat=4):
            try:
                periods.append(PeriodBounds(*endpoints))
            except ValueError:
                pass
        for a, b in itertools.product(periods, repeat=2):
            outcomes = {s <= v and t <= e
                        for (s, e), (t, v) in
                        itertools.product(completions(a), completions(b))}
            expected = (Overlap.GUARANTEED if outcomes == {True}
                        else Overlap.IMPOSSIBLE if outcomes == {False}
                        else Overlap.POSSIBLE_ONLY)
            self.assertEqual(classify(a, b), expected, (a, b))

    def test_same_coarse_window_not_enough(self):
        a = PeriodBounds(0, 0, 2, 8)
        b = PeriodBounds(3, 7, 9, 9)
        self.assertEqual(classify(a, b), Overlap.POSSIBLE_ONLY)

    def test_boundary_touch_is_overlap_at_tick(self):
        self.assertEqual(classify(PeriodBounds(0, 0, 3, 3),
                                  PeriodBounds(3, 3, 5, 5)),
                         Overlap.GUARANTEED)

    def test_feasible_endpoint_clamping(self):
        self.assertEqual(PeriodBounds(3, 8, 0, 5).earliest_end, 3)
        self.assertEqual(PeriodBounds(3, 8, 0, 5).latest_start, 5)

    def test_invalid_or_unknown_bounds(self):
        for args in [(3, 4, 0, 2), (2, 1, 3, 4), (0, 1, 3, 2),
                     (0, 1, 1, None), (-1, 0, 0, 1),
                     (False, 0, 0, 1), (0.0, 0, 0, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                PeriodBounds(*args)
