import unittest

from public_criterion import (
    CandidateReceipt,
    find_score_ambiguities,
    score_is_determined_by_public_view,
)


class PublicCriterionTests(unittest.TestCase):
    def test_same_public_facts_and_same_score_are_determined(self):
        candidates = (
            CandidateReceipt("first", ("sum=90", "reserve=10"), True),
            CandidateReceipt("copy", ("sum=90", "reserve=10"), True),
        )
        self.assertTrue(score_is_determined_by_public_view(candidates))

    def test_opposite_scores_under_same_public_facts_are_ambiguous(self):
        candidates = (
            CandidateReceipt("40/35/15", ("sum=90", "reserve=10"), True),
            CandidateReceipt("39/36/15", ("sum=90", "reserve=10"), False),
        )
        ambiguity = find_score_ambiguities(candidates)
        self.assertEqual(len(ambiguity), 1)
        self.assertEqual(ambiguity[0].passing_labels, ("40/35/15",))
        self.assertEqual(ambiguity[0].failing_labels, ("39/36/15",))

    def test_distinct_public_facts_may_have_distinct_scores(self):
        candidates = (
            CandidateReceipt("within pool", ("sum=90",), True),
            CandidateReceipt("over pool", ("sum=91",), False),
        )
        self.assertTrue(score_is_determined_by_public_view(candidates))

    def test_empty_bounded_sample_has_no_observed_conflict(self):
        self.assertTrue(score_is_determined_by_public_view(()))

    def test_blank_label_is_rejected(self):
        with self.assertRaises(ValueError):
            CandidateReceipt("  ", ("sum=90",), True)

    def test_input_is_not_mutated(self):
        candidates = [
            CandidateReceipt("pass", ("public",), True),
            CandidateReceipt("fail", ("public",), False),
        ]
        before = list(candidates)
        find_score_ambiguities(candidates)
        self.assertEqual(candidates, before)


if __name__ == "__main__":
    unittest.main()
