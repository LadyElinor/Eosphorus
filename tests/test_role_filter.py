import itertools
import unittest

from role_filter import RoleObservation, display_category, recorded_people


class RoleFilterTests(unittest.TestCase):
    def test_supplementary_role_not_release_role(self):
        rows = [RoleObservation("a", "staff", "supplement")]
        self.assertEqual(display_category(rows, "a"), "staff")
        self.assertEqual(recorded_people(rows, "staff", ["release"]), frozenset())
        self.assertEqual(recorded_people(rows, "staff", ["supplement"]), {"a"})

    def test_priority_does_not_erase_other_role(self):
        rows = [RoleObservation("a", "staff", "release"),
                RoleObservation("a", "partner", "supplement")]
        self.assertEqual(display_category(rows, "a"), "partner")
        self.assertEqual(recorded_people(rows, "staff", ["release"]), {"a"})
        self.assertEqual(recorded_people(rows, "partner", ["supplement"]), {"a"})

    def test_same_display_different_scope(self):
        a = [RoleObservation("a", "staff", "release")]
        b = [RoleObservation("a", "staff", "supplement")]
        self.assertEqual(display_category(a, "a"), display_category(b, "a"))
        self.assertNotEqual(recorded_people(a, "staff", ["release"]),
                            recorded_people(b, "staff", ["release"]))

    def test_scoped_queries_deduplicate_only_supplied_ids(self):
        r = RoleObservation("a", "staff", "release")
        rows = [r, r, RoleObservation("b", "staff", "release"),
                RoleObservation("c", "staff", "supplement")]
        self.assertEqual(recorded_people(rows, "staff", ["release"]), {"a", "b"})
        self.assertEqual(recorded_people(rows, "staff", []), frozenset())
        self.assertEqual(display_category(rows, "unknown"), "unclassified")
        with self.assertRaises(ValueError):
            RoleObservation("a", "staff", "")
        with self.assertRaises(ValueError):
            RoleObservation("a", "unknown", "release")

    def test_exhaustive_two_roles_two_source_scopes(self):
        candidates = [RoleObservation("a", r, s)
                      for r in ("staff", "partner") for s in ("release", "supplement")]
        for bits in itertools.product((False, True), repeat=4):
            rows = [r for r, include in zip(candidates, bits) if include]
            for i, row in enumerate(candidates):
                self.assertEqual("a" in recorded_people(rows, row.role, [row.source_scope]),
                                 bits[i])
            expected = "partner" if bits[2] or bits[3] else "staff" if bits[0] or bits[1] else "unclassified"
            self.assertEqual(display_category(rows, "a"), expected)
