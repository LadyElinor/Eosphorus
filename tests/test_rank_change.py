import itertools
import unittest

from rank_change import compare


class RankChangeTests(unittest.TestCase):
    def test_rise_with_declining_score(self):
        report = compare("a", {"a": 8, "b": 9}, {"a": 7, "b": 6},
                         comparable_score_basis=True)
        self.assertEqual((report.before_rank, report.after_rank, report.score_change),
                         (2, 1, -1))
        self.assertEqual((report.before_common_rank, report.after_common_rank), (2, 1))

    def test_departure_only(self):
        report = compare("a", {"a": 5, "b": 8}, {"a": 5}, comparable_score_basis=True)
        self.assertEqual((report.before_rank, report.after_rank), (2, 1))
        self.assertEqual((report.before_common_rank, report.after_common_rank), (1, 1))
        self.assertEqual(report.exited, {"b"})
        self.assertEqual(report.score_change, 0)

    def test_entry_only(self):
        report = compare("a", {"a": 5}, {"a": 5, "b": 8})
        self.assertEqual((report.before_rank, report.after_rank), (1, 2))
        self.assertEqual((report.before_common_rank, report.after_common_rank), (1, 1))
        self.assertEqual(report.entered, {"b"})
        self.assertIsNone(report.score_change)

    def test_ties_and_negative_scores(self):
        report = compare("a", {"a": -2, "b": -2, "c": 0},
                         {"a": -2, "b": -2, "c": -3}, comparable_score_basis=True)
        self.assertEqual((report.before_rank, report.after_rank), (2, 1))
        self.assertEqual(report.score_change, 0)

    def test_unchanged_rank_does_not_mean_unchanged_score(self):
        report = compare("a", {"a": 5}, {"a": 2}, comparable_score_basis=True)
        self.assertEqual((report.before_rank, report.after_rank, report.score_change),
                         (1, 1, -3))

    def test_missing_subject_is_not_zero(self):
        for before, after in (({}, {"a": 1}), ({"a": 1}, {})):
            with self.assertRaises(ValueError):
                compare("a", before, after)

    def test_invalid_scores_and_basis(self):
        with self.assertRaises(TypeError):
            compare("a", {"a": True}, {"a": 1})
        with self.assertRaises(TypeError):
            compare("a", {"a": 1}, {"a": 1}, comparable_score_basis="yes")
        with self.assertRaises(ValueError):
            compare("a", {"a": 1, " ": 2}, {"a": 1})

    def test_exhaustive_three_subjects_restricted_rosters(self):
        # Possible states per snapshot for two optional peers and focal
        # scores 0..2: 3 * 4^2 = 48, thus 2304 ordered snapshot pairs.
        states = []
        for values in itertools.product(range(3), (None, 0, 1, 2),
                                        (None, 0, 1, 2)):
            states.append({key: value for key, value in zip("abc", values)
                           if value is not None})
        for before, after in itertools.product(states, repeat=2):
            r = compare("a", before, after, comparable_score_basis=True)
            common = before.keys() & after.keys()
            self.assertEqual(r.before_rank, sorted(before.values(), reverse=True).index(before["a"]) + 1)
            self.assertEqual(r.after_rank, sorted(after.values(), reverse=True).index(after["a"]) + 1)
            self.assertEqual(r.before_common_rank, sorted((before[k] for k in common), reverse=True).index(before["a"]) + 1)
            self.assertEqual(r.after_common_rank, sorted((after[k] for k in common), reverse=True).index(after["a"]) + 1)
            self.assertEqual(r.score_change, after["a"] - before["a"])
