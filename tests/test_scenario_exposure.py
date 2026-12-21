import itertools
import unittest

from scenario_exposure import Scenario, compare


class ScenarioExposureTests(unittest.TestCase):
    components = ("rent", "exit")

    def rows(self, a, b):
        return [Scenario("first", dict(zip(self.components, a))),
                Scenario("second", dict(zip(self.components, b)))]

    def test_same_marginals_different_joint_maximum(self):
        exclusive = compare(self.components, self.rows((60, 0), (0, 50)))
        concurrent = compare(self.components, self.rows((60, 50), (0, 0)))
        self.assertEqual(exclusive["component_peaks"], concurrent["component_peaks"])
        self.assertEqual(exclusive["sum_of_component_peaks"], 110)
        self.assertEqual(exclusive["maximum_supplied_joint_total"], 60)
        self.assertEqual(concurrent["maximum_supplied_joint_total"], 110)
        self.assertEqual(exclusive["simultaneous_peak_scenarios"], [])
        self.assertEqual(concurrent["simultaneous_peak_scenarios"], ["first"])

    def test_exhaustive_two_by_two(self):
        for a, b, c, d in itertools.product(range(4), repeat=4):
            rows = self.rows((a, b), (c, d))
            report = compare(self.components, rows)
            separate = max(a, c) + max(b, d)
            joint = max(a+b, c+d)
            self.assertEqual(report["gap"], separate-joint)
            self.assertGreaterEqual(report["gap"], 0)
            self.assertEqual(report["gap"] == 0,
                             bool(report["simultaneous_peak_scenarios"]))
            self.assertEqual(compare(self.components, rows[::-1]), report)

    def test_multi_component_and_ties(self):
        report = compare(("a", "b", "c"), [
            Scenario("x", {"a": 3, "b": 1, "c": 2}),
            Scenario("y", {"a": 3, "b": 1, "c": 2}),
            Scenario("z", {"a": 0, "b": 1, "c": 2})])
        self.assertEqual(report["maximizing_scenarios"], ["x", "y"])
        self.assertEqual(report["simultaneous_peak_scenarios"], ["x", "y"])

    def test_zero_and_single_row(self):
        report = compare(self.components, self.rows((0, 0), (0, 0)))
        self.assertEqual(report["gap"], 0)
        self.assertEqual(report["simultaneous_peak_scenarios"], ["first", "second"])
        self.assertEqual(compare(("a",), [Scenario("only", {"a": 4})])["gap"], 0)

    def test_missing_is_not_zero(self):
        for amounts in ({"rent": 1}, {"rent": 1, "exit": None},
                        {"rent": 1, "exit": 0, "extra": 2},
                        {"rent": True, "exit": 0}, {"rent": -1, "exit": 0},
                        {"rent": 1.0, "exit": 0}):
            with self.subTest(amounts=amounts), self.assertRaises(ValueError):
                compare(self.components, [Scenario("only", amounts)])

    def test_invalid_inventory(self):
        for components in ((), ("rent", "rent"), ("",), ["rent", "exit"]):
            with self.assertRaises(ValueError):
                compare(components, self.rows((1, 2), (3, 4)))
        for rows in ([], [Scenario("x", {"rent": 1, "exit": 0})]*2,
                     [Scenario(" ", {"rent": 1, "exit": 0})]):
            with self.assertRaises(ValueError):
                compare(self.components, rows)

    def test_add_scenario_can_change_joint_without_changing_peaks(self):
        rows = self.rows((60, 0), (0, 50))
        before = compare(self.components, rows)
        after = compare(self.components, rows + [Scenario("extra", {"rent": 60, "exit": 50})])
        self.assertEqual(before["component_peaks"], after["component_peaks"])
        self.assertLess(before["maximum_supplied_joint_total"], after["maximum_supplied_joint_total"])
