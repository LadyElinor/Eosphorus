import unittest
from phase_receipts import assess


class PhaseReceiptsTests(unittest.TestCase):
    def test_shadowing(self):
        pre = {"rules": "old"}
        post = {"rules": "new"}
        obs = {"rules": "new"}
        merged = {**pre, **post}
        self.assertEqual(merged, obs)
        result = assess(pre, post, obs)
        self.assertFalse(result.complete_match)
        self.assertEqual(result.conflicts, {"rules"})
        self.assertEqual(result.mismatches, {"rules"})

    def test_same_identity_same_digest(self):
        self.assertTrue(assess({"r": "a"}, {"r": "a"}, {"r": "a"}).complete_match)

    def test_distinct_phase_identities(self):
        self.assertTrue(assess({"r@1": "a"}, {"r@2": "b"},
                               {"r@1": "a", "r@2": "b"}).complete_match)

    def test_missing_before(self):
        r = assess({"r": "a"}, {"result": "b"}, {"result": "b"})
        self.assertEqual(r.missing, {"r"})
        self.assertFalse(r.complete_match)

    def test_missing_after(self):
        r = assess({"r": "a"}, {"result": "b"}, {"r": "a"})
        self.assertEqual(r.missing, {"result"})
        self.assertFalse(r.complete_match)

    def test_conflict_without_observation(self):
        r = assess({"r": "a"}, {"r": "b"}, {})
        self.assertEqual(r.conflicts, {"r"})
        self.assertEqual(r.missing, {"r"})
        self.assertFalse(r.complete_match)

    def test_no_declarations(self):
        self.assertFalse(assess({}, {}, {"r": "a"}).complete_match)

    def test_extra_observation_does_not_expand_declared_scope(self):
        r = assess({"r": "a"}, {}, {"r": "a", "extra": "b"})
        self.assertEqual(r.declared, {"r"})
        self.assertTrue(r.complete_match)

    def test_blank_rejected(self):
        for args in (({"": "a"}, {}, {}), ({}, {"r": " "}, {}),
                     ({}, {}, {"r": ""})):
            with self.subTest(args=args), self.assertRaises(ValueError):
                assess(*args)
