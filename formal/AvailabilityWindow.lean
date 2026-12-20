import Std

namespace Eosphorus.AvailabilityWindow

/-- Count units with supplied activation dates no later than the cutoff.
    The model has no expiry, cancellation, uncertainty or duplicate identity. -/
def countBy (cutoff : Nat) : List Nat → Nat
  | [] => 0
  | d :: ds => (if d ≤ cutoff then 1 else 0) + countBy cutoff ds

theorem empty_count (cutoff : Nat) : countBy cutoff [] = 0 := rfl

theorem count_monotone (a b : Nat) (hab : a ≤ b) (ds : List Nat) :
    countBy a ds ≤ countBy b ds := by
  induction ds with
  | nil => simp [countBy]
  | cons d ds ih =>
    by_cases hd : d ≤ a
    · have hdb := Nat.le_trans hd hab
      simp [countBy, hd, hdb] <;> omega
    · by_cases hdb : d ≤ b
      · simp [countBy, hd, hdb] <;> omega
      · simpa [countBy, hd, hdb] using ih

theorem cutoff_included : countBy 10 [10, 11] = 1 := by decide

theorem window_without_present_units :
    countBy 10 [1, 10] = 2 ∧ countBy 0 [1, 10] = 0 := by decide

theorem same_window_different_now :
    countBy 10 [0, 10] = countBy 10 [0, 0] ∧
    countBy 0 [0, 10] ≠ countBy 0 [0, 0] := by decide

theorem observation_not_classifier (f : Nat → Nat)
    (h₁ : f (countBy 10 [0, 10]) = countBy 0 [0, 10])
    (h₂ : f (countBy 10 [0, 0]) = countBy 0 [0, 0]) : False := by
  have h : (1 : Nat) = 2 := h₁.symm.trans h₂
  omega

#print axioms empty_count
#print axioms count_monotone
#print axioms cutoff_included
#print axioms window_without_present_units
#print axioms same_window_different_now
#print axioms observation_not_classifier

end Eosphorus.AvailabilityWindow
