import unittest

from burden_terms import Terms, same_known_cash


class BurdenTermsTests(unittest.TestCase):
    def test_same_cash_different_terms(self):
        a, b = Terms(100, 10, True), Terms(10, 10, False)
        self.assertIs(same_known_cash(a, b), True)
        self.assertEqual(a.dimensions(), (10, 90, True))
        self.assertEqual(b.dimensions(), (10, 0, False))

    def test_same_face_different_cash(self):
        a, b = Terms(100, 10, False), Terms(100, 20, False)
        self.assertIs(same_known_cash(a, b), False)
        self.assertEqual((a.conditional_remainder, b.conditional_remainder), (90, 80))

    def test_same_amounts_different_monitoring(self):
        self.assertNotEqual(Terms(10, 10, True).dimensions(), Terms(10, 10, False).dimensions())

    def test_unknown_is_not_zero_or_false(self):
        a = Terms(None, 0, None)
        self.assertEqual(a.dimensions(), (0, None, None))
        self.assertIs(same_known_cash(a, Terms(0, None, False)), None)
        self.assertIs(same_known_cash(Terms(None, None, None), Terms(None, None, None)), None)

    def test_zero_and_full_credit(self):
        self.assertEqual(Terms(0, 0, False).dimensions(), (0, 0, False))
        self.assertEqual(Terms(100, 0, None).conditional_remainder, 100)

    def test_invalid_inputs(self):
        for args in ((5, 6, True), (-1, 0, False), (True, 0, False),
                     (5, 2.0, False), (5, 1, 1), (None, -1, None)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                Terms(*args)

    def test_exhaustive_remainder_order(self):
        for cash in range(6):
            for a in range(cash, 6):
                for b in range(cash, 6):
                    x, y = Terms(a, cash, True), Terms(b, cash, False)
                    self.assertEqual(x.conditional_remainder <= y.conditional_remainder, a <= b)
                    self.assertEqual(x.conditional_remainder + cash, a)
                    self.assertEqual(y.conditional_remainder + cash, b)
