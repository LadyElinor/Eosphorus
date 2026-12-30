import Std
set_option autoImplicit false
namespace Caption

structure Claim where
  subjectId : Nat
  occasion : Nat
  propositionId : Nat
  deriving DecidableEq

structure Entry where
  origin : Nat
  scope : Claim

def supports (xs : List Entry) (q : Claim) (o : Nat) : Prop :=
  ∃ e ∈ xs, e.scope = q ∧ e.origin = o

theorem copy_preserves_origins (xs : List Entry) (e : Entry) (h : e ∈ xs)
    (q : Claim) (o : Nat) : supports (e :: xs) q o ↔ supports xs q o := by
  constructor
  · rintro ⟨a, ha, facts⟩
    rcases List.mem_cons.mp ha with rfl | old
    · exact ⟨_, h, facts⟩
    · exact ⟨_, old, facts⟩
  · rintro ⟨a, ha, facts⟩
    exact ⟨a, List.mem_cons_of_mem _ ha, facts⟩

theorem wrong_scope (xs : List Entry) (q : Claim)
    (h : ∀ e ∈ xs, e.scope ≠ q) (o : Nat) : ¬ supports xs q o := by
  rintro ⟨e, he, eq, _⟩
  exact h e he eq

example (o : Nat) : ¬ supports [⟨1, ⟨2, 3, 4⟩⟩] ⟨2, 3, 5⟩ o := by
  simp [supports]

#print axioms copy_preserves_origins
#print axioms wrong_scope
end Caption
