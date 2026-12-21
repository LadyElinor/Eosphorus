import itertools
import unittest
from dataclasses import replace
from audit_binding import AuditRow, RecordKey, bind_audit


class AuditBindingTests(unittest.TestCase):
    def setUp(self):
        self.a = RecordKey("snapshot-1", "a", "body-1")
        self.b = RecordKey("snapshot-1", "b", "body-2")
        self.x = AuditRow(self.a, "rule-1", False, True)
        self.y = AuditRow(self.b, "rule-1", True, False)

    def bind(self, keys, rows):
        return bind_audit(keys, rows, snapshot="snapshot-1", rule="rule-1")

    def test_exact(self):
        self.assertEqual(self.bind([self.a, self.b], [self.x, self.y]), (self.x, self.y))

    def test_all_permutations(self):
        c = RecordKey("snapshot-1", "c", "body-3")
        z = AuditRow(c, "rule-1", True, True)
        rows = [self.x, self.y, z]
        for record_order in itertools.permutations([self.a, self.b, c]):
            for audit_order in itertools.permutations(rows):
                self.assertEqual(self.bind(record_order, audit_order),
                                 tuple(next(r for r in rows if r.key == k) for k in record_order))

    def test_reversal_preserves_counts_but_not_assignment(self):
        reversed_rows = [self.y, self.x]
        self.assertEqual(len(reversed_rows), 2)
        self.assertEqual(sum(r.scaffold for r in reversed_rows), 1)
        self.assertNotEqual(reversed_rows[0].key, self.a)
        self.assertEqual(self.bind([self.a, self.b], reversed_rows), (self.x, self.y))

    def test_missing_and_surplus(self):
        with self.assertRaises(ValueError):
            self.bind([self.a, self.b], [self.x])
        with self.assertRaises(ValueError):
            self.bind([self.a], [self.x, self.y])

    def test_duplicate_occurrence_even_with_new_body(self):
        with self.assertRaises(ValueError):
            self.bind([self.a, replace(self.a, body="new")], [self.x])
        with self.assertRaises(ValueError):
            self.bind([self.a], [self.x, self.x])
        with self.assertRaises(ValueError):
            self.bind([self.a], [self.x, replace(self.x, key=replace(self.a, body="new"))])

    def test_replacement_preserves_length_but_fails_coverage(self):
        with self.assertRaises(ValueError):
            self.bind([self.a, self.b], [self.x, self.x])

    def test_stale_body_and_snapshot(self):
        for k in [replace(self.a, body="new"), replace(self.a, snapshot="new")]:
            with self.assertRaises(ValueError):
                self.bind([self.a], [replace(self.x, key=k)])
        with self.assertRaises(ValueError):
            self.bind([replace(self.a, snapshot="new")], [])

    def test_wrong_rule_and_nonboolean_flags(self):
        for row in [replace(self.x, rule="rule-2"), replace(self.x, scaffold=1),
                    replace(self.x, source_gap=None)]:
            with self.assertRaises(ValueError):
                self.bind([self.a], [row])

    def test_identical_bodies_distinct_occurrences(self):
        b = replace(self.b, body=self.a.body)
        y = replace(self.y, key=b)
        self.assertEqual(self.bind([self.a, b], [y, self.x]), (self.x, y))

    def test_empty_and_malformed(self):
        self.assertEqual(self.bind([], []), ())
        with self.assertRaises(ValueError):
            self.bind([], [self.x])
        with self.assertRaises(ValueError):
            RecordKey("snapshot-1", "", "body")
        with self.assertRaises(ValueError):
            bind_audit([], [], snapshot="", rule="rule-1")
