import unittest
from itertools import product

from notice_coverage import Requirement, Receipt, matches, uncovered, office_summary, strictly_prior

SAFETY = Requirement(1, (10, 11), 0, 4)
TREASURY = Requirement(1, (20,), 0, 4)
DUTIES = (SAFETY, TREASURY)


class NoticeCoverageTests(unittest.TestCase):
    def test_identical_summaries_different_duties(self):
        complete = (Receipt(1, 10, 2, True), Receipt(1, 20, 2, True))
        displaced = (Receipt(1, 10, 2, True), Receipt(1, 11, 2, True))
        self.assertEqual(office_summary(complete), office_summary(displaced))
        self.assertEqual(uncovered(DUTIES, complete), ())
        self.assertEqual(uncovered(DUTIES, displaced), (TREASURY,))

    def test_all_scope_dimensions(self):
        q = Requirement(1, (10, 11), 2, 4)
        for p, d, t, v in product((0, 1, 2), (10, 11, 20), range(6), (False, True)):
            expected = (p == 1 and d in (10, 11) and t in (2, 3, 4) and v)
            self.assertEqual(matches(q, Receipt(p, d, t, v)), expected)

    def test_alternate_at_deadline(self):
        self.assertEqual(uncovered(DUTIES, (Receipt(1, 11, 4, True),
                                            Receipt(1, 20, 4, True))), ())

    def test_missing_record_does_not_imply_no_delivery(self):
        self.assertEqual(uncovered(DUTIES, ()), DUTIES)
        self.assertEqual(uncovered((), ()), ())
        self.assertEqual(uncovered(DUTIES, (Receipt(1, 20, 2, False),)), DUTIES)

    def test_append_never_increases_missing_requirements(self):
        pool = [Receipt(p, d, t, True) for p, d, t in
                product((1, 2), (10, 11, 20), (0, 4, 5))]
        for a, b in product(pool, repeat=2):
            self.assertTrue(set(uncovered(DUTIES, (a, b))) <=
                            set(uncovered(DUTIES, (a,))))

    def test_same_tick_not_evidence_of_prior_notice(self):
        receipt = Receipt(1, 20, 4, True)
        self.assertTrue(matches(TREASURY, receipt))
        self.assertFalse(strictly_prior(TREASURY, receipt, 4))
        self.assertTrue(strictly_prior(TREASURY, receipt, 5))
        disputed = Receipt(1, 20, 4, False)
        self.assertFalse(strictly_prior(TREASURY, disputed, 5))

    def test_invalid_input(self):
        for recipients, start, end in (((), 0, 4), ((10,), 4, 0), ((True,), 0, 4)):
            with self.assertRaises(ValueError):
                Requirement(1, recipients, start, end)
        with self.assertRaises(ValueError):
            Receipt(1, 10, 2, 1)
