import itertools
import unittest

from lead_disposition import Lead, Receipt, Status, Verdict, assess, assess_roster


class LeadDispositionTests(unittest.TestCase):
    def setUp(self):
        self.a = Lead("case", "first", "v1")
        self.b = Lead("case", "second", "v1")

    def test_same_case_not_same_question(self):
        receipts = [Receipt(self.a, Verdict.SUPPORTED, True)]
        self.assertEqual(assess_roster([self.a, self.b], receipts),
                         {self.a: Status.SUPPORTED, self.b: Status.UNASSESSED})

    def test_revision_and_case_matter(self):
        receipts = [Receipt(Lead("case", "first", "v0"), Verdict.SUPPORTED, True),
                    Receipt(Lead("other", "first", "v1"), Verdict.EXCLUDED, True)]
        self.assertIs(assess(self.a, receipts), Status.UNASSESSED)

    def test_unchecked_is_not_open(self):
        self.assertIs(assess(self.a, [Receipt(self.a, Verdict.OPEN, False)]),
                      Status.UNASSESSED)
        self.assertIs(assess(self.a, [Receipt(self.a, Verdict.OPEN, True)]), Status.OPEN)

    def test_mixed_current_labels_are_conflict(self):
        receipts = [Receipt(self.a, v, True) for v in (Verdict.EXCLUDED, Verdict.SUPPORTED)]
        self.assertIs(assess(self.a, receipts), Status.CONFLICT)
        self.assertIs(assess(self.a, receipts[:1]), Status.EXCLUDED)

    def test_shared_finding_needs_two_bindings(self):
        receipts = [Receipt(key, Verdict.SUPPORTED, True) for key in (self.a, self.b)]
        self.assertEqual(set(assess_roster([self.a, self.b], iter(receipts)).values()),
                         {Status.SUPPORTED})

    def test_duplicates_and_empty(self):
        r = Receipt(self.a, Verdict.CONTESTED, True)
        self.assertIs(assess(self.a, [r, r]), Status.CONTESTED)
        self.assertEqual(assess_roster([], [r]), {})

    def test_invalid_keys_and_receipts(self):
        with self.assertRaises(ValueError):
            Lead("case", " ", "v1")
        with self.assertRaises(TypeError):
            Receipt(self.a, Verdict.SUPPORTED, 1)

    def test_all_checked_verdict_subsets_and_distractors(self):
        verdicts = tuple(Verdict)
        for flags in itertools.product((False, True), repeat=len(verdicts)):
            selected = [v for v, flag in zip(verdicts, flags) if flag]
            receipts = [Receipt(self.a, v, flag) for v, flag in zip(verdicts, flags)]
            receipts += [Receipt(self.b, Verdict.EXCLUDED, True)]
            expected = (Status.UNASSESSED if not selected else
                        Status.CONFLICT if len(selected) > 1 else Status(selected[0].value))
            self.assertIs(assess(self.a, receipts), expected)
            self.assertIs(assess(self.a, reversed(receipts)), expected)
