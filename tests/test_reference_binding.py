import unittest
from itertools import permutations

from reference_binding import (Record, bound_digest, record_digest, status_index, listed_ids,
                               ProceedingKey, TerminationObservation, termination_evidence)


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


    def test_status_selection_not_position(self):
        rows = [("A", "listed"), ("B", "removed"), ("C", "context")]
        self.assertNotEqual(rows[0][0], list(reversed(rows))[0][0])
        for order in permutations(rows):
            self.assertEqual(listed_ids(order), {"A"})
            self.assertEqual(status_index(order), dict(rows))

    def test_absence_not_removal(self):
        self.assertIsNone(status_index([]).get("B"))
        self.assertEqual(status_index([("B", "removed")]).get("B"), "removed")
        self.assertEqual(listed_ids([]), listed_ids([("B", "removed")]))

    def test_status_conflict_or_duplicate_rejected(self):
        for rows in ([("A", "listed"), ("A", "removed")],
                     [("A", "listed"), ("A", "listed")],
                     [("", "listed")], [(" ", "removed")],
                     [("A", "unknown")], [(True, "listed")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                status_index(rows)

    def test_status_change_reopens_selection(self):
        self.assertEqual(listed_ids([("A", "listed")]), {"A"})
        self.assertEqual(listed_ids([("A", "removed")]), set())
        self.assertEqual(status_index([("A", "context")]), {"A": "context"})

class DispositionEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.a = ProceedingKey("board", "office", "17", "access")
        self.b = ProceedingKey("board", "office", "18", "accounts")
        self.report = TerminationObservation(self.a, 4, "report", "report-1")
        self.order = TerminationObservation(self.a, 5, "instrument", "order-1")

    def test_report_is_not_instrument(self):
        self.assertEqual(termination_evidence(self.a, 4, [self.report]),
                         (("report-1",), ()))
        self.assertEqual(termination_evidence(self.a, 5, [self.report, self.order]),
                         (("report-1",), ("order-1",)))

    def test_no_cross_proceeding_transfer(self):
        for key in (self.b, ProceedingKey("board", "office", "17", "accounts"),
                    ProceedingKey("tribunal", "office", "17", "access"),
                    ProceedingKey("board", "other", "17", "access")):
            with self.subTest(key=key):
                self.assertEqual(termination_evidence(key, 5, [self.order]), ((), ()))

    def test_cutoff_and_missing_not_a_disposition(self):
        self.assertEqual(termination_evidence(self.a, 4, [self.order]), ((), ()))
        self.assertEqual(termination_evidence(self.a, 5, []), ((), ()))
        self.assertEqual(termination_evidence(self.a, 5, [self.order]), ((), ("order-1",)))

    def test_repeated_sources_and_order_do_not_create_more_evidence(self):
        rows = [self.report, self.order, self.report]
        for order in permutations(rows):
            self.assertEqual(termination_evidence(self.a, 5, order),
                             (("report-1",), ("order-1",)))

    def test_malformed_metadata_rejected(self):
        with self.assertRaises(ValueError):
            ProceedingKey("board", "office", "", "access")
        for row in (TerminationObservation(self.a, True, "report", "r"),
                    TerminationObservation(self.a, -1, "instrument", "s"),
                    TerminationObservation(self.a, 0, "unknown", "s"),
                    TerminationObservation(self.a, 0, "instrument", " ")):
            with self.subTest(row=row), self.assertRaises(ValueError):
                termination_evidence(self.a, 5, [row])
