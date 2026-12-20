import unittest
from dataclasses import replace
from itertools import product

from representation_scope import Claim, Receipt, Status, assess


CLAIM = Claim("visitor", "library", "delegate", "book room", "meeting-1")


class RepresentationTests(unittest.TestCase):
    def test_documented_assertion_not_authorization(self):
        self.assertEqual(assess(CLAIM, []), Status.UNKNOWN)
        self.assertEqual(assess(CLAIM, [Receipt(CLAIM, True, False)]), Status.UNKNOWN)
        self.assertEqual(assess(CLAIM, [Receipt(CLAIM, False, False)]), Status.UNKNOWN)

    def test_grant_and_denial(self):
        self.assertEqual(assess(CLAIM, [Receipt(CLAIM, True, True)]), Status.SUPPORTED)
        self.assertEqual(assess(CLAIM, [Receipt(CLAIM, False, True)]), Status.REFUTED)

    def test_each_scope_field_matters(self):
        for field in ("actor", "principal", "role", "act", "occasion"):
            other = replace(CLAIM, **{field: "different"})
            for polarity in (False, True):
                with self.subTest(field=field, polarity=polarity):
                    self.assertEqual(assess(CLAIM, [Receipt(other, polarity, True)]),
                                     Status.UNKNOWN)

    def test_conflict_survives_duplicate_confirmations_and_order(self):
        yes = Receipt(CLAIM, True, True)
        no = Receipt(CLAIM, False, True)
        self.assertEqual(assess(CLAIM, [yes] * 10 + [no]), Status.CONFLICT)
        self.assertEqual(assess(CLAIM, [no] + [yes] * 10), Status.CONFLICT)

    def test_exhaustive_receipt_subsets(self):
        universe = [Receipt(c, p, v) for c, p, v in
                    product((CLAIM, replace(CLAIM, occasion="meeting-2")),
                            (False, True), (False, True))]
        for bits in product((False, True), repeat=len(universe)):
            records = [r for r, use in zip(universe, bits) if use]
            expected = ((Status.CONFLICT if bits[1] else Status.SUPPORTED)
                        if bits[3] else
                        (Status.REFUTED if bits[1] else Status.UNKNOWN))
            self.assertEqual(assess(CLAIM, records), expected)

    def test_invalid_identifiers_and_polarity_rejected(self):
        for field in ("actor", "principal", "role", "act", "occasion"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                replace(CLAIM, **{field: " "})
        for polarity, checked in ((1, True), (False, 1), (None, True)):
            with self.subTest(polarity=polarity, checked=checked), self.assertRaises(ValueError):
                Receipt(CLAIM, polarity, checked)
