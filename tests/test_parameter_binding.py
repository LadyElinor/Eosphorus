import unittest

from parameter_binding import (
    ParameterRun,
    ReceiptParameterRun,
    behavior_contrast,
    examples,
    label_only_change,
    matched_parameter_contrast,
    receipt_contrast,
    receipt_only_change,
)


class ParameterBindingTests(unittest.TestCase):
    def test_changed_report_scale_does_not_change_behavior(self):
        first = ParameterRun("r1", 10, 1, 1_000_000)
        second = ParameterRun("r1", 10, 1, 10_000)
        self.assertNotEqual(first.displayed_ratio, second.displayed_ratio)
        self.assertEqual(first.output_value, second.output_value)
        self.assertTrue(label_only_change(first, second))
        self.assertFalse(matched_parameter_contrast(first, second))

    def test_changed_applied_delta_can_form_a_matched_contrast(self):
        first = ParameterRun("r1", 10, 1, 1_000_000)
        second = ParameterRun("r1", 10, 3, 1_000_000)
        self.assertFalse(label_only_change(first, second))
        self.assertTrue(matched_parameter_contrast(first, second))

    def test_revision_change_blocks_the_narrow_contrast(self):
        first = ParameterRun("r1", 10, 1, 1_000_000)
        second = ParameterRun("r2", 10, 3, 1_000_000)
        self.assertFalse(matched_parameter_contrast(first, second))

    def test_input_change_blocks_the_narrow_contrast(self):
        first = ParameterRun("r1", 10, 1, 1_000_000)
        second = ParameterRun("r1", 12, 3, 1_000_000)
        self.assertFalse(matched_parameter_contrast(first, second))

    def test_nonpositive_display_scale_is_rejected(self):
        with self.assertRaises(ValueError):
            ParameterRun("r1", 10, 1, 0)

    def test_changed_receipt_can_bind_an_ignored_parameter(self):
        first = ReceiptParameterRun("r1", 20, 0, 10, "digest:a")
        second = ReceiptParameterRun("r1", 50, 0, 10, "digest:b")
        self.assertTrue(receipt_contrast(first, second))
        self.assertTrue(receipt_only_change(first, second))
        self.assertFalse(behavior_contrast(first, second))

    def test_changed_applied_value_and_output_form_behavior_contrast(self):
        first = ReceiptParameterRun("r1", 20, 20, 30, "digest:a")
        second = ReceiptParameterRun("r1", 50, 50, 60, "digest:b")
        self.assertTrue(receipt_contrast(first, second))
        self.assertTrue(behavior_contrast(first, second))
        self.assertFalse(receipt_only_change(first, second))

    def test_blank_receipt_tag_is_rejected(self):
        with self.assertRaises(ValueError):
            ReceiptParameterRun("r1", 20, 0, 10, "")

    def test_examples_preserve_the_boundary(self):
        self.assertEqual(
            examples(),
            {
                "relabelled_is_label_only": True,
                "relabelled_is_contrast": False,
                "applied_change_is_contrast": True,
                "receipt_changes_without_behavior": True,
                "receipt_change_is_behavior_contrast": False,
            },
        )


if __name__ == "__main__":
    unittest.main()
