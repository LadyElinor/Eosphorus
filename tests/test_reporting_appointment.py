import unittest
from reporting_appointment import (
    AppointmentWindow, ReportingObservation, covers_statement,
)


class ReportingAppointmentTests(unittest.TestCase):
    def test_same_report_different_appointment(self):
        a = ReportingObservation("A", 20, AppointmentWindow("A", 10, 15))
        b = ReportingObservation("A", 20, AppointmentWindow("B", 10, 15))
        self.assertEqual(a.report_view(), b.report_view())
        self.assertTrue(covers_statement(a, "A", 12))
        self.assertFalse(covers_statement(b, "A", 12))

    def test_publication_is_not_service_date(self):
        r = ReportingObservation("A", 20, AppointmentWindow("A", 10, 15))
        self.assertFalse(covers_statement(r, "A", 20))
        self.assertTrue(covers_statement(r, "A", 12))

    def test_missing_binding(self):
        r = ReportingObservation("A", 12)
        self.assertFalse(covers_statement(r, "A", 12))

    def test_explicit_appointment_elsewhere(self):
        r = ReportingObservation("A", 12, AppointmentWindow("B", 10, 15))
        self.assertTrue(covers_statement(r, "B", 12))
        self.assertFalse(covers_statement(r, "A", 12))

    def test_half_open_boundaries(self):
        r = ReportingObservation("A", 20, AppointmentWindow("A", 10, 15))
        for day in range(22):
            for district in ("A", "B"):
                with self.subTest(day=day, district=district):
                    self.assertEqual(covers_statement(r, district, day),
                                     district == "A" and 10 <= day < 15)

    def test_invalid_boundaries(self):
        for start, end in ((10, 10), (15, 10), (-1, 10), (True, 10)):
            with self.subTest(start=start, end=end):
                with self.assertRaises(ValueError):
                    AppointmentWindow("A", start, end)
        with self.assertRaises(ValueError):
            ReportingObservation("A", -1)
        with self.assertRaises(ValueError):
            covers_statement(ReportingObservation("A", 12), "", 12)
