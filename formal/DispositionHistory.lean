namespace Eosphorus.DispositionHistory

inductive Finding where
  | supports | rejects
  deriving DecidableEq

inductive Action where
  | close | reopen | support | reject | setAside

/-- One stipulated question. Authority, event order and scope binding
are external premises. This is not a model of a specific jurisdiction. -/
structure State where
  procedureOpen : Bool
  history : List Finding
  standingFinding : Option Finding

def step (s : State) : Action → State
  | .close => { s with procedureOpen := false }
  | .reopen => { s with procedureOpen := true }
  | .setAside => { s with standingFinding := none }
  | .support => ⟨s.procedureOpen, s.history ++ [.supports], some .supports⟩
  | .reject => ⟨s.procedureOpen, s.history ++ [.rejects], some .rejects⟩

theorem close_preserves_merits (s : State) :
    (step s .close).standingFinding = s.standingFinding ∧
    (step s .close).history = s.history := ⟨rfl, rfl⟩

theorem close_unresolved (s : State) (h : s.standingFinding = none) :
    (step s .close).standingFinding = none := h

theorem set_aside_preserves_history (s : State) :
    (step s .setAside).standingFinding = none ∧
    (step s .setAside).history = s.history := ⟨rfl, rfl⟩

theorem reopen_after_set_aside (s : State) :
    (step (step s .setAside) .reopen).standingFinding = none := rfl

theorem review_history_preserved (s : State) (a : Action) :
    ∃ suffix, (step s a).history = s.history ++ suffix := by
  cases a with
  | close => exact ⟨[], (List.append_nil s.history).symm⟩
  | reopen => exact ⟨[], (List.append_nil s.history).symm⟩
  | support => exact ⟨[.supports], rfl⟩
  | reject => exact ⟨[.rejects], rfl⟩
  | setAside => exact ⟨[], (List.append_nil s.history).symm⟩

theorem prior_support_later_rejection (s : State) :
    (step (step s .support) .reject).history = s.history ++ [.supports, .rejects] := by
  change (s.history ++ [.supports]) ++ [.rejects] = s.history ++ [.supports, .rejects]
  exact List.append_assoc s.history [.supports] [.rejects]

theorem closure_does_not_determine_merits :
    let a : State := ⟨true, [.supports], some .supports⟩
    let b : State := ⟨true, [.rejects], some .rejects⟩
    (step a .close).procedureOpen = (step b .close).procedureOpen ∧
    (step a .close).standingFinding ≠ (step b .close).standingFinding := by
  decide

#print axioms close_preserves_merits
#print axioms close_unresolved
#print axioms set_aside_preserves_history
#print axioms reopen_after_set_aside
#print axioms review_history_preserved
#print axioms prior_support_later_rejection
#print axioms closure_does_not_determine_merits

end Eosphorus.DispositionHistory
