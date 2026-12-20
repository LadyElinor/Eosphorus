import Std

namespace Eosphorus.CumulativeRelief

/-- Top-up toward a supplied cumulative target, not a negative payment. -/
def additional (target prior : Nat) : Nat := target - prior

def excess (target prior : Nat) : Nat := prior - target

theorem reaches_target (target prior : Nat) (h : prior ≤ target) :
    prior + additional target prior = target := by
  unfold additional
  omega

theorem unique_topup (target prior payment : Nat)
    (h : prior + payment = target) : payment = additional target prior := by
  unfold additional
  omega

theorem excess_visible (target prior : Nat) (h : target ≤ prior) :
    additional target prior = 0 ∧ target + excess target prior = prior := by
  unfold additional excess
  omega

theorem equal_installments_preserve_gap (a b payment : Nat) (h : a < b) :
    a + payment < b + payment := by omega

theorem same_target_different_topups :
    additional 90 50 = 40 ∧ additional 90 0 = 90 := by decide

/-- The labels are supplied, independently warranted full recognitions
    of ONE receipt. They are not separate economic transfers. -/
structure Recognition where
  amount : Nat
  labels : List Nat

def recognized (r : Recognition) (label : Nat) : Nat :=
  if r.labels.contains label then r.amount else 0

theorem two_labels_one_amount :
    let r : Recognition := ⟨100, [0, 1]⟩
    recognized r 0 = 100 ∧ recognized r 1 = 100 ∧ r.amount = 100 := by decide

theorem amount_does_not_select_labels :
    let a : Recognition := ⟨100, [0]⟩
    let b : Recognition := ⟨100, [0, 1]⟩
    a.amount = b.amount ∧ recognized a 1 ≠ recognized b 1 := by decide

#print axioms reaches_target
#print axioms unique_topup
#print axioms excess_visible
#print axioms equal_installments_preserve_gap
#print axioms same_target_different_topups
#print axioms two_labels_one_amount
#print axioms amount_does_not_select_labels

end Eosphorus.CumulativeRelief
