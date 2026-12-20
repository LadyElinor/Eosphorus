import itertools
import unittest

from permitted_choice import Verdict as V, Result as R, assess


class PermittedChoiceTests(unittest.TestCase):
    def test_barred_choice(self):
        self.assertIs(assess(V.BARRED, (V.PERMITTED,), True), R.NOT_PERMITTED)

    def test_unknown_choice(self):
        self.assertIs(assess(V.UNRESOLVED, (V.PERMITTED,), True), R.UNRESOLVED)

    def test_distinct_permitted_alternative(self):
        self.assertIs(assess(V.PERMITTED, (V.BARRED, V.PERMITTED), True), R.NON_UNIQUE)

    def test_witness_even_with_incomplete_scope(self):
        self.assertIs(assess(V.PERMITTED, (V.UNRESOLVED, V.PERMITTED), False), R.NON_UNIQUE)

    def test_unknown_alternative_blocks_uniqueness(self):
        self.assertIs(assess(V.PERMITTED, (V.BARRED, V.UNRESOLVED), True), R.UNRESOLVED)

    def test_checked_all_barred(self):
        self.assertIs(assess(V.PERMITTED, (V.BARRED, V.BARRED), True), R.ONLY_IN_SCOPE)

    def test_unchecked_all_barred(self):
        self.assertIs(assess(V.PERMITTED, (V.BARRED,), False), R.UNRESOLVED)

    def test_empty_scope_boundary(self):
        self.assertIs(assess(V.PERMITTED, (), False), R.UNRESOLVED)
        self.assertIs(assess(V.PERMITTED, (), True), R.ONLY_IN_SCOPE)

    def test_order_and_necessary_conditions_exhaustive_small_lists(self):
        for n in range(4):
            for xs in itertools.product(V, repeat=n):
                for checked in (True, False):
                    for chosen in V:
                        result = assess(chosen, xs, checked)
                        self.assertIs(result, assess(chosen, xs[::-1], checked))
                        self.assertEqual(result is R.ONLY_IN_SCOPE,
                                         chosen is V.PERMITTED and checked
                                         and all(x is V.BARRED for x in xs))
                        self.assertEqual(result is R.NON_UNIQUE,
                                         chosen is V.PERMITTED and V.PERMITTED in xs)

    def test_invalid_inputs(self):
        for args in (("permitted", (), True), (V.PERMITTED, ("barred",), True),
                     (V.PERMITTED, [V.BARRED], True), (V.PERMITTED, (), 1)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                assess(*args)
