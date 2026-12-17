import unittest

from regression_gate import (
    ComparisonReport,
    comparisons_clean,
    examples,
    gate_open,
    process_succeeded,
)


class RegressionGateTests(unittest.TestCase):
    def test_zero_exit_does_not_erase_mismatch(self):
        report = ComparisonReport(mismatches=1, exit_code=0)
        self.assertTrue(process_succeeded(report))
        self.assertFalse(comparisons_clean(report))
        self.assertFalse(gate_open(report))

    def test_clean_success_opens_narrow_gate(self):
        self.assertTrue(gate_open(ComparisonReport(0, 0)))

    def test_failed_process_does_not_open_clean_gate(self):
        self.assertFalse(gate_open(ComparisonReport(0, 1)))

    def test_examples_keep_three_states_apart(self):
        self.assertEqual(
            examples(),
            {
                "clean_success": True,
                "green_mismatch": False,
                "failed_process": False,
            },
        )

    def test_negative_counts_are_rejected(self):
        with self.assertRaises(ValueError):
            ComparisonReport(-1, 0)


if __name__ == "__main__":
    unittest.main()
