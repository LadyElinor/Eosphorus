import itertools
import unittest

from scoped_display import Cell, CellKind, display_cell, selected_complete


class ScopedDisplayTests(unittest.TestCase):
    def test_observed_zero_distinct(self):
        self.assertEqual(display_cell(True, 0), Cell(CellKind.COUNTED, 0))
        self.assertNotEqual(display_cell(True, 0), display_cell(False, 0))
        self.assertNotEqual(display_cell(True, 0), display_cell(True, None))

    def test_outside_not_zero_or_missing(self):
        for count in (None, 0, 1, 8):
            self.assertEqual(display_cell(False, count), Cell(CellKind.OUTSIDE))
        self.assertNotEqual(display_cell(False, None), display_cell(True, None))

    def test_count_preserved(self):
        for count in range(11):
            self.assertEqual(display_cell(True, count).count, count)

    def test_missing_selection_is_incomplete(self):
        self.assertFalse(selected_complete((display_cell(True, None),)))

    def test_complete_selection_not_complete_domain(self):
        self.assertTrue(selected_complete((display_cell(True, 0),
                                           display_cell(False, None))))
        self.assertTrue(selected_complete(()))

    def test_exhaustive_small_display(self):
        inputs = list(itertools.product((False, True), (None, 0, 1, 2)))
        for rows in itertools.product(inputs, repeat=3):
            cells = tuple(display_cell(*r) for r in rows)
            self.assertEqual(selected_complete(cells),
                             all(not selected or n is not None for selected, n in rows))
            self.assertEqual(sum(c == Cell(CellKind.COUNTED, 0) for c in cells),
                             sum(selected and n == 0 for selected, n in rows))

    def test_reject_malformed(self):
        for bad in (-1, True, 1.5, "0"):
            with self.assertRaises(ValueError):
                display_cell(True, bad)
        with self.assertRaises(ValueError):
            display_cell(1, 0)
        with self.assertRaises(ValueError):
            Cell(CellKind.OUTSIDE, 0)
        with self.assertRaises(ValueError):
            Cell(CellKind.COUNTED)
