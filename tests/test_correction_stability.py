import itertools
import unittest

from correction_stability import FIELDS, Outcome, Replay, assess


class CorrectionStabilityTests(unittest.TestCase):
    baseline = Outcome("approved", 100, 5)

    def test_same_disposition_different_amount_and_delay(self):
        r = assess(self.baseline, ["correct"], [
            Replay("correct", Outcome("approved", 70, 8))])
        self.assertEqual(r.stable_fields, {"disposition"})
        self.assertEqual(r.changed_fields, (("correct", {"amount", "delay"}),))

    def test_complete_identical(self):
        r = assess(self.baseline, ["a", "b"], [
            Replay("a", self.baseline), Replay("b", self.baseline)])
        self.assertEqual(r.stable_fields, FIELDS)
        self.assertFalse(r.missing)

    def test_missing_joint_correction_blocks_stability_credit(self):
        r = assess(self.baseline, ["a", "b", "both"], [
            Replay("a", self.baseline), Replay("b", self.baseline)])
        self.assertEqual(r.missing, {"both"})
        self.assertFalse(r.stable_fields)

    def test_joint_correction_can_change_disposition(self):
        r = assess(self.baseline, ["a", "b", "both"], [
            Replay("a", self.baseline), Replay("b", self.baseline),
            Replay("both", Outcome("denied", 0, 5))])
        self.assertEqual(r.stable_fields, {"delay"})

    def test_incomplete_preserves_known_differences(self):
        r = assess(self.baseline, ["a", "b"], [
            Replay("a", Outcome("denied", 0, 5))])
        self.assertEqual(r.changed_fields, (("a", {"disposition", "amount"}),))
        self.assertEqual(r.missing, {"b"})
        self.assertFalse(r.stable_fields)

    def test_no_replays(self):
        r = assess(self.baseline, ["a"], [])
        self.assertEqual(r.missing, {"a"})
        self.assertFalse(r.stable_fields)

    def test_invalid_scope(self):
        for scope in ([], ["a", "a"], [" "], [True], ["a "]):
            with self.subTest(scope=scope), self.assertRaises(ValueError):
                assess(self.baseline, scope, [])

    def test_unknown_duplicate_scenarios(self):
        for rows in ([Replay("b", self.baseline)],
                     [Replay("a", self.baseline), Replay("a", self.baseline)]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                assess(self.baseline, ["a"], rows)

    def test_invalid_dimensions(self):
        for bad in (Outcome("", 10, 5), Outcome("approved", True, 5),
                    Outcome("approved", -1, 5), Outcome("approved", 1, 1.0)):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                assess(self.baseline, ["a"], [Replay("a", bad)])
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                assess(bad, ["a"], [])

    def test_all_small_replay_combinations(self):
        values = [Outcome(*x) for x in itertools.product(
            ("approved", "denied"), (0, 100), (5, 8))]
        for a, b in itertools.product(values, repeat=2):
            r = assess(self.baseline, ["a", "b"], [Replay("b", b), Replay("a", a)])
            expected = {f for f in FIELDS
                        if getattr(a, f) == getattr(b, f) == getattr(self.baseline, f)}
            self.assertEqual(r.stable_fields, expected)
            self.assertEqual([k for k, _ in r.changed_fields], ["a", "b"])


if __name__ == "__main__":
    unittest.main()
