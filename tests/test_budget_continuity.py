import unittest

from budget_continuity import BudgetGrant, admits, record_use


class BudgetContinuityTests(unittest.TestCase):
    def test_fixed_issue_time_expires(self):
        grant = BudgetGrant("g-1", issued_at=10, ttl=5, max_operations=2)
        self.assertTrue(grant.live_at(15))
        self.assertFalse(grant.live_at(16))

    def test_reissuing_at_each_query_erases_age(self):
        for tick in (10, 1_000, 1_000_000):
            refreshed = BudgetGrant("same-label", tick, ttl=5, max_operations=1)
            self.assertTrue(refreshed.live_at(tick))

    def test_usage_accumulates_across_requests(self):
        grant = BudgetGrant("g-2", issued_at=10, ttl=10, max_operations=1)
        used = record_use(grant, used=0, requested=1, tick=11)
        self.assertEqual(used, 1)
        self.assertFalse(admits(grant, used=used, requested=1, tick=12))

    def test_two_local_checks_do_not_establish_cumulative_limit(self):
        grant = BudgetGrant("g-3", issued_at=10, ttl=10, max_operations=1)
        self.assertTrue(admits(grant, used=0, requested=1, tick=11))
        self.assertTrue(admits(grant, used=0, requested=1, tick=12))
        self.assertGreater(1 + 1, grant.max_operations)

    def test_negative_values_are_rejected(self):
        grant = BudgetGrant("g-4", issued_at=0, ttl=1, max_operations=1)
        with self.assertRaisesRegex(ValueError, "non-negative"):
            admits(grant, used=-1, requested=1, tick=0)


if __name__ == "__main__":
    unittest.main()
