import Std

namespace Eosphorus.PooledOrigin

/-- Exact disjoint and exhaustive pre-withdrawal balances, with no earmarking.
    The remaining part of the payment is paid - fromTraced. -/
def feasible (traced other paid fromTraced : Nat) : Prop :=
  fromTraced ≤ traced ∧ fromTraced ≤ paid ∧ paid - fromTraced ≤ other

def lower (other paid : Nat) : Nat := paid - other
def upper (traced paid : Nat) : Nat := if traced ≤ paid then traced else paid

/-- The interval characterizes every possible split, not just two bounds. -/
theorem exact_bounds (traced other paid q : Nat) :
    feasible traced other paid q ↔
      lower other paid ≤ q ∧ q ≤ upper traced paid := by
  unfold feasible lower upper
  split <;> omega

theorem nonempty (traced other paid : Nat) (h : paid ≤ traced + other) :
    lower other paid ≤ upper traced paid := by
  unfold lower upper
  split <;> omega

theorem lower_attainable (traced other paid : Nat) (h : paid ≤ traced + other) :
    feasible traced other paid (lower other paid) := by
  unfold feasible lower
  omega

theorem upper_attainable (traced other paid : Nat) (h : paid ≤ traced + other) :
    feasible traced other paid (upper traced paid) := by
  unfold feasible upper
  split <;> omega

theorem overdraw_impossible (traced other paid q : Nat) (h : traced + other < paid) :
    ¬ feasible traced other paid q := by
  unfold feasible
  omega

/-- The same observed balances and withdrawal admit two different splits. -/
theorem mixed_pool_not_unique :
    feasible 80 20 50 30 ∧ feasible 80 20 50 50 := by
  unfold feasible
  omega

theorem full_withdrawal_unique (traced other q : Nat) :
    feasible traced other (traced + other) q ↔ q = traced := by
  unfold feasible
  omega

#print axioms exact_bounds
#print axioms nonempty
#print axioms lower_attainable
#print axioms upper_attainable
#print axioms overdraw_impossible
#print axioms mixed_pool_not_unique
#print axioms full_withdrawal_unique

end Eosphorus.PooledOrigin
