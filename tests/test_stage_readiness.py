import itertools
import unittest

from stage_readiness import KINDS, Receipt, query, readiness


def front_receipts(front="A", land=True, utility=True, agreements=True,
                   revision="v1", available=2, expires=5):
    return [Receipt(front, revision, kind, available, expires, finding)
            for kind, finding in zip(KINDS, (land, utility, agreements))]


class StageReadinessTests(unittest.TestCase):
    def test_all_54_status_and_roster_combinations(self):
        for statuses in itertools.product((True, False, None), repeat=3):
            for complete in (True, False):
                expected = (False if False in statuses else
                            True if complete and statuses == (True,) * 3 else None)
                self.assertIs(readiness("A", "v1", 3, front_receipts("A", *statuses),
                                        roster_complete=complete), expected)

    def test_equal_aggregate_opposite_gate(self):
        a = front_receipts("A") + front_receipts("B", False)
        b = front_receipts("A", False) + front_receipts("B")
        for dossier in (a, b):
            self.assertEqual(sum(r.finding is True for r in dossier if r.kind == "land"), 1)
        self.assertIs(readiness("A", "v1", 3, a, roster_complete=True), True)
        self.assertIs(readiness("A", "v1", 3, b, roster_complete=True), False)

    def test_bounded_stage_can_precede_other_stage(self):
        receipts = front_receipts("A") + front_receipts("B", False)
        self.assertIs(readiness("A", "v1", 3, receipts, roster_complete=True), True)
        self.assertIs(readiness("B", "v1", 3, receipts, roster_complete=True), False)

    def test_empty_and_partial_are_unknown(self):
        for receipts in ([], front_receipts()[:2]):
            self.assertIsNone(readiness("A", "v1", 3, receipts, roster_complete=True))

    def test_missing_does_not_erase_known_blocker(self):
        self.assertIs(readiness("A", "v1", 3, front_receipts("A", False)[:1],
                                roster_complete=False), False)

    def test_late_and_expired_are_unknown(self):
        for cutoff in (1, 6):
            self.assertIsNone(readiness("A", "v1", cutoff, front_receipts(),
                                        roster_complete=True))

    def test_inclusive_interval_boundaries(self):
        for cutoff in (2, 5):
            self.assertIs(readiness("A", "v1", cutoff, front_receipts(),
                                    roster_complete=True), True)

    def test_wrong_revision_or_front_not_reused(self):
        for receipts in (front_receipts("B"), front_receipts(revision="v2")):
            self.assertIsNone(readiness("A", "v1", 3, receipts, roster_complete=True))

    def test_wrong_kind_not_reused(self):
        self.assertIsNone(query(front_receipts()[0], "A", "v1", "utilities", 3))

    def test_overlapping_assessments_not_silently_resolved(self):
        receipts = front_receipts()
        for duplicate in (receipts[0], Receipt("A", "v1", "land", 3, 5, False)):
            with self.assertRaises(ValueError):
                readiness("A", "v1", 3, receipts + [duplicate], roster_complete=True)

    def test_historical_record_does_not_conflict(self):
        receipts = front_receipts() + front_receipts(available=0, expires=1)
        self.assertIs(readiness("A", "v1", 3, receipts, roster_complete=True), True)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            Receipt("A", "v1", "land", 5, 4, True)
        with self.assertRaises(ValueError):
            Receipt("A", "v1", "land", 1, 2, 1)
        with self.assertRaises(ValueError):
            Receipt("A", "v1", "unknown", 1, 2, True)
        with self.assertRaises(ValueError):
            readiness("A", "v1", 3, [], roster_complete=1)
        with self.assertRaises(ValueError):
            readiness("A", "v1", -1, [], roster_complete=True)
