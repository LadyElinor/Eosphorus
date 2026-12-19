namespace Eosphorus.PhaseReceipts

/-- A single immutable artifact, with optional commitments at each phase.
Natural numbers represent digest identities, not cryptographic operations. -/
def digestMatches (declared observed : Option Nat) : Prop :=
  ∀ d, declared = some d → observed = some d

def bound (pre post obs : Option Nat) : Prop :=
  (pre.isSome = true ∨ post.isSome = true) ∧
    digestMatches pre obs ∧ digestMatches post obs

/-- A right-biased projection keeps the later value when supplied. -/
def merged (pre post : Option Nat) : Option Nat :=
  match post with
  | some d => some d
  | none => pre

theorem later_projection_hides_conflict :
    digestMatches (merged (some 1) (some 2)) (some 2) ∧
    ¬ bound (some 1) (some 2) (some 2) := by
  constructor
  · intro d h
    exact h
  · intro h
    have impossible := h.2.1 1 rfl
    cases impossible

theorem both_phases_bind {pre post obs : Option Nat}
    (h : bound pre post obs) : digestMatches pre obs ∧ digestMatches post obs :=
  h.2

theorem conflicting_declarations_cannot_bind {a b : Nat} {obs : Option Nat}
    (different : a ≠ b) : ¬ bound (some a) (some b) obs := by
  intro h
  exact different (Option.some.inj ((h.2.1 a rfl).symm.trans (h.2.2 b rfl)))

theorem absent_observation_cannot_bind {pre post : Option Nat}
    : ¬ bound pre post none := by
  intro h
  rcases h.1 with hp | hp
  · cases pre with
    | none => cases hp
    | some a =>
      have impossible : none = some a := h.2.1 a rfl
      cases impossible
  · cases post with
    | none => cases hp
    | some a =>
      have impossible : none = some a := h.2.2 a rfl
      cases impossible

theorem matching_phases_bind (a : Nat) :
    bound (some a) (some a) (some a) := by
  exact ⟨Or.inl rfl, fun _ h => h, fun _ h => h⟩

theorem no_declarations_do_not_bind (obs : Option Nat) :
    ¬ bound none none obs := by
  intro h
  rcases h.1 with h | h <;> cases h

#print axioms later_projection_hides_conflict
#print axioms both_phases_bind
#print axioms conflicting_declarations_cannot_bind
#print axioms absent_observation_cannot_bind
#print axioms matching_phases_bind
#print axioms no_declarations_do_not_bind
end Eosphorus.PhaseReceipts
