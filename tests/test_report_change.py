import itertools
import unittest

from report_change import actual_changed, report_changed


class ReportChangeTests(unittest.TestCase):
    def test_same_reports_and_post_different_histories(self):
        self.assertTrue(report_changed(40, 30))
        self.assertFalse(actual_changed(30, 30, comparable=True))
        self.assertTrue(actual_changed(40, 30, comparable=True))

    def test_equal_reports_can_hide_change(self):
        self.assertFalse(report_changed(30, 30))
        self.assertTrue(actual_changed(40, 30, comparable=True))

    def test_missing_endpoints(self):
        for before, after in [(None, 30), (40, None), (None, None)]:
            self.assertIsNone(actual_changed(before, after, comparable=True))

    def test_incomparable(self):
        self.assertIsNone(actual_changed(40, 30, comparable=False))
        self.assertIsNone(actual_changed(30, 30, comparable=False))

    def test_zero_is_not_unknown(self):
        self.assertFalse(actual_changed(0, 0, comparable=True))
        self.assertTrue(actual_changed(1, 0, comparable=True))

    def test_small_exhaustive(self):
        for before, after, comparable in itertools.product(
            [None, 0, 1, 2], [None, 0, 1, 2], [False, True]
        ):
            result = actual_changed(before, after, comparable=comparable)
            if before is None or after is None or not comparable:
                self.assertIsNone(result)
            else:
                self.assertIs(result, before != after)

    def test_malformed_inputs(self):
        for bad in [True, -1, 1.0, "1"]:
            with self.assertRaises(ValueError):
                report_changed(bad, 0)
            with self.assertRaises(ValueError):
                actual_changed(0, bad, comparable=False)
        with self.assertRaises(ValueError):
            report_changed(None, 0)
        with self.assertRaises(ValueError):
            actual_changed(0, 0, comparable=1)


if __name__ == "__main__":
    unittest.main()
