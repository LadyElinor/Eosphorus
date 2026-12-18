import unittest

from parameter_binding import (
    ParameterRun,
    examples,
    label_only_change,
    matched_parameter_contrast,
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

    def test_examples_preserve_the_boundary(self):
        self.assertEqual(
            examples(),
            {
                "relabelled_is_label_only": True,
                "relabelled_is_contrast": False,
                "applied_change_is_contrast": True,
            },
        )


if __name__ == "__main__":
    unittest.main()
