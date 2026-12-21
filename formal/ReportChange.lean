import Std
set_option autoImplicit false

namespace Eosphorus.ReportChange

def reportChanged (before after : Nat) : Bool := decide (before ≠ after)

/-- Exact comparable endpoint counts are supplied, not authenticated here. -/
def actualChanged (before after : Option Nat) (comparable : Bool) : Option Bool :=
  if comparable then
    match before, after with
    | some b, some a => some (reportChanged b a)
    | _, _ => none
  else none

theorem missing_before (after : Option Nat) (c : Bool) :
    actualChanged none after c = none := by
  cases c <;> rfl

theorem missing_after (before : Option Nat) (c : Bool) :
    actualChanged before none c = none := by
  cases c <;> cases before <;> rfl

theorem incomparable (before after : Option Nat) :
    actualChanged before after false = none := rfl

theorem checked_equal (a : Nat) :
    actualChanged (some a) (some a) true = some false := by
  simp [actualChanged, reportChanged]

theorem checked_different (a b : Nat) (h : a ≠ b) :
    actualChanged (some a) (some b) true = some true := by
  simp [actualChanged, reportChanged, h]

/-- Both possible histories have the same report pair and exact later count.
    One involves a change of measurement only; the other a state change. -/
theorem same_reports_different_histories :
    reportChanged 40 30 = true ∧
    actualChanged (some 30) (some 30) true = some false ∧
    actualChanged (some 40) (some 30) true = some true := by
  decide

theorem no_report_and_post_classifier (f : Nat → Nat → Nat → Option Bool)
    (h1 : f 40 30 30 = actualChanged (some 30) (some 30) true)
    (h2 : f 40 30 30 = actualChanged (some 40) (some 30) true) : False := by
  have h := h1.symm.trans h2
  simp [actualChanged, reportChanged] at h

#print axioms missing_before
#print axioms missing_after
#print axioms incomparable
#print axioms checked_equal
#print axioms checked_different
#print axioms same_reports_different_histories
#print axioms no_report_and_post_classifier

end Eosphorus.ReportChange
