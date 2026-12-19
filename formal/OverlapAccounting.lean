import Std

namespace Eosphorus.OverlapAccounting

/-- Three disjoint nonnegative totals: A-only, B-only, and both.
    Their marginals constrain but need not determine the union. -/
theorem feasible_iff (a b u : Nat) :
    (∃ x y z : Nat, x + z = a ∧ y + z = b ∧ x + y + z = u) ↔
      max a b ≤ u ∧ u ≤ a + b := by
  constructor
  · rintro ⟨x,y,z,ha,hb,hu⟩
    constructor
    · simp only [Nat.max_def]
      split <;> omega
    · omega
  · rintro ⟨hl,hh⟩
    have ha := Nat.le_trans (Nat.le_max_left a b) hl
    have hb := Nat.le_trans (Nat.le_max_right a b) hl
    refine ⟨u-b,u-a,a+b-u,?_,?_,?_⟩ <;> omega

/-- A separately established common amount determines the union. -/
theorem with_overlap (a b x y z : Nat)
    (ha : x + z = a) (hb : y + z = b) :
    x + y + z = a + b - z := by
  omega

/-- A finite universe with known capacity provides an extra constraint. -/
theorem bounded_universe (a b cap u : Nat) :
    ((∃ x y z : Nat, x + z = a ∧ y + z = b ∧ x + y + z = u) ∧ u ≤ cap) ↔
      max a b ≤ u ∧ u ≤ min (a + b) cap := by
  rw [feasible_iff]
  simp only [Nat.min_def]
  split <;> omega

/-- Two reports of 60 and 50 admit both endpoints. -/
theorem same_marginals_two_unions :
    (∃ x y z : Nat, x + z = 60 ∧ y + z = 50 ∧ x + y + z = 60) ∧
    (∃ x y z : Nat, x + z = 60 ∧ y + z = 50 ∧ x + y + z = 110) := by
  exact ⟨⟨10,0,50,by decide,by decide,by decide⟩,
          ⟨60,50,0,by decide,by decide,by decide⟩⟩

#print axioms feasible_iff
#print axioms with_overlap
#print axioms bounded_universe
#print axioms same_marginals_two_unions
end Eosphorus.OverlapAccounting
