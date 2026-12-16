import Std

set_option autoImplicit false
namespace Eosphorus.Method

/-- At least one valid value. Counts are the valid count minus one,
and the remaining count. Sums are signed, with absent entries worth zero. -/
structure Batch where
  moreValid : Nat
  extra : Nat
  goodSum : Int
  extraSum : Int

def count (b : Batch) : Int := (b.moreValid : Int) + 1

/-- Equality by cross multiplication, without rounding either mean. -/
def agree (b : Batch) : Prop :=
  b.goodSum * (count b + (b.extra : Int)) =
    (b.goodSum + b.extraSum) * count b

theorem balance (b : Batch) :
    agree b ↔ b.goodSum * (b.extra : Int) = b.extraSum * count b := by
  unfold agree
  rw [Int.mul_add, Int.add_mul]
  omega

theorem one_missing (b : Batch) (one : b.extra = 1) (missing : b.extraSum = 0) :
    agree b ↔ b.goodSum = 0 := by
  rw [balance, one, missing]
  simp

/-- If the two targets differ, a single answer chosen without the target
cannot satisfy both. The answer is represented as numerator / (d + 1). -/
theorem no_common_answer (b : Batch) (diff : ¬ agree b) (p : Int) (d : Nat)
    (valid : p * count b = b.goodSum * ((d : Int) + 1)) :
    p * (count b + (b.extra : Int)) ≠ (b.goodSum + b.extraSum) * ((d : Int) + 1) := by
  intro slots
  apply diff
  unfold agree
  have nz : (d : Int) + 1 ≠ 0 := by omega
  apply Int.eq_of_mul_eq_mul_right nz
  rw [Int.mul_right_comm, ← valid, Int.mul_right_comm (b.goodSum + b.extraSum),
      ← slots, Int.mul_right_comm]

/-- Single command per slot. Either two distinct replies follow service
before ruling (in either order), or the full reply window has elapsed. -/
def path (proposal service first second ruling dispatch : Nat) : Prop :=
  1 ≤ proposal ∧ proposal < service ∧
  ((service < first ∧ service < second ∧ first ≠ second ∧
    first < ruling ∧ second < ruling) ∨ service + 2 < ruling) ∧ ruling < dispatch

theorem earliest (p s f g r x : Nat) (h : path p s f g r x) :
    p + 5 ≤ x := by
  unfold path at h
  omega

theorem urgent_miss (p s f g r x : Nat) (h : path p s f g r x) : 3 < x := by
  have bound := earliest p s f g r x h
  unfold path at h
  omega

end Eosphorus.Method
#print axioms Eosphorus.Method.balance
#print axioms Eosphorus.Method.one_missing
#print axioms Eosphorus.Method.no_common_answer
#print axioms Eosphorus.Method.earliest
#print axioms Eosphorus.Method.urgent_miss
