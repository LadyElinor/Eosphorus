import itertools
import unittest

from disposition_history import Action, Event, Finding, State, apply


class DispositionHistoryTests(unittest.TestCase):
    def step(self, state, action):
        return apply(state, Event(state.scope, action))

    def test_close_without_merits(self):
        r = self.step(State("question"), Action.CLOSE)
        self.assertFalse(r.procedure_open)
        self.assertIsNone(r.standing_finding)
        self.assertEqual(r.history, ())

    def test_close_preserves_prior_support_or_rejection(self):
        for action in (Action.SUPPORT, Action.REJECT):
            s = self.step(State("question"), action)
            r = self.step(s, Action.CLOSE)
            self.assertFalse(r.procedure_open)
            self.assertEqual(r.standing_finding, s.standing_finding)
            self.assertEqual(r.history, s.history)

    def test_set_aside_is_not_rejection(self):
        s = self.step(State("question"), Action.SUPPORT)
        r = self.step(s, Action.SET_ASIDE)
        self.assertIsNone(r.standing_finding)
        self.assertEqual(r.history, (Finding.SUPPORTS,))

    def test_set_aside_rejection_is_not_support(self):
        s = self.step(State("question"), Action.REJECT)
        self.assertIsNone(self.step(s, Action.SET_ASIDE).standing_finding)

    def test_reopen_does_not_reinstate_set_aside(self):
        s = State("question")
        for a in (Action.SUPPORT, Action.SET_ASIDE, Action.CLOSE, Action.REOPEN):
            s = self.step(s, a)
        self.assertTrue(s.procedure_open)
        self.assertIsNone(s.standing_finding)
        self.assertEqual(s.history, (Finding.SUPPORTS,))

    def test_later_merits_preserve_previous(self):
        s = State("question")
        for a in (Action.SUPPORT, Action.SET_ASIDE, Action.REJECT):
            s = self.step(s, a)
        self.assertEqual(s.history, (Finding.SUPPORTS, Finding.REJECTS))
        self.assertIs(s.standing_finding, Finding.REJECTS)

    def test_wrong_scope_rejected(self):
        with self.assertRaises(ValueError):
            apply(State("A"), Event("B", Action.REJECT))

    def test_blank_scope_rejected(self):
        with self.assertRaises(ValueError):
            State(" ")

    def test_every_four_event_sequence_preserves_history(self):
        for actions in itertools.product(Action, repeat=4):
            s = State("question")
            for a in actions:
                previous = s
                s = self.step(s, a)
                self.assertEqual(s.history[:len(previous.history)], previous.history)
                if a in (Action.CLOSE, Action.REOPEN, Action.SET_ASIDE):
                    self.assertEqual(s.history, previous.history)
                if a in (Action.CLOSE, Action.REOPEN):
                    self.assertEqual(s.standing_finding, previous.standing_finding)
