import unittest
from dataclasses import replace
from itertools import product

from question_agreement import Assignment, Reading, Label, Status, compare


EARLY = Assignment("q1", "reviewer office", "decide", "appeal", "day 10", "p1", "r1")
LATE = replace(EARLY, question_revision="q2", cutoff="day 20")
A = Reading(EARLY, "A", Label.EXCLUDED)
B = Reading(EARLY, "B", Label.EXCLUDED)


class QuestionAgreementTests(unittest.TestCase):
    def test_old_agreement_not_new_agreement(self):
        old = compare([EARLY], "A", "B", [A, B])
        new = compare([LATE], "A", "B", [A, B])
        self.assertEqual((old.agreements, old.missing_pairs), (1, 0))
        self.assertEqual((new.agreements, new.disagreements, new.missing_pairs,
                          new.outside_rows, new.total), (0, 0, 1, 2, 1))

    def test_every_scope_field_matters(self):
        for field in Assignment.__dataclass_fields__:
            other = replace(EARLY, **{field: "other"})
            with self.subTest(field=field):
                result = compare([EARLY], "A", "B", [A, replace(B, assignment=other)])
                self.assertEqual(result.outcomes, ((EARLY, Status.MISSING),))

    def test_revised_pairs_may_agree_or_disagree(self):
        a = replace(A, assignment=LATE, label=Label.SUPPORTED)
        b = replace(B, assignment=LATE, label=Label.SUPPORTED)
        self.assertEqual(compare([LATE], "A", "B", [A, B, a, b]).agreements, 1)
        self.assertEqual(compare([LATE], "A", "B", [A, B, a, replace(b, label=Label.UNRESOLVED)]).disagreements, 1)

    def test_agreement_on_uncertainty_is_not_missing(self):
        for label in (Label.UNRESOLVED, Label.CONFLICT):
            rows = [replace(r, label=label) for r in (A, B)]
            self.assertEqual(compare([EARLY], "A", "B", rows).agreements, 1)
            self.assertEqual(compare([EARLY], "A", "B", rows[:1]).missing_pairs, 1)

    def test_all_label_pairs_and_absences(self):
        for l, r in product([None, *Label], repeat=2):
            rows = [replace(row, label=label) for row, label in ((A, l), (B, r)) if label is not None]
            result = compare([EARLY], "A", "B", rows)
            target = Status.MISSING if l is None or r is None else Status.AGREE if l == r else Status.DISAGREE
            self.assertEqual(result.outcomes, ((EARLY, target),))
            self.assertEqual(result.total, result.agreements + result.disagreements + result.missing_pairs)

    def test_roster_and_outside_readers(self):
        result = compare([EARLY, LATE], "A", "B", [B, A, replace(B, reader="C")])
        self.assertEqual(result.outcomes, ((EARLY, Status.AGREE), (LATE, Status.MISSING)))
        self.assertEqual((result.total, result.outside_rows), (2, 1))

    def test_invalid_or_duplicate_target_rejected(self):
        for roster, left, right, rows in (
            ([], "A", "B", []), ([EARLY, EARLY], "A", "B", []),
            ([EARLY], "A", "A", [A]), ([EARLY], "A", "B", [A, A]),
            ([EARLY], "A", "B", [A, replace(A, label=Label.CONFLICT)]),
            ([EARLY], "A", "B", [None]),
        ):
            with self.subTest(roster=roster, left=left, right=right, rows=rows):
                with self.assertRaises(ValueError):
                    compare(roster, left, right, rows)
        with self.assertRaises(ValueError):
            replace(EARLY, cutoff=" ")
        with self.assertRaises(ValueError):
            replace(A, label="excluded")
