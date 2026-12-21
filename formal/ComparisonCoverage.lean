import Std

set_option autoImplicit false
namespace Eosphorus.ComparisonCoverage

inductive Outcome where
  | agree | disagree | missing
  deriving DecidableEq, Repr

/-- Amounts are already in the same unit, scope and effective version.
    None is absence of a supplied amount, not a numerical zero. -/
def compare (a b : Option Int) : Outcome :=
  match a, b with
  | some x, some y => if x = y then .agree else .disagree
  | _, _ => .missing

theorem missing_left (b : Option Int) : compare none b = .missing := by
  cases b <;> rfl

theorem missing_right (a : Option Int) : compare a none = .missing := by
  cases a <;> rfl

theorem agrees_iff (a b : Option Int) :
    compare a b = .agree ↔ ∃ v : Int, a = some v ∧ b = some v := by
  cases a with
  | none => cases b <;> simp [compare]
  | some x =>
    cases b with
    | none => simp [compare]
    | some y =>
      by_cases h : x = y
      · subst y
        simp [compare]
      · simp [compare, h, Ne.symm h]

theorem disagreement_iff (a b : Option Int) :
    compare a b = .disagree ↔
      ∃ x y : Int, a = some x ∧ b = some y ∧ x ≠ y := by
  cases a with
  | none => cases b <;> simp [compare]
  | some x =>
    cases b with
    | none => simp [compare]
    | some y =>
      by_cases h : x = y <;> simp [compare, h]

/-- Required keys are stipulated independently. These predicates neither
    establish the roster's completeness nor authenticate its amounts. -/
def allAgree (keys : List Nat) (a b : Nat → Option Int) : Prop :=
  ∀ k ∈ keys, compare (a k) (b k) = .agree

def noDisagreement (keys : List Nat) (a b : Nat → Option Int) : Prop :=
  ∀ k ∈ keys, compare (a k) (b k) ≠ .disagree

def noMissing (keys : List Nat) (a b : Nat → Option Int) : Prop :=
  ∀ k ∈ keys, compare (a k) (b k) ≠ .missing

theorem full_iff_no_disagreement_and_no_missing
    (keys : List Nat) (a b : Nat → Option Int) :
    allAgree keys a b ↔ noDisagreement keys a b ∧ noMissing keys a b := by
  constructor
  · intro h
    constructor
    · intro k hk
      rw [h k hk]
      decide
    · intro k hk
      rw [h k hk]
      decide
  · rintro ⟨hd, hm⟩ k hk
    cases h : compare (a k) (b k) with
    | agree => rfl
    | disagree => exact False.elim (hd k hk h)
    | missing => exact False.elim (hm k hk h)

theorem no_difference_not_complete :
    noDisagreement [0] (fun _ => some 0) (fun _ => none) ∧
      ¬ allAgree [0] (fun _ => some 0) (fun _ => none) := by
  constructor
  · intro k hk
    change Outcome.missing ≠ Outcome.disagree
    decide
  · intro h
    have h0 := h 0 (by simp)
    change Outcome.missing = Outcome.agree at h0
    cases h0

/-- Even for a one-key ledger a previously missing comparison admits
    opposed outcomes. Acquiring the reference, not guessing zero,
    distinguishes them. -/
theorem missing_completion_can_agree_or_disagree (x : Int) :
    compare (some x) none = .missing ∧
    compare (some x) (some x) = .agree ∧
    compare (some x) (some (x + 1)) = .disagree := by
  have h : x ≠ x + 1 := by omega
  simp [compare, h]

#print axioms missing_left
#print axioms missing_right
#print axioms agrees_iff
#print axioms disagreement_iff
#print axioms full_iff_no_disagreement_and_no_missing
#print axioms no_difference_not_complete
#print axioms missing_completion_can_agree_or_disagree
end Eosphorus.ComparisonCoverage
