import unittest
from collections import Counter
from evaluation.assignment import schedule


class IndependentTrialAssignment(unittest.TestCase):
    def setUp(self):
        self.strata = {f"s{i}": [f"c{i}{j}" for j in range(3)] for i in range(4)}
        self.people = ["a", "b", "c", "d"]

    def test_balance_across_seeds(self):
        for seed in range(100):
            rows = schedule(self.strata, self.people, seed)
            self.assertEqual(Counter(r["arm"] for r in rows.values()),
                             {"baseline": 2, "intervention": 2})
            by_arm = {arm: {} for arm in ("baseline", "intervention")}
            for person, row in rows.items():
                self.assertEqual(len(row["cases"]), 6)
                self.assertEqual(len(set(row["cases"])), 6)
                for cases in self.strata.values():
                    self.assertIn(len(set(cases) & set(row["cases"])), (1, 2))
                for case in row["cases"]:
                    self.assertNotIn(case, by_arm[row["arm"]])
                    by_arm[row["arm"]][case] = person
            self.assertEqual(by_arm["baseline"].keys(), by_arm["intervention"].keys())
            pairs = Counter((a, by_arm["intervention"][case])
                            for case, a in by_arm["baseline"].items())
            self.assertEqual(sorted(pairs.values()), [3, 3, 3, 3])

    def test_reproducibility_and_order_independence(self):
        expected = schedule(self.strata, self.people, 83)
        self.assertEqual(expected, schedule(dict(reversed(list(self.strata.items()))),
                                            list(reversed(self.people)), 83))

    def test_invalid_roster(self):
        with self.assertRaises(ValueError):
            schedule(self.strata, ["a"] * 4, 0)
        duplicate = dict(self.strata)
        duplicate["s1"] = duplicate["s0"]
        with self.assertRaises(ValueError):
            schedule(duplicate, self.people, 0)
        with self.assertRaises(ValueError):
            schedule(self.strata, self.people, True)
