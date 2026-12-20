import itertools
import unittest

from label_counts import Counts, Resolution, count_labels


class LabelCountsTests(unittest.TestCase):
    def test_same_label_different_entities(self):
        rows = [("1", "A"), ("2", "A")]
        one = count_labels(rows, [Resolution("1", "x", True),
                                 Resolution("2", "x", True)], canonical_ids_checked=True)
        two = count_labels(rows, [Resolution("1", "x", True),
                                 Resolution("2", "y", True)], canonical_ids_checked=True)
        self.assertEqual(one, Counts(2, 1, 1))
        self.assertEqual(two, Counts(2, 1, 2))

    def test_different_labels_same_entity(self):
        rows = [("1", "A"), ("2", "B")]
        self.assertEqual(count_labels(rows, [Resolution("1", "x", True),
                                           Resolution("2", "x", True)],
                                      canonical_ids_checked=True), Counts(2, 2, 1))

    def test_equal_counts_can_hide_wrong_groups(self):
        rows = [("1", "A"), ("2", "A"), ("3", "B")]
        resolutions = [Resolution("1", "x", True), Resolution("2", "y", True),
                       Resolution("3", "y", True)]
        self.assertEqual(count_labels(rows, resolutions, canonical_ids_checked=True),
                         Counts(3, 2, 2))
        # Counts agree, but the same-label pair is not a same-entity pair.
        self.assertNotEqual(resolutions[0].entity_id, resolutions[1].entity_id)
        self.assertEqual(resolutions[1].entity_id, resolutions[2].entity_id)

    def test_partial_unverified_or_noncanonical(self):
        rows = [("1", "A"), ("2", "A")]
        verified = [Resolution("1", "x", True), Resolution("2", "y", True)]
        for resolutions, canonical in ((verified, False), (verified[:1], True),
                                       ([verified[0], Resolution("2", "y", False)], True),
                                       ([], True)):
            self.assertEqual(count_labels(rows, resolutions, canonical_ids_checked=canonical),
                             Counts(2, 1, None))

    def test_empty_scope(self):
        self.assertEqual(count_labels([]), Counts(0, 0, 0))

    def test_literal_labels_no_normalization(self):
        self.assertEqual(count_labels([("1", "A"), ("2", "a"), ("3", "A ")]),
                         Counts(3, 3, None))

    def test_invalid_rows(self):
        for rows in ([("1", "A"), ("1", "B")], [("", "A")], [(" 1", "A")],
                     [("1", "")], [("1", " ")], [("1", 1)]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                count_labels(rows)

    def test_invalid_resolutions(self):
        rows = [("1", "A")]
        for records in ([Resolution("2", "x", True)],
                        [Resolution("1", "x", True), Resolution("1", "x", True)],
                        [Resolution("1", "", True)], [Resolution("1", "x", 1)]):
            with self.subTest(records=records), self.assertRaises(ValueError):
                count_labels(rows, records)
        with self.assertRaises(ValueError):
            count_labels(rows, canonical_ids_checked=1)

    def test_exhaustive_three_row_counts(self):
        for labels in itertools.product("AB", repeat=3):
            for ids in itertools.product("xy", repeat=3):
                rows = list(zip("123", labels))
                resolved = [Resolution(k, i, True) for k, i in zip("123", ids)]
                self.assertEqual(count_labels(rows, resolved, canonical_ids_checked=True),
                                 Counts(3, len(set(labels)), len(set(ids))))
