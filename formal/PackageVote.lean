import Std

namespace Eosphorus.PackageVote

def signed (b : Bool) : Int := if b then 1 else -1

def witness (packageVote componentVote : Bool) : Int × Int :=
  (signed componentVote, signed packageVote - signed componentVote)

/-- Even the exact signed package total is compatible with either component sign. -/
theorem vote_witness (p c : Bool) :
    (witness p c).1 + (witness p c).2 = signed p ∧
    (0 < (witness p c).1 ↔ c = true) ∧
    (0 < (witness p c).1 + (witness p c).2 ↔ p = true) := by
  cases p <;> cases c <;> decide

/-- Fix the roll call and choose any component profile, including unanimous opposition. -/
theorem any_component_profile {n : Nat} (p c : Fin n → Bool) :
    ∃ values : Fin n → Int × Int, ∀ i,
      (values i).1 + (values i).2 = signed (p i) ∧
      (0 < (values i).1 ↔ c i = true) ∧
      (0 < (values i).1 + (values i).2 ↔ p i = true) := by
  exact ⟨fun i => witness (p i) (c i), fun i => vote_witness (p i) (c i)⟩

/-- A substantive extra restriction can license a component inference. -/
theorem positive_if_rest_nonpositive (target rest : Int)
    (h : 0 < target + rest) (hr : rest ≤ 0) : 0 < target := by
  omega

#print axioms vote_witness
#print axioms any_component_profile
#print axioms positive_if_rest_nonpositive
end Eosphorus.PackageVote
