import unittest
from dataclasses import replace
from authority_history import GrantInterval
from statutory_change import Matter, Route, Survival, closure, deadline, inspect_range


class StatutoryChangeTests(unittest.TestCase):
    def test_label_cannot_move_due_date_or_reinstate_grant(self):
        old = Matter("old", "old", 9, Survival.PRESERVED, "clerk/hearing/42")
        new = old.relabel("new")
        grants = (GrantInterval("a", old.scope, 1, revoked_at=5),
                  GrantInterval("b", old.scope, 8))
        self.assertEqual((new.original, new.due, new.follow_up()), ("old", 9, True))
        self.assertEqual([new.ready(grants, t) for t in (4, 5, 7, 8, 9, 10)],
                         [True, False, False, True, True, False])
        self.assertTrue(new.follow_up())
        self.assertFalse(new.ready(grants + grants, 8))
        self.assertFalse(new.ready((GrantInterval("c", "new", 1),), 8))
        pending = replace(new, survival=Survival.UNRESOLVED)
        self.assertTrue(pending.follow_up())
        self.assertFalse(pending.ready(grants, 8))
        self.assertFalse(replace(new, survival=Survival.DISCHARGED).follow_up())

    def test_repeal_range_keeps_the_printed_target(self):
        ref = "17-62-203"
        same = inspect_range(ref, "17-52a-203", 10, 12, tuple(range(1, 10)))
        other = inspect_range(ref, "17-52a-204", 10, 12, tuple(range(1, 16)))
        self.assertEqual(same.missing, (10, 11, 12))
        self.assertEqual(other.missing, ())
        self.assertEqual(other.printed, ref)
        self.assertNotEqual(other.candidate, other.printed)
        partial = inspect_range(ref, "example", 10, 12, (10, 10, 12))
        self.assertEqual((partial.missing, partial.repeated), ((11,), (10,)))
        with self.assertRaises(ValueError):
            inspect_range(ref, "example", 12, 10, ())

    def test_vote_cannot_supply_authority_for_another_act(self):
        facts = dict(quorum=True, noticed_open=True, permitted_purpose=True)
        self.assertFalse(closure(Route.ORDINARY, 5, 3, **facts))
        self.assertTrue(closure(Route.REQUIRED, 5, 3, **facts))
        self.assertTrue(closure(Route.ORDINARY, 5, 4, **facts))
        for key in facts:
            self.assertFalse(closure(Route.ORDINARY, 5, 5, **(facts | {key: False})))
        self.assertIsNone(closure(Route.OTHER, 5, 5, **facts))
        self.assertIsNone(closure(Route.ORDINARY, 5, 6, **facts))
        self.assertIsNone(closure(Route.ORDINARY, 0, 0, **facts))
        vote = GrantInterval("x", "board/close/42", 2)
        contract = Matter("a", "a", 6, Survival.PRESERVED, "board/contract/42")
        self.assertFalse(contract.ready((vote,), 3))

    def test_unknown_day_cannot_be_skipped(self):
        self.assertEqual(deadline(4, 2, {6: True, 7: True, 8: True, 9: False}), 9)
        self.assertIsNone(deadline(4, 2, {6: True, 8: False}))
        self.assertIsNone(deadline(4, 0, {4: False}))
