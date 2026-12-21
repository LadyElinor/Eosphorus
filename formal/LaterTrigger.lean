import Std
set_option autoImplicit false

namespace Eosphorus.LaterTrigger

/-- Stipulated duration from the later of two actual event dates. -/
abbrev elapsed (a b d t : Nat) : Prop := a + d ≤ t ∧ b + d ≤ t

def maturity (a b : Option Nat) (d t : Nat) : Option Bool :=
  match a, b with
  | some x, some y => some (decide (elapsed x y d t))
  | some x, none => if t < x + d then some false else none
  | none, some y => if t < y + d then some false else none
  | none, none => if t < d then some false else none

theorem later_rule (a b d t : Nat) :
    elapsed a b d t ↔ max a b + d ≤ t := by
  unfold elapsed
  by_cases h : a ≤ b
  · rw [Nat.max_eq_right h]
    omega
  · have h' : b ≤ a := by omega
    rw [Nat.max_eq_left h']
    omega

theorem exact_dates (a b d t : Nat) :
    maturity (some a) (some b) d t = some (decide (elapsed a b d t)) := rfl

theorem early_known_date (a d t : Nat) (h : t < a + d) :
    maturity (some a) none d t = some false := by
  simp [maturity, h]

theorem reached_known_date_not_enough (a d t : Nat) (h : a + d ≤ t) :
    maturity (some a) none d t = none := by
  simp [maturity, Nat.not_lt.mpr h]

theorem early_origin (d t : Nat) (h : t < d) :
    maturity none none d t = some false := by
  simp [maturity, h]

/-- Missing second date admits a completion with both criteria
    elapsed and one with the same first date but not elapsed. -/
theorem unknown_second_ambiguous (a d t : Nat) (h : a + d ≤ t) :
    (∃ b : Nat, elapsed a b d t) ∧ (∃ b : Nat, ¬ elapsed a b d t) := by
  constructor
  · exact ⟨a, h, h⟩
  · refine ⟨t + 1, ?_⟩
    unfold elapsed
    omega

theorem same_first_different_result :
    maturity (some 0) (some 5) 30 40 = some true ∧
    maturity (some 0) (some 20) 30 40 = some false := by
  decide

theorem no_first_only_classifier (f : Nat → Nat → Nat → Option Bool)
    (h1 : f 0 30 40 = maturity (some 0) (some 5) 30 40)
    (h2 : f 0 30 40 = maturity (some 0) (some 20) 30 40) : False := by
  have h := h1.symm.trans h2
  simp [maturity, elapsed] at h

#print axioms later_rule
#print axioms exact_dates
#print axioms early_known_date
#print axioms reached_known_date_not_enough
#print axioms early_origin
#print axioms unknown_second_ambiguous
#print axioms same_first_different_result
#print axioms no_first_only_classifier

end Eosphorus.LaterTrigger
