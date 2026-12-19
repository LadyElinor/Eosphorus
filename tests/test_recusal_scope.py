import unittest
from itertools import product
from recusal_scope import StageRecord, cleared, signing_summary


class RecusalScopeTests(unittest.TestCase):
    def test_same_signatures_distinct_control(self):
        good = (StageRecord(0, 2, (2,), True), StageRecord(1, 3, (3,), True))
        bad = (StageRecord(0, 2, (1, 2), True), good[1])
        self.assertEqual(signing_summary(good), signing_summary(bad))
        self.assertTrue(cleared(True, [0, 1], [1], good))
        self.assertFalse(cleared(True, [0, 1], [1], bad))

    def test_signer_barred_independently_of_controllers(self):
        self.assertFalse(cleared(True, [0], [1], [StageRecord(0, 1, (), True)]))

    def test_repeated_lawful_stage_cannot_hide_conflict(self):
        good = StageRecord(0, 2, (2,), True)
        bad = StageRecord(0, 2, (2, 1), True)
        self.assertFalse(cleared(True, [0], [1], [good, bad]))
        self.assertTrue(cleared(True, [0], [1], [good, good]))

    def test_missing_out_of_scope_unchecked(self):
        row = StageRecord(0, 2, (), True)
        self.assertFalse(cleared(True, [0, 1], [1], [row]))
        self.assertFalse(cleared(True, [1], [1], [row]))
        self.assertFalse(cleared(False, [0], [1], [row]))
        self.assertFalse(cleared(True, [0], [1], [StageRecord(0, 2, (), False)]))

    def test_empty_policy_and_inventory(self):
        self.assertTrue(cleared(True, [], [1], []))
        self.assertFalse(cleared(False, [], [1], []))
        self.assertFalse(cleared(True, [0], [1], []))

    def test_exhaustive_small_model(self):
        pool = [StageRecord(s, a, c, v) for s, a, c, v in
                product(range(2), range(2), ((), (0,), (1,), (0, 1)), (False, True))]
        subsets = ((), (0,), (1,), (0, 1))
        for flag, required, barred in product((False, True), subsets, subsets):
            for n in range(3):
                for rows in product(pool, repeat=n):
                    expected = flag
                    observed = {r.stage for r in rows}
                    if observed != set(required):
                        expected = False
                    for row in rows:
                        if not row.verified or ({row.signer} | set(row.controllers)) & set(barred):
                            expected = False
                    self.assertEqual(cleared(flag, required, barred, rows), expected)

    def test_reject_malformed_inputs(self):
        for args in ((True, 1, (), True), (0, -1, (), True),
                     (0, 1, [2], True), (0, 1, (False,), True), (0, 1, (), 1)):
            with self.assertRaises(ValueError):
                StageRecord(*args)
        for args in ((1, (), (), ()), (True, (False,), (), ()), (True, (), (-1,), ()),
                     (True, (), (), ({},))):
            with self.assertRaises(ValueError):
                cleared(*args)
