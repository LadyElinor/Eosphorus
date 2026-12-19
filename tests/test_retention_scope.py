import unittest
from itertools import product
from retention_scope import Residual, closed


class RetentionScopeTests(unittest.TestCase):
    def test_count_collision(self):
        good, bad = (Residual(1, True, True),), (Residual(1, False, True),)
        self.assertEqual(len(good), len(bad))
        self.assertTrue(closed(True, [1], [1], good))
        self.assertFalse(closed(True, [1], [1], bad))

    def test_blanket_disposal(self):
        self.assertFalse(closed(True, [1], [1], []))
        self.assertTrue(closed(True, [], [], []))
        self.assertFalse(closed(False, [], [], []))

    def test_extra_copy_and_disputed_or_expired_hold(self):
        good = Residual(1, True, True)
        self.assertFalse(closed(True, [1], [1], [good, Residual(2, True, True)]))
        self.assertFalse(closed(True, [1], [1], [Residual(1, True, False)]))
        self.assertFalse(closed(True, [], [], [good]))
        self.assertFalse(closed(True, [1], [2], [good]))

    def test_duplicate_cannot_replace_another_hold(self):
        good = Residual(1, True, True)
        self.assertFalse(closed(True, [1], [1], [good, good]))
        self.assertFalse(closed(True, [1, 2], [1, 2], [good, good]))

    def test_optional_hold(self):
        self.assertTrue(closed(True, [1], [], []))
        self.assertTrue(closed(True, [1], [], [Residual(1, True, True)]))

    def test_exhaustive_small_inventory(self):
        pool = tuple(Residual(*p) for p in product(range(2), (False, True), (False, True)))
        policies = ((), (0,), (1,), (0, 1))
        for checked, allowed, required in product((False, True), policies, policies):
            for size in range(3):
                for rows in product(pool, repeat=size):
                    expected = checked and all(
                        sum(r.slot == i for r in rows) in (
                            (1,) if i in required else ((0, 1) if i in allowed else (0,))
                        )
                        and (i in allowed or i not in required)
                        for i in range(2)
                    ) and all(r.restricted and r.verified for r in rows)
                    self.assertEqual(closed(checked, allowed, required, rows), expected)

    def test_reject_malformed_inputs(self):
        for args in ((1, (), (), ()), (True, (True,), (), ()),
                     (True, (), (-1,), ()), (True, (), (), ({},))):
            with self.assertRaises(ValueError):
                closed(*args)
        for args in ((-1, True, True), (1, 1, True), (1, True, None)):
            with self.assertRaises(ValueError):
                Residual(*args)
