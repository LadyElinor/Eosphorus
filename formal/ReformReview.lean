import Std

set_option autoImplicit false
namespace Eosphorus.ReformReview

/-- An advisory screen for a specified ordinary reform, proposed wait, and
distinct temporary preservation measure. None is unverified, not a finding
that the condition is false. Only supplied positive findings pass. -/
structure Review where
  now : Nat
  nextReview : Nat
  reviewDuration : Nat
  lastStart : Nat
  actAuthority : Option Bool
  assumptionsChecked : Option Bool
  transitionContinuity : Option Bool
  waitBasis : Option Bool
  interimContinuity : Option Bool
  preservationWarrant : Option Bool
  preservationFeasible : Option Bool

def act (r : Review) : Bool :=
  (r.actAuthority == some true) && (r.assumptionsChecked == some true) &&
  (r.transitionContinuity == some true) && decide (r.now ≤ r.lastStart)

def wait (r : Review) : Bool :=
  (r.waitBasis == some true) && (r.interimContinuity == some true) &&
  decide (r.now < r.nextReview ∧ 0 < r.reviewDuration ∧
    r.nextReview + r.reviewDuration ≤ r.lastStart)

def preserve (r : Review) : Bool :=
  (r.preservationWarrant == some true) && (r.preservationFeasible == some true)

theorem wait_finishes_in_time (r : Review) (h : wait r = true) :
    r.now < r.nextReview ∧ 0 < r.reviewDuration ∧
      r.nextReview + r.reviewDuration ≤ r.lastStart := by
  simp only [wait, Bool.and_eq_true, decide_eq_true_eq, and_assoc] at h
  exact h.2.2

theorem late_review_blocks_wait (r : Review)
    (h : r.lastStart < r.nextReview + r.reviewDuration) : wait r = false := by
  cases e : wait r with
  | false => rfl
  | true =>
    have bound := (wait_finishes_in_time r e).2.2
    omega

theorem no_act_from_unknown_assumptions (r : Review)
    (h : r.assumptionsChecked = none) : act r = false := by
  simp [act, h]

theorem no_act_from_failed_continuity (r : Review)
    (h : r.transitionContinuity = some false) : act r = false := by
  simp [act, h]

theorem no_preservation_from_unknown_warrant (r : Review)
    (h : r.preservationWarrant = none) : preserve r = false := by
  simp [preserve, h]

/-- Two consecutive service windows, with an independently specified minimum
in each. Total delivery alone cannot establish continuity. -/
def continuous (floor a b : Nat) : Bool := decide (floor ≤ a ∧ floor ≤ b)

theorem continuous_bounds_total (floor a b : Nat) (h : continuous floor a b = true) :
    floor + floor ≤ a + b := by
  simp only [continuous, decide_eq_true_eq] at h
  omega

theorem same_total_different_continuity :
    1 + 1 = 0 + 2 ∧ continuous 1 1 1 = true ∧
      continuous 1 0 2 = false := by decide

end Eosphorus.ReformReview

#print axioms Eosphorus.ReformReview.wait_finishes_in_time
#print axioms Eosphorus.ReformReview.late_review_blocks_wait
#print axioms Eosphorus.ReformReview.no_act_from_unknown_assumptions
#print axioms Eosphorus.ReformReview.no_act_from_failed_continuity
#print axioms Eosphorus.ReformReview.no_preservation_from_unknown_warrant
#print axioms Eosphorus.ReformReview.continuous_bounds_total
#print axioms Eosphorus.ReformReview.same_total_different_continuity
