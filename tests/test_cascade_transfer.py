from unittest import TestCase

from cascade_transfer import matrix, snapshot


class TransferTests(TestCase):
    def test_review_change_only_changes_blockers(self):
        rows = matrix()
        self.assertEqual(len(rows), 80)
        for row in rows:
            if row["withdrawn"]:
                continue
            veto = snapshot(row["accepted"], True, row["credit"], row["now"])
            self.assertEqual(row["blockers"], ())
            self.assertEqual(veto, dict(row, withdrawn=True, blockers=("authority-unverified",)))

    def test_owner_deadline_and_route(self):
        for row in matrix():
            accepted = row["accepted"]
            self.assertEqual(row["payer"], 8 if accepted else 3)
            self.assertEqual(row["deadline"], 9 if accepted else 10)
            self.assertEqual(row["escalation_owner"], 5)
            due = row["now"] == 10 or (row["now"] == 9 and accepted)
            self.assertEqual((5, "escalateReview") in row["jobs"], due)
            self.assertIn((4, "investigateRule"), row["jobs"])

    def test_credit_settles_only_payment(self):
        for row in matrix():
            base = snapshot(row["accepted"], row["withdrawn"], "absent", row["now"])
            expected = list(base["jobs"])
            self.assertEqual(expected[0], (row["payer"], "verifyPayment"))
            if row["credit"] == "exact":
                expected.pop(0)
            self.assertEqual(row, dict(base, jobs=expected, credit=row["credit"],
                                      payment_verified=row["credit"] == "exact"))

    def test_declined_transfer_does_not_reset_the_clock(self):
        self.assertEqual(snapshot(False, True, "absent", 10)["jobs"],
                         [(3, "verifyPayment"), (4, "investigateRule"), (5, "escalateReview")])
        self.assertEqual(snapshot(True, True, "exact", 9)["jobs"],
                         [(4, "investigateRule"), (5, "escalateReview")])

    def test_reject_out_of_scope_premises(self):
        for args in [(1, True, "absent", 9), (True, None, "exact", 9), (True, True, "exact", 3)]:
            with self.assertRaises(ValueError):
                snapshot(*args)
