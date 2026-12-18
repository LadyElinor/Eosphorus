import unittest
from replay_scope import Field, packet, outer_only


class ReplayScopeTests(unittest.TestCase):
    def setUp(self):
        self.early = Field("report", "request received", 1)
        self.late = Field("disposition", "approved", 3)
        self.unknown = Field("note", "undated", None)
        self.fields = self.early, self.late, self.unknown

    def test_early_record_can_carry_later_field(self):
        self.assertIn(self.late, outer_only(1, self.fields, 1))
        self.assertEqual(packet(1, self.fields, 1), (self.early,))

    def test_boundary_is_inclusive(self):
        self.assertEqual(packet(1, self.fields, 3), (self.early, self.late))

    def test_unknown_not_released(self):
        self.assertNotIn(self.unknown, packet(1, self.fields, 100))

    def test_record_gate_still_applies(self):
        self.assertEqual(packet(4, self.fields, 3), ())

    def test_later_value_change_does_not_change_early_packet(self):
        self.assertEqual(packet(1, self.fields, 1),
                         packet(1, (self.early, Field("disposition", "denied", 3)), 1))

    def test_empty_packet(self):
        self.assertEqual(packet(0, (), 0), ())
