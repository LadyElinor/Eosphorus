from itertools import product
import unittest
from relational_care import Provision, Undertaking, Participant, Invitation, examples

class RelationTests(unittest.TestCase):
    def test_same_delivery_different_future_floor(self):
        a, b, _, _ = examples()
        self.assertEqual(a.observed_total, b.observed_total)
        self.assertEqual(a.paid_delivered, b.paid_delivered)
        self.assertEqual(a.gift_received, b.gift_received)
        self.assertTrue(a.independent_floor)
        self.assertFalse(b.independent_floor)
        self.assertEqual((a.next_shortfall(0), b.next_shortfall(0)), (0, 1))

    def test_floor_iff_no_shortfall_under_all_bounded_gifts(self):
        for owed, funded, received in product(range(5), repeat=3):
            p = Provision(owed, funded, funded, received)
            self.assertEqual(p.independent_floor,
                             all(p.next_shortfall(g) == 0 for g in range(5)))

    def test_gifts_can_add_to_independent_provision(self):
        a = Provision(2, 2, 2, 1)
        self.assertEqual(a.observed_total, 3)
        self.assertTrue(a.independent_floor)
        self.assertEqual(a.next_shortfall(0), 0)

    def test_zero_and_invalid_boundaries(self):
        self.assertTrue(Provision(0, 0, 0, 0).independent_floor)
        with self.assertRaises(ValueError):
            Provision(1, -1, 0, 0)
        with self.assertRaises(ValueError):
            Provision(1, 1, 1, 0).next_shortfall(-1)
        with self.assertRaises(ValueError):
            Provision(1, 1, 2, 0)

    def test_reliance_is_scoped_and_current(self):
        u = Undertaking("neighbor", "resident", "meal", 2, frozenset({"resident"}), True)
        good = dict(giver="neighbor", beneficiary="resident", act="meal",
                    revision=2, relying="resident")
        self.assertTrue(u.permits_reliance(**good))
        for k, v in [("giver", "other"), ("beneficiary", "other"),
                     ("act", "visit"), ("revision", 3), ("relying", "office")]:
            self.assertFalse(u.permits_reliance(**(good | {k:v})))
        closed = Undertaking("neighbor", "resident", "meal", 2, frozenset({"resident"}), False)
        self.assertFalse(closed.permits_reliance(**good))

    def test_equal_attendance_different_opportunity(self):
        _, _, a, b = examples()
        self.assertEqual(a.participation_count, b.participation_count)
        self.assertTrue(a.joint_opportunity)
        self.assertFalse(b.joint_opportunity)

    def test_access_acceptance_decline_independently_necessary(self):
        for accessible, a, s, p, b, t, q in product((False, True), repeat=7):
            scene = Invitation(accessible, Participant(a,s,p), Participant(b,t,q))
            self.assertEqual(scene.joint_opportunity, all((accessible,a,s,b,t)))
            self.assertEqual(scene.participation_count, int(p)+int(q))

    def test_opportunity_not_attendance(self):
        a = Participant(True, True, False)
        b = Participant(True, True, False)
        scene = Invitation(True, a, b)
        self.assertTrue(scene.joint_opportunity)
        self.assertEqual(scene.participation_count, 0)

if __name__ == "__main__":
    unittest.main()
