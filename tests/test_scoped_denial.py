import unittest
from itertools import product

from scoped_denial import ScopeAssessment, Status

A, P, U = Status.ABSENT, Status.PRESENT, Status.UNKNOWN


class ScopedDenialTests(unittest.TestCase):
    def test_all_nine_combinations(self):
        table = ((A, P, U), (P, P, P), (U, P, U))
        for i, j in product(range(3), repeat=2):
            r, o = (A, P, U)[i], (A, P, U)[j]
            with self.subTest(retained=r, omitted=o):
                record = ScopeAssessment(r, o)
                self.assertIs(record.broad, table[i][j])
                self.assertEqual((record.retained, record.omitted), (r, o))

    def test_same_narrow_absence_all_three_broad_outcomes(self):
        self.assertEqual({ScopeAssessment(A, o).broad for o in Status}, set(Status))

    def test_counterexample_outside_retained_scope_suffices(self):
        for r in Status:
            self.assertIs(ScopeAssessment(r, P).broad, P)

    def test_unknown_never_supplies_absence(self):
        for r in (A, U):
            self.assertIs(ScopeAssessment(r, U).broad, U)
            self.assertIs(ScopeAssessment(U, r).broad, U)

    def test_absence_requires_both(self):
        for r, o in product(Status, repeat=2):
            self.assertEqual(ScopeAssessment(r, o).broad is A, r is A and o is A)

    def test_invalid_or_implicit_status_rejected(self):
        for invalid in (None, False, 0, "established absent", [], object()):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    ScopeAssessment(A, invalid)
                with self.assertRaises(ValueError):
                    ScopeAssessment(invalid, A)
        with self.assertRaises(TypeError):
            ScopeAssessment(A)
