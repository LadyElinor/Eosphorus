import unittest

from reference_binding import Record, bound_digest, record_digest


class ReferenceBindingTests(unittest.TestCase):
    def setUp(self):
        self.record = Record("case", "decision recorded", ("source",))

    def test_same_record_different_referent(self):
        other = Record("case", "decision recorded", ("source",))
        self.assertEqual(record_digest(self.record), record_digest(other))
        self.assertNotEqual(bound_digest(self.record, [("source", "approved")]),
                            bound_digest(other, [("source", "rejected")]))

    def test_missing_source(self):
        with self.assertRaises(ValueError):
            bound_digest(self.record, [])

    def test_duplicates_even_if_equal(self):
        with self.assertRaises(ValueError):
            bound_digest(self.record, [("source", "a"), ("source", "a")])

    def test_duplicate_or_blank_references(self):
        for refs in (("source", "source"), ("",)):
            with self.subTest(refs=refs), self.assertRaises(ValueError):
                bound_digest(Record("case", "claim", refs), [("source", "a"), ("", "b")])

    def test_irrelevant_body_and_input_order(self):
        a = bound_digest(self.record, [("source", "a"), ("unused", "b")])
        b = bound_digest(self.record, [("unused", "c"), ("source", "a")])
        self.assertEqual(a, b)

    def test_claim_is_bound(self):
        self.assertNotEqual(bound_digest(self.record, [("source", "a")]),
                            bound_digest(Record("case", "other", ("source",)), [("source", "a")]))
