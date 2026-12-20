import itertools
import unittest

from review_capacity import ReviewWindow, assess


def brute(window):
    c1, c2 = window.capacities
    d1, d2 = window.demands
    e = window.eligible
    for x11, x12 in itertools.product(range(c1 + 1), repeat=2):
        x21, x22 = d1 - x11, d2 - x12
        if x21 < 0 or x22 < 0:
            continue
        if x11 + x12 <= c1 and x21 + x22 <= c2 and all(
            amount == 0 or permitted
            for amount, permitted in zip((x11, x12, x21, x22), (*e[0], *e[1]))
        ):
            return True
    return False


class ReviewCapacityTests(unittest.TestCase):
    def test_each_possible_not_together(self):
        a = assess(ReviewWindow((1, 1), (1, 1), ((True, True), (False, False))))
        self.assertEqual(a.individually_feasible, (True, True))
        self.assertFalse(a.joint_feasible)

    def test_equal_budget_new_eligibility(self):
        self.assertTrue(assess(ReviewWindow((1, 1), (1, 1),
                                            ((True, False), (False, True)))).joint_feasible)

    def test_empty_need(self):
        self.assertTrue(assess(ReviewWindow((0, 0), (0, 0),
                                            ((False, False), (False, False)))).joint_feasible)

    def test_ineligible_budget_not_usable(self):
        a = assess(ReviewWindow((0, 10), (1, 0), ((True, False), (False, False))))
        self.assertEqual(a.individually_feasible, (False, True))
        self.assertFalse(a.joint_feasible)

    def test_shared_and_exclusive_capacity(self):
        self.assertTrue(assess(ReviewWindow((2, 3), (1, 4),
                                            ((True, True), (False, True)))).joint_feasible)

    def test_reject_unknown_eligibility(self):
        with self.assertRaises(ValueError):
            assess(ReviewWindow((1, 1), (1, 1), ((True, None), (True, False))))

    def test_reject_invalid_units(self):
        for invalid in (-1, 0.5, True):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                assess(ReviewWindow((invalid, 1), (1, 1), ((True, True), (True, True))))

    def test_reject_shape(self):
        with self.assertRaises(ValueError):
            assess(ReviewWindow((1,), (1, 1), ((True, True), (True, True))))

    def test_exhaustive_against_allocation(self):
        for c1, c2, d1, d2 in itertools.product(range(4), repeat=4):
            for a, b, c, d in itertools.product((False, True), repeat=4):
                window = ReviewWindow((c1, c2), (d1, d2), ((a, b), (c, d)))
                self.assertEqual(assess(window).joint_feasible, brute(window), window)


if __name__ == "__main__":
    unittest.main()
