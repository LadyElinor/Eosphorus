import itertools
import unittest

from later_trigger import maturity


class LaterTriggerTests(unittest.TestCase):
    def test_identical_first_date_different_outcomes(self):
        self.assertTrue(maturity(0, 5, 30, 40))
        self.assertFalse(maturity(0, 20, 30, 40))
        self.assertIsNone(maturity(0, None, 30, 40))

    def test_known_anchor_rules_out_early_maturity(self):
        self.assertFalse(maturity(5, None, 30, 34))
        self.assertFalse(maturity(None, 5, 30, 34))
        self.assertIsNone(maturity(5, None, 30, 35))

    def test_origin_and_missing(self):
        self.assertFalse(maturity(None, None, 30, 29))
        self.assertIsNone(maturity(None, None, 30, 30))
        self.assertIsNone(maturity(None, None, 0, 0))

    def test_exact_threshold_and_zero_duration(self):
        self.assertFalse(maturity(2, 5, 10, 14))
        self.assertTrue(maturity(2, 5, 10, 15))
        self.assertFalse(maturity(2, 5, 0, 4))
        self.assertTrue(maturity(2, 5, 0, 5))

    def test_exact_exhaustive(self):
        for a, b, d, t in itertools.product(range(4), repeat=4):
            self.assertIs(maturity(a, b, d, t), max(a, b) + d <= t)

    def test_partial_soundness_and_completions(self):
        # One possible missing date is cutoff+1. No upper bound on it
        # is supplied by the model.
        for a, b, d, t in itertools.product(
            [None, 0, 1, 2], [None, 0, 1, 2], range(3), range(5)
        ):
            candidates_a = range(t + 2) if a is None else [a]
            candidates_b = range(t + 2) if b is None else [b]
            results = {
                max(x, y) + d <= t
                for x, y in itertools.product(candidates_a, candidates_b)
            }
            result = maturity(a, b, d, t)
            self.assertEqual(results, {False, True} if result is None else {result})
            self.assertIs(result, maturity(b, a, d, t))

    def test_invalid_inputs(self):
        for value in [True, -1, 1.5, "1"]:
            for position in range(4):
                args = [0, 0, 30, 40]
                args[position] = value
                with self.assertRaises(ValueError):
                    maturity(*args)
        for args in [(0, 0, None, 40), (0, 0, 30, None)]:
            with self.assertRaises(ValueError):
                maturity(*args)


if __name__ == "__main__":
    unittest.main()
