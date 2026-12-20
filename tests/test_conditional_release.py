import itertools
import unittest

from conditional_release import Case, Status as S, assess


class ConditionalReleaseTests(unittest.TestCase):
    def test_full_payment(self):
        self.assertIs(assess(Case(100, 100, None, False, None, None)).status, S.PAID)

    def test_zero_stipulated_amount(self):
        self.assertIs(assess(Case(0, 0, None, None, None, None)).status, S.PAID)

    def test_release_does_not_create_receipt(self):
        r = assess(Case(100, 60, True, True, True, True))
        self.assertEqual((r.status, r.credited, r.unreceived_against_original_amount),
                         (S.RELEASE_RECOGNIZED, 60, 40))

    def test_exhaustion_not_release(self):
        self.assertIs(assess(Case(100, 60, True, True, None, None)).status,
                      S.UNRESOLVED)

    def test_request_not_release(self):
        self.assertIs(assess(Case(100, 60, True, True, True, False)).status,
                      S.GATE_NOT_MET)

    def test_each_gate_necessary(self):
        for i in range(4):
            gates = [True] * 4
            gates[i] = False
            self.assertIs(assess(Case(100, 60, *gates)).status, S.GATE_NOT_MET)
            gates[i] = None
            self.assertIs(assess(Case(100, 60, *gates)).status, S.UNRESOLVED)

    def test_same_cash_different_recognition(self):
        a = assess(Case(100, 60, True, True, True, True))
        b = assess(Case(100, 60, True, True, True, None))
        self.assertEqual(a.credited, b.credited)
        self.assertEqual(a.unreceived_against_original_amount,
                         b.unreceived_against_original_amount)
        self.assertNotEqual(a.status, b.status)

    def test_all_small_inputs(self):
        for due in range(6):
            for credited in range(due + 1):
                for gates in itertools.product((True, False, None), repeat=4):
                    r = assess(Case(due, credited, *gates))
                    self.assertEqual(r.credited + r.unreceived_against_original_amount, due)
                    expected = (S.PAID if credited == due else
                                S.RELEASE_RECOGNIZED if gates == (True,) * 4 else
                                S.GATE_NOT_MET if False in gates else S.UNRESOLVED)
                    self.assertIs(r.status, expected)

    def test_invalid_inputs(self):
        for case in (Case(1, 2, True, True, True, True),
                     Case(-1, 0, True, True, True, True),
                     Case(1, -1, True, True, True, True),
                     Case(True, 1, True, True, True, True),
                     Case(1, 0, 1, True, True, True),
                     Case(1, 0, True, True, True, "yes"), "case"):
            with self.subTest(case=case), self.assertRaises(ValueError):
                assess(case)
