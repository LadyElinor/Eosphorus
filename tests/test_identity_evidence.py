import itertools
import unittest

from identity_evidence import Decision, Primary, resolve


class IdentityEvidenceTests(unittest.TestCase):
    def check(self, primary, scope=True, alias=True, fallback=True):
        return resolve(primary, scope_checked=scope, alias_checked=alias,
                       fallback_checked=fallback)

    def test_absent_primary_with_verified_fallback(self):
        self.assertIs(self.check(Primary.MISSING), Decision.FALLBACK)

    def test_conflict_not_absence(self):
        self.assertIs(self.check(Primary.CONFLICT), Decision.CONFLICT)

    def test_unchecked_is_not_missing(self):
        self.assertIs(self.check(Primary.UNCHECKED), Decision.UNRESOLVED)

    def test_missing_fallback(self):
        self.assertIs(self.check(Primary.MISSING, fallback=False),
                      Decision.UNRESOLVED)

    def test_primary_independent_of_fallback(self):
        for fallback in (False, True):
            self.assertIs(self.check(Primary.MATCH, fallback=fallback),
                          Decision.PRIMARY)

    def test_alias_incompatible(self):
        for primary in (Primary.MATCH, Primary.MISSING):
            self.assertIs(self.check(primary, alias=False), Decision.UNRESOLVED)

    def test_scope_mismatch(self):
        for primary in Primary:
            self.assertIs(self.check(primary, scope=False), Decision.UNRESOLVED)

    def test_conflict_survives_alias_or_fallback(self):
        for alias, fallback in itertools.product((False, True), repeat=2):
            self.assertIs(self.check(Primary.CONFLICT, alias=alias,
                                     fallback=fallback), Decision.CONFLICT)

    def test_invalid_input(self):
        for primary, scope, alias, fallback in (
            (None, True, True, True), ("MISSING", True, True, True),
            (Primary.MATCH, 1, True, True), (Primary.MATCH, True, "yes", True),
            (Primary.MATCH, True, True, None)):
            with self.subTest(primary=primary, scope=scope, alias=alias,
                              fallback=fallback), self.assertRaises(ValueError):
                self.check(primary, scope, alias, fallback)

    def test_exhaustive_admission_boundary(self):
        for primary, scope, alias, fallback in itertools.product(
                Primary, (False, True), (False, True), (False, True)):
            result = self.check(primary, scope, alias, fallback)
            admitted = result in (Decision.PRIMARY, Decision.FALLBACK)
            self.assertEqual(admitted, scope and alias and (
                primary is Primary.MATCH or
                (primary is Primary.MISSING and fallback)))
