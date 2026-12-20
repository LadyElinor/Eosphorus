import unittest
from dataclasses import replace
from itertools import product

from nonobjection import Kind, Receipt, Scope, ready


SCOPE = Scope("coordinator", "reserve hall", "spring meeting")
GRANT = Receipt(SCOPE, "commission", Kind.GRANT, True)
CLEAR = Receipt(SCOPE, "review office", Kind.NO_OBJECTION, True)
OBJECT = Receipt(SCOPE, "review office", Kind.OBJECTION, True)


class NonObjectionTests(unittest.TestCase):
    def check(self, records, standing=False):
        return ready(SCOPE, "commission", "review office", records,
                     standing_authority=standing)

    def test_same_review_message_different_grant(self):
        self.assertFalse(self.check([CLEAR]))
        self.assertTrue(self.check([GRANT, CLEAR]))

    def test_silence_not_explicit_clearance(self):
        self.assertFalse(self.check([GRANT]))
        self.assertFalse(self.check([], standing=True))

    def test_standing_authority_not_new_grant(self):
        self.assertTrue(self.check([CLEAR], standing=True))

    def test_kind_and_office_do_not_substitute(self):
        self.assertFalse(self.check([replace(CLEAR, office="commission"), GRANT]))
        self.assertFalse(self.check([replace(GRANT, office="review office"), CLEAR]))
        self.assertFalse(self.check([replace(CLEAR, kind=Kind.GRANT), GRANT]))

    def test_exact_scope_and_check(self):
        for record, other in ((GRANT, CLEAR), (CLEAR, GRANT)):
            for field in ("actor", "act", "occasion"):
                self.assertFalse(self.check([other, replace(record, scope=replace(SCOPE, **{field: "other"}))]))
            self.assertFalse(self.check([other, replace(record, checked=False)]))

    def test_exhaustive_truth_table_and_conflict(self):
        for grant, clear, obj, standing in product((False, True), repeat=4):
            records = [r for r, present in zip((GRANT, CLEAR, OBJECT), (grant, clear, obj)) if present]
            self.assertEqual(self.check(records, standing), (grant or standing) and clear and not obj)
        self.assertFalse(self.check([GRANT, CLEAR, CLEAR, OBJECT]))
        self.assertTrue(self.check([GRANT, CLEAR, replace(OBJECT, checked=False)]))
        self.assertTrue(self.check([GRANT, CLEAR, replace(OBJECT, scope=replace(SCOPE, occasion="other"))]))

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            ready(SCOPE, "same", "same", [])
        with self.assertRaises(ValueError):
            ready(SCOPE, "commission", "review office", [], standing_authority=1)
        with self.assertRaises(ValueError):
            Receipt(SCOPE, "review office", Kind.NO_OBJECTION, 1)
        with self.assertRaises(ValueError):
            self.check([None])
