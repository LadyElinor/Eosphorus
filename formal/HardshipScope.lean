import Std

namespace Eosphorus.HardshipScope

/-- A stipulated resource floor met initially but not after a loss.
    The no-debt model assumes loss ≤ balance. -/
def crosses (balance floor loss : Nat) : Prop :=
  floor ≤ balance ∧ balance - loss < floor

instance (balance floor loss : Nat) : Decidable (crosses balance floor loss) :=
  inferInstanceAs (Decidable (floor ≤ balance ∧ balance - loss < floor))

theorem boundary (balance floor loss : Nat) (h : loss ≤ balance) :
    crosses balance floor loss ↔ floor ≤ balance ∧ balance < floor + loss := by
  unfold crosses
  omega

theorem already_below_not_new (balance floor loss : Nat) (h : balance < floor) :
    ¬ crosses balance floor loss := by
  unfold crosses
  omega

theorem no_loss_no_new_shortfall (balance floor : Nat) :
    ¬ crosses balance floor 0 := by
  unfold crosses
  omega

theorem exactly_at_floor_not_crossing (balance floor loss : Nat)
    (h : balance - loss = floor) : ¬ crosses balance floor loss := by
  unfold crosses
  omega

theorem same_loss_different_baseline :
    crosses 6 5 2 ∧ ¬ crosses 10 5 2 := by decide

/-- The balances and floors are fixed. Only loss allocation changes. -/
def crossingCount (firstLoss secondLoss : Nat) : Nat :=
  (if crosses 6 5 firstLoss then 1 else 0) +
  (if crosses 10 5 secondLoss then 1 else 0)

theorem equal_total_different_crossings :
    2 + 0 = 0 + (2 : Nat) ∧
    crossingCount 2 0 = 1 ∧ crossingCount 0 2 = 0 := by decide

theorem total_not_classifier (f : Nat → Nat)
    (h₁ : f (2 + 0) = crossingCount 2 0)
    (h₂ : f (0 + 2) = crossingCount 0 2) : False := by
  have hn : (1 : Nat) = 0 := calc
    1 = crossingCount 2 0 := by decide
    _ = f 2 := h₁.symm
    _ = crossingCount 0 2 := h₂
    _ = 0 := by decide
  omega

#print axioms boundary
#print axioms already_below_not_new
#print axioms no_loss_no_new_shortfall
#print axioms exactly_at_floor_not_crossing
#print axioms same_loss_different_baseline
#print axioms equal_total_different_crossings
#print axioms total_not_classifier

end Eosphorus.HardshipScope
