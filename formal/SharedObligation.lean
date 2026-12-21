import Std
set_option autoImplicit false

namespace Eosphorus.SharedObligation

/-- Two supplied canonical obligation keys and comparable full amounts.
    This function does not decide legal identity. -/
def total (i j a b : Nat) : Option Nat :=
  if i = j then (if a = b then some a else none) else some (a + b)

theorem same_key (i a : Nat) : total i i a a = some a := by
  simp [total]

theorem different_keys (i j a b : Nat) (h : i ≠ j) :
    total i j a b = some (a + b) := by
  simp [total, h]

theorem inconsistent_key (i a b : Nat) (h : a ≠ b) :
    total i i a b = none := by
  simp [total, h]

theorem row_sum_upper (i j a b t : Nat) (h : total i j a b = some t) :
    t ≤ a + b := by
  by_cases hij : i = j
  · by_cases hab : a = b
    · simp [total, hij, hab] at h
      omega
    · simp [total, hij, hab] at h
  · simp [total, hij] at h
    omega

theorem positive_shared_strict (i a : Nat) (h : 0 < a) :
    total i i a a = some a ∧ a < a + a := by
  constructor
  · exact same_key i a
  · omega

theorem equal_rows_different_totals :
    total 0 0 60 60 = some 60 ∧ total 0 1 60 60 = some 120 := by
  decide

theorem no_amount_only_classifier (f : Nat → Nat → Option Nat)
    (hs : f 60 60 = total 0 0 60 60)
    (hd : f 60 60 = total 0 1 60 60) : False := by
  have h := hs.symm.trans hd
  simp [total] at h

#print axioms same_key
#print axioms different_keys
#print axioms inconsistent_key
#print axioms row_sum_upper
#print axioms positive_shared_strict
#print axioms equal_rows_different_totals
#print axioms no_amount_only_classifier
end Eosphorus.SharedObligation
