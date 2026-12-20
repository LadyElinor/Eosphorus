import unittest
from itertools import product

from rework_accounting import ReworkEvent, account_rework


ROSTER = ("a", "b", "c")


def events_for(counts):
    return [ReworkEvent(f"{case}-{i}", case)
            for case, n in zip(ROSTER, counts) for i in range(n)]


class ReworkAccountingTests(unittest.TestCase):
    def test_equal_totals_different_peak_and_cap(self):
        a = account_rework(ROSTER, events_for((4, 1, 1)), 3)
        b = account_rework(ROSTER, events_for((2, 2, 2)), 3)
        self.assertEqual(a.total, b.total)
        self.assertEqual(a.total, 6)
        self.assertEqual((a.peak, b.peak), (4, 2))
        self.assertEqual(a.above_cap, ("a",))
        self.assertEqual(b.above_cap, ())

    def test_zero_event_cases_are_not_dropped(self):
        result = account_rework(ROSTER, events_for((0, 3, 0)), 0)
        self.assertEqual(result.counts, (("a", 0), ("b", 3), ("c", 0)))
        self.assertEqual(result.above_cap, ("b",))
        empty = account_rework(ROSTER, [], 0)
        self.assertEqual((empty.total, empty.peak, empty.above_cap), (0, 0, ()))

    def test_reject_duplicate_events_and_unknown_cases(self):
        for events in ([ReworkEvent("x", "a"), ReworkEvent("x", "a")],
                       [ReworkEvent("x", "a"), ReworkEvent("x", "b")],
                       [ReworkEvent("x", "z")], [ReworkEvent("", "a")]):
            with self.subTest(events=events), self.assertRaises(ValueError):
                account_rework(ROSTER, events, 3)

    def test_invalid_roster_and_cap(self):
        for roster in ((), ("a", "a"), (" ",), (None,)):
            with self.subTest(roster=roster), self.assertRaises(ValueError):
                account_rework(roster, [], 3)
        for cap in (-1, True, 2.5):
            with self.subTest(cap=cap), self.assertRaises(ValueError):
                account_rework(ROSTER, [], cap)

    def test_exhaustive_small_distributions(self):
        for counts in product(range(5), repeat=3):
            for cap in range(5):
                result = account_rework(ROSTER, events_for(counts), cap)
                self.assertEqual(result.total, sum(counts))
                self.assertEqual(result.peak, max(counts))
                self.assertEqual(bool(result.above_cap), max(counts) > cap)
                if not result.above_cap:
                    self.assertLessEqual(result.total, len(ROSTER) * cap)
