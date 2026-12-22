import itertools
import unittest

from control_operation import ControlRecord, Scope, Statement, reported_monitoring


class ControlOperationTests(unittest.TestCase):
    def setUp(self):
        self.scope = Scope("conflict policy", "year 1", "regular monitoring")
        self.y, self.n, self.u = Statement.YES, Statement.NO, Statement.UNKNOWN

    def record(self, state):
        return ControlRecord(self.scope, self.y, self.y, self.y, state)

    def test_declared_policy_and_audit_can_coexist_with_reported_no(self):
        self.assertIs(reported_monitoring(self.scope, self.record(self.n)), self.n)

    def test_identical_proxies_different_answers(self):
        a, b = self.record(self.y), self.record(self.n)
        self.assertEqual(a.proxy(), b.proxy())
        self.assertNotEqual(reported_monitoring(self.scope, a),
                            reported_monitoring(self.scope, b))

    def test_unknown_is_not_no(self):
        self.assertIs(reported_monitoring(self.scope, self.record(self.u)), self.u)
        self.assertIsNot(self.u, self.n)

    def test_all_three_scope_dimensions_must_match(self):
        for mismatch in (Scope("other policy", "year 1", "regular monitoring"),
                         Scope("conflict policy", "year 2", "regular monitoring"),
                         Scope("conflict policy", "year 1", "audit of operation")):
            with self.subTest(mismatch=mismatch):
                self.assertIs(reported_monitoring(mismatch, self.record(self.y)), self.u)

    def test_all_81_combinations_preserve_direct_answer(self):
        for policy, disclosure, audit, monitoring in itertools.product(Statement, repeat=4):
            record = ControlRecord(self.scope, policy, disclosure, audit, monitoring)
            self.assertIs(reported_monitoring(self.scope, record), monitoring)

    def test_invalid_scope_or_state_rejected(self):
        with self.assertRaises(ValueError):
            Scope("conflict policy", " ", "regular monitoring")
        with self.assertRaises(ValueError):
            ControlRecord(self.scope, self.y, self.y, self.y, True)
