import itertools
import unittest

from stop_conditions import Rule, Status, assess, compare


class StopConditionsTests(unittest.TestCase):
    def test_endpoints_agree(self):
        self.assertEqual(compare(False, False).differences, ())
        self.assertEqual(compare(True, True).differences, ())
        self.assertIs(assess(Rule.ANY, False, False), Status.NO_TRIGGER)
        self.assertIs(assess(Rule.ALL, True, True), Status.STOP)

    def test_one_trigger_distinguishes(self):
        for a, b in [(False, True), (True, False)]:
            r = compare(a, b)
            self.assertIs(r.any_status, Status.STOP)
            self.assertIs(r.all_status, Status.NO_TRIGGER)
            self.assertEqual(r.differences, ((a, b),))

    def test_unknown_is_not_false(self):
        self.assertIs(assess(Rule.ANY, False, None), Status.UNRESOLVED)
        self.assertIs(assess(Rule.ALL, True, None), Status.UNRESOLVED)

    def test_known_true_forces_any(self):
        self.assertIs(assess(Rule.ANY, True, None), Status.STOP)
        self.assertIs(assess(Rule.ANY, None, True), Status.STOP)

    def test_known_false_rules_out_all(self):
        self.assertIs(assess(Rule.ALL, False, None), Status.NO_TRIGGER)
        self.assertIs(assess(Rule.ALL, None, False), Status.NO_TRIGGER)

    def test_both_unknown(self):
        r = compare(None, None)
        self.assertIs(r.any_status, Status.UNRESOLVED)
        self.assertIs(r.all_status, Status.UNRESOLVED)
        self.assertEqual(set(r.differences), {(True, False), (False, True)})

    def test_equal_status_does_not_mean_equivalence(self):
        r = compare(None, None)
        self.assertEqual(r.any_status, r.all_status)
        self.assertTrue(r.differences)

    def test_all_partial_observations_against_truth_table(self):
        truth = [(False, False, False, False),
                 (False, True, True, False),
                 (True, False, True, False),
                 (True, True, True, True)]
        for a, b in itertools.product([False, True, None], repeat=2):
            rows = [r for r in truth if (a is None or r[0] is a)
                    and (b is None or r[1] is b)]
            expected = []
            for col in (2, 3):
                n = sum(row[col] for row in rows)
                expected.append(Status.STOP if n == len(rows) else
                                Status.NO_TRIGGER if n == 0 else Status.UNRESOLVED)
            report = compare(a, b)
            self.assertEqual((report.any_status, report.all_status), tuple(expected))
            self.assertEqual(report.differences,
                             tuple(r[:2] for r in rows if r[2] != r[3]))

    def test_invalid_observations(self):
        for invalid in (0, 1, "", [], "false"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                compare(invalid, None)

    def test_invalid_rule(self):
        with self.assertRaises(ValueError):
            assess("either", True, True)


if __name__ == "__main__":
    unittest.main()
