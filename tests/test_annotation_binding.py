import unittest

from annotation_binding import Annotation, RecordKey, bound, select_annotation, unchecked_projection


class AnnotationBindingTests(unittest.TestCase):
    def setUp(self):
        self.key = RecordKey("filing-1", "person-a", "office-a", "clerk", "r1")
        self.good = Annotation(self.key, 1, 3, 5, 10)

    def test_no_matching_annotation_stays_unknown(self):
        self.assertIsNone(select_annotation(self.key, ()))
        other = Annotation(RecordKey("filing-2", "person-a", "office-a", "clerk", "r1"), 1, 3, 5, 10)
        self.assertIsNone(select_annotation(self.key, (other,)))

    def test_exact_unique_and_dated(self):
        self.assertTrue(bound(self.key, self.good))
        self.assertEqual(select_annotation(self.key, (self.good,)), self.good)

    def test_scope_mismatch_same_short_key(self):
        for key in (
            RecordKey("filing-1", "person-b", "office-a", "clerk", "r1"),
            RecordKey("filing-1", "person-a", "office-b", "clerk", "r1"),
            RecordKey("filing-1", "person-a", "office-a", "reviewer", "r1"),
            RecordKey("filing-1", "person-a", "office-a", "clerk", "r2"),
        ):
            bad = Annotation(key, 1, 3, 5, 10)
            self.assertFalse(bound(self.key, bad))
            with self.assertRaises(ValueError):
                select_annotation(self.key, (bad,))

    def test_temporal_boundaries(self):
        for times in ((-1, 3, 5, 10), (4, 3, 5, 10), (1, 3, 3, 10),
                      (1, 3, 5, 4), (True, 3, 5, 10)):
            self.assertFalse(bound(self.key, Annotation(self.key, *times)))
        self.assertTrue(bound(self.key, Annotation(self.key, 1, 1, 5, 5)))

    def test_last_wins_can_bypass_validator(self):
        wrong = Annotation(RecordKey("filing-1", "person-b", "office-a", "clerk", "r1"), 1, 3, 12, 10)
        self.assertFalse(bound(self.key, wrong))
        self.assertEqual(unchecked_projection((self.good, wrong))[self.key.filing], (3, 12))
        self.assertEqual(unchecked_projection((wrong, self.good))[self.key.filing], (3, 5))
        for candidates in ((self.good, wrong), (wrong, self.good), (self.good, self.good)):
            with self.assertRaises(ValueError):
                select_annotation(self.key, candidates)

    def test_missing_key_information(self):
        missing = RecordKey("filing-1", " ", "office-a", "clerk", "r1")
        self.assertFalse(bound(missing, Annotation(missing, 1, 3, 5, 10)))
