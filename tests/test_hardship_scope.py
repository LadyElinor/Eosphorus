import itertools
import unittest

from hardship_scope import Case, Status as S, assess, summarize


class HardshipScopeTests(unittest.TestCase):
    def test_same_loss_different_reserve(self):
        self.assertIs(assess(Case(6, 5, 2)), S.NEW_SHORTFALL)
        self.assertIs(assess(Case(10, 5, 2)), S.RETAINED)

    def test_same_total_loss_same_balances_different_crossings(self):
        first = summarize((Case(6, 5, 2), Case(10, 5, 0)))
        second = summarize((Case(6, 5, 0), Case(10, 5, 2)))
        self.assertEqual(first.total_loss, second.total_loss)
        self.assertEqual((first.new_shortfalls, second.new_shortfalls), (1, 0))

    def test_exact_floor_retained(self):
        self.assertIs(assess(Case(6, 5, 1)), S.RETAINED)

    def test_already_below_not_new(self):
        self.assertIs(assess(Case(4, 5, 1)), S.PREEXISTING_SHORTFALL)

    def test_zero_loss_and_zero_floor(self):
        self.assertIs(assess(Case(5, 5, 0)), S.RETAINED)
        self.assertIs(assess(Case(3, 0, 3)), S.RETAINED)

    def test_missing_is_not_retained(self):
        r = summarize((Case(None, 5, 2), Case(6, None, 2), Case(6, 5, 2)))
        self.assertEqual((r.total_loss, r.new_shortfalls, r.unresolved), (6, 1, 2))
        self.assertEqual(r.possible_new_shortfalls, (1, 3))

    def test_empty_scope_is_not_complete_population(self):
        r = summarize(())
        self.assertEqual((r.total_loss, r.possible_new_shortfalls), (0, (0, 0)))

    def test_status_partition(self):
        r = summarize((Case(9, 5, 2), Case(4, 5, 0), Case(6, 5, 2), Case(None, None, 1)))
        self.assertEqual((r.retained, r.preexisting_shortfalls, r.new_shortfalls, r.unresolved),
                         (1, 1, 1, 1))

    def test_boundary_equivalence_exhaustive(self):
        for b, f, loss in itertools.product(range(9), repeat=3):
            if loss <= b:
                self.assertEqual(assess(Case(b, f, loss)) is S.NEW_SHORTFALL,
                                 f <= b and b < f + loss)

    def test_invalid_inputs(self):
        for c in (Case(2, 1, 3), Case(-1, 2, 0), Case(1, -1, 0),
                  Case(1, 0, -1), Case(True, 0, 0), Case(1, 0, None),
                  Case(1, 0, True), "case"):
            with self.subTest(c=c), self.assertRaises(ValueError):
                assess(c)
        with self.assertRaises(ValueError):
            summarize([Case(1, 0, 0)])
