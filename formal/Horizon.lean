import Std

set_option autoImplicit false
namespace Eosphorus.Horizon

/-- Timing of one scheduled obligation at the reporting cutoff. -/
inductive Status where
  | timely
  | missed
  | undecided
  deriving DecidableEq

def classify (now due : Nat) (finished : Option Nat) : Status :=
  match finished with
  | some t => if t ≤ due then .timely else .missed
  | none => if due ≤ now then .missed else .undecided

def tally (goal : Status) : List Status → Nat
  | [] => 0
  | x :: xs => (if goal = x then 1 else 0) + tally goal xs

theorem partition (xs : List Status) :
    tally .timely xs + tally .missed xs + tally .undecided xs = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases x <;> simp [tally] <;> omega

/-- The same jobs in the same order, with earlier judgments preserved.
This relates observations of one history, not two different clocks. -/
inductive Extends : List Status → List Status → Prop where
  | nil : Extends [] []
  | cons {x y : Status} {xs ys : List Status} :
      (x = .undecided ∨ x = y) → Extends xs ys → Extends (x :: xs) (y :: ys)

theorem bounds {xs ys : List Status} (h : Extends xs ys) (goal : Status)
    (fixed : goal ≠ .undecided) :
    tally goal xs ≤ tally goal ys ∧
    tally goal ys ≤ tally goal xs + tally .undecided xs := by
  induction h with
  | nil => exact ⟨Nat.le_refl _, Nat.le_refl _⟩
  | @cons x y xs ys ok _ ih =>
    simp only [tally]
    rcases ok with rfl | rfl
    · simp only [if_pos rfl, if_neg fixed]
      split <;> omega
    · split_ifs <;> omega

/-- Compare two reports of equal size. The extra unresolved cases can
exceed the entire apparent reduction in misses. -/
theorem fewer_timely_iff (a b : List Status) (same : a.length = b.length) :
    tally .timely b < tally .timely a ↔
    tally .missed a + tally .undecided a < tally .missed b + tally .undecided b := by
  have ha := partition a
  have hb := partition b
  omega

theorem settled_comparison (a b : List Status) (same : a.length = b.length)
    (openA : tally .undecided a = 0) (openB : tally .undecided b = 0)
    (fewer : tally .missed b < tally .missed a) :
    tally .timely a < tally .timely b := by
  rw [fewer_timely_iff b a same.symm]
  omega

theorem late_still_missed (due cutoff finish : Nat) (expired : due ≤ cutoff)
    (later : cutoff < finish) :
    classify cutoff due none = .missed ∧ classify finish due (some finish) = .missed := by
  have late : ¬ finish ≤ due := by omega
  simp [classify, expired, late]

end Eosphorus.Horizon
#print axioms Eosphorus.Horizon.partition
#print axioms Eosphorus.Horizon.bounds
#print axioms Eosphorus.Horizon.fewer_timely_iff
#print axioms Eosphorus.Horizon.settled_comparison
#print axioms Eosphorus.Horizon.late_still_missed
