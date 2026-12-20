import itertools
import unittest

from availability_window import WindowCounts, count_window


class AvailabilityWindowTests(unittest.TestCase):
    def test_same_report_different_present(self):
        first = count_window(0, 10, [("a", 0), ("b", 10)])
        second = count_window(0, 10, [("a", 0), ("b", 0)])
        self.assertEqual(first.reported, second.reported)
        self.assertNotEqual(first.now, second.now)

    def test_inclusive_boundaries(self):
        self.assertEqual(count_window(5, 10, list(zip("abcde", [4, 5, 6, 10, 11]))),
                         WindowCounts(2, 2, 1))

    def test_no_present_units(self):
        self.assertEqual(count_window(0, 10, [("a", 1), ("b", 10)]),
                         WindowCounts(0, 2, 0))

    def test_zero_width(self):
        self.assertEqual(count_window(5, 5, [("a", 5), ("b", 6)]),
                         WindowCounts(1, 0, 1))

    def test_empty(self):
        self.assertEqual(count_window(0, 10, []), WindowCounts(0, 0, 0))

    def test_invalid_roster_and_ticks(self):
        for units in ([("a", 0), ("a", 1)], [("", 0)], [(" a", 0)],
                      [("a", -1)], [("a", True)], [(1, 0)], [("a", 1.0)]):
            with self.assertRaises(ValueError):
                count_window(0, 10, units)
        for now, horizon in ((2, 1), (-1, 0), (0, True), (0.0, 1)):
            with self.assertRaises(ValueError):
                count_window(now, horizon, [])

    def test_exhaustive_small_rosters(self):
        for dates in itertools.product(range(4), repeat=3):
            units = list(zip("abc", dates))
            for now in range(4):
                for horizon in range(now, 4):
                    counts = count_window(now, horizon, units)
                    self.assertEqual(counts.now, sum(d <= now for d in dates))
                    self.assertEqual(counts.reported, sum(d <= horizon for d in dates))
                    self.assertEqual(counts.now + counts.future + counts.later, 3)
                    self.assertLessEqual(counts.now, counts.reported)
