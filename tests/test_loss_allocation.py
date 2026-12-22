import itertools
import unittest

from loss_allocation import Action, reversal

SAFE = Action(8, 8, 0, 0, 0)
UNINSURED = Action(20, -10, 0, 0, 0)
GUARANTEED = Action(20, -10, 0, 10, 0)


class LossAllocationTests(unittest.TestCase):
    def test_guarantee_reverses_preference(self):
        self.assertEqual((SAFE.base_score(), UNINSURED.base_score()), (16, 10))
        self.assertEqual(GUARANTEED.supported_score(), 20)
        self.assertIs(reversal(SAFE, GUARANTEED, comparable_basis=True), True)
        self.assertIs(reversal(SAFE, UNINSURED, comparable_basis=True), False)

    def test_good_receipt_not_incentive_evidence(self):
        self.assertEqual(UNINSURED.good_receipt(), GUARANTEED.good_receipt())
        self.assertNotEqual(reversal(SAFE, UNINSURED, comparable_basis=True),
                            reversal(SAFE, GUARANTEED, comparable_basis=True))

    def test_premium_offsets_transfer(self):
        priced = Action(20, -10, 0, 10, 5)
        self.assertEqual(priced.net_transfer_score(), 0)
        self.assertEqual(priced.base_score(), priced.supported_score())
        self.assertIs(reversal(SAFE, priced, comparable_basis=True), False)

    def test_common_fee_does_not_change_order(self):
        for k in range(11):
            safe = Action(8, 8, 0, 0, k)
            risky = Action(20, -10, 0, 10, k)
            self.assertIs(reversal(safe, risky, comparable_basis=True), True)

    def test_tie_is_not_strict_reversal(self):
        tie = Action(20, -10, 0, 10, 2)
        self.assertEqual(tie.supported_score(), SAFE.supported_score())
        self.assertIs(reversal(SAFE, tie, comparable_basis=True), False)

    def test_no_base_preference_not_reversal(self):
        self.assertIs(reversal(SAFE, Action(20, 0, 0, 10, 0),
                                comparable_basis=True), False)

    def test_transfer_can_be_negative(self):
        self.assertEqual(Action(1, -1, 0, 0, 2).net_transfer_score(), -4)

    def test_exhaustive_threshold(self):
        # Fixed independently of the examples: all 108 actions paired
        # with one another, including negative, zero and positive payoffs.
        actions = [Action(*a) for a in itertools.product((-1, 0, 1),
                   (-1, 0, 1), (0, 1), (0, 1), (0, 1, 2))]
        self.assertEqual(len(actions), 108)
        for safe, risky in itertools.product(actions, repeat=2):
            gap = safe.base_score() - risky.base_score()
            wedge = risky.net_transfer_score() - safe.net_transfer_score()
            self.assertEqual(reversal(safe, risky, comparable_basis=True),
                             0 < gap < wedge)

    def test_unknown_and_failed_comparability(self):
        for finding in (False, None):
            self.assertIsNone(reversal(SAFE, GUARANTEED, comparable_basis=finding))

    def test_invalid_amount_and_comparability(self):
        for vals in ((True, 0, 0, 0, 0), (0, 0, -1, 0, 0),
                     (0, 0, 0, 0, -1), (0, 0, 0, 1.0, 0)):
            with self.assertRaises(ValueError):
                Action(*vals)
        with self.assertRaises(ValueError):
            reversal(SAFE, GUARANTEED, comparable_basis=1)
        with self.assertRaises(ValueError):
            reversal(SAFE, None, comparable_basis=True)
