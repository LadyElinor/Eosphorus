import itertools
import unittest

from shared_obligation import Row, Totals, summarize


def row(person, key, amount, scope="common units, face amount at cutoff 1"):
    return Row(person, key, amount, scope)


class SharedObligationTests(unittest.TestCase):
    def test_same_marginals_different_debt(self):
        shared = [row("A", "1", 60), row("B", "1", 60)]
        separate = [row("A", "1", 60), row("B", "2", 60)]
        self.assertEqual(summarize(shared, identities_checked=True), Totals(120, 60))
        self.assertEqual(summarize(separate, identities_checked=True), Totals(120, 120))

    def test_new_obligor_not_new_debt(self):
        rows = [row("A", "1", 60), row("B", "2", 30)]
        self.assertEqual(summarize(rows + [row("C", "1", 60)], identities_checked=True),
                         Totals(150, 90))

    def test_conflict_is_not_summed_or_guessed(self):
        with self.assertRaises(ValueError):
            summarize([row("A", "1", 60), row("B", "1", 61)], identities_checked=True)

    def test_unchecked_and_unknown(self):
        self.assertEqual(summarize([row("A", "1", 20)], identities_checked=False),
                         Totals(20, None))
        self.assertEqual(summarize([row("A", None, 20)], identities_checked=True),
                         Totals(20, None))
        self.assertEqual(summarize([row("A", "1", None)], identities_checked=True),
                         Totals(None, None))
        self.assertEqual(summarize([row("A", "1", None), row("B", "1", 20)],
                                   identities_checked=True), Totals(None, None))

    def test_scope_and_inputs(self):
        with self.assertRaises(ValueError):
            summarize([row("A", "1", 60), row("B", "2", 60, "other cutoff")],
                      identities_checked=True)
        for value in [-1, True, 1.5]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                row("A", "1", value)
        with self.assertRaises(ValueError):
            row("A", "", 1)
        with self.assertRaises(ValueError):
            summarize([], identities_checked=1)

    def test_empty_and_zero(self):
        self.assertEqual(summarize([], identities_checked=True), Totals(0, 0))
        self.assertEqual(summarize([row("A", "1", 0), row("B", "1", 0)],
                                   identities_checked=True), Totals(0, 0))

    def test_exhaustive_two_row_checked(self):
        for i, j, a, b in itertools.product(range(2), range(2), range(6), range(6)):
            rows = [row("A", str(i), a), row("B", str(j), b)]
            if i == j and a != b:
                with self.assertRaises(ValueError):
                    summarize(rows, identities_checked=True)
            else:
                expected = Totals(a + b, a if i == j else a + b)
                self.assertEqual(summarize(rows, identities_checked=True), expected)
                self.assertEqual(summarize(rows[::-1], identities_checked=True), expected)
