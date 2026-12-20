import itertools
import unittest

from restriction_duration import Restriction, account_restrictions


def run(periods, cap=3, window=(0, 6)):
    return account_restrictions("member", "hall", *window, cap,
        [Restriction(str(i), "member", "hall", lo, hi)
         for i, (lo, hi) in enumerate(periods)])


class RestrictionDurationTests(unittest.TestCase):
    def test_serial_short_orders_exceed_cumulative_cap(self):
        a = run([(0, 3), (3, 6)])
        self.assertEqual(a.max_order_ticks, 3)
        self.assertEqual(a.distinct_ticks, 6)
        self.assertTrue(a.cap_exceeded)

    def test_split_does_not_reset_clock(self):
        a, b = run([(0, 6)]), run([(0, 2), (2, 6)])
        self.assertEqual((a.distinct_ticks, a.longest_continuous_ticks),
                         (b.distinct_ticks, b.longest_continuous_ticks))

    def test_overlap_counts_once(self):
        a = run([(0, 4), (2, 6)])
        self.assertEqual((a.total_order_ticks, a.distinct_ticks), (8, 6))

    def test_gaps_distinguish_total_from_continuous(self):
        a = run([(0, 2), (4, 6)])
        self.assertEqual((a.distinct_ticks, a.longest_continuous_ticks), (4, 2))

    def test_clipping_and_half_open_boundaries(self):
        a = run([(0, 2), (2, 4), (6, 8), (5, 9)], window=(2, 6))
        self.assertEqual((a.total_order_ticks, a.distinct_ticks), (3, 3))
        self.assertFalse(a.cap_exceeded)

    def test_no_orders_zero_cap(self):
        self.assertFalse(run([], cap=0).cap_exceeded)
        self.assertTrue(run([(1, 2)], cap=0).cap_exceeded)

    def test_reject_scope_mismatch_and_duplicate_ids(self):
        a = Restriction("a", "member", "hall", 0, 1)
        for bad in [a, Restriction("b", "other", "hall", 0, 1),
                    Restriction("b", "member", "other", 0, 1),
                    Restriction(" ", "member", "hall", 0, 1)]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                account_restrictions("member", "hall", 0, 6, 3, [a, bad])

    def test_reject_bad_ticks(self):
        for period in [(2, 2), (3, 2), (-1, 1), (False, 1), (1, 2.5)]:
            with self.subTest(period=period), self.assertRaises(ValueError):
                run([period])
        for cap, window in [(-1, (0, 6)), (True, (0, 6)), (3, (2, 2)),
                            (3, (-1, 6)), (3, (1, 0))]:
            with self.subTest(cap=cap, window=window), self.assertRaises(ValueError):
                run([], cap, window)

    def test_small_pair_exhaustion(self):
        periods = list(itertools.combinations(range(6), 2))
        for a, b in itertools.product(periods, repeat=2):
            ticks = set(range(*a)) | set(range(*b))
            expected = ticks & set(range(1, 4))
            result = run([a, b], window=(1, 4))
            self.assertEqual(result.distinct_ticks, len(expected))
            self.assertEqual(result, run([b, a], window=(1, 4)))

    def test_large_ticks_do_not_require_enumeration(self):
        a = run([(0, 10**20), (10**19, 10**21)], window=(0, 10**21))
        self.assertEqual(a.distinct_ticks, 10**21)


if __name__ == "__main__":
    unittest.main()
