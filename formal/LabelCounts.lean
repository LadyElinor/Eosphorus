import Std

set_option autoImplicit false
namespace Eosphorus.LabelCounts

/-- Number of distinct values for exactly two records. The values can
    be displayed labels or externally established canonical identities. -/
def countPair (a b : Nat) : Nat := if a = b then 1 else 2

theorem pair_count_agrees (a b x y : Nat)
    (sameGrouping : a = b ↔ x = y) :
    countPair a b = countPair x y := by
  by_cases h : a = b
  · simp [countPair, h, sameGrouping.mp h]
  · have hxy : x ≠ y := fun h' => h (sameGrouping.mpr h')
    simp [countPair, h, hxy]

theorem shared_label_understates :
    countPair 0 0 < countPair 0 1 := by decide

theorem alternate_labels_overstate :
    countPair 0 1 > countPair 0 0 := by decide

/-- Even all displayed values and the row count may be identical. -/
theorem no_label_classifier (f : Nat → Nat → Nat)
    (sameEntity : f 0 0 = countPair 0 0)
    (differentEntities : f 0 0 = countPair 0 1) : False := by
  have h : (1 : Nat) = 2 := sameEntity.symm.trans differentEntities
  omega

/-- Equal counts on three rows need not preserve grouping. -/
def countTriple (a b c : Nat) : Nat :=
  countPair a b + (if c = a ∨ c = b then 0 else 1)

theorem equal_count_wrong_grouping :
    ∃ a b c x y z : Nat,
      countTriple a b c = countTriple x y z ∧
      a = b ∧ x ≠ y ∧ b ≠ c ∧ y = z := by
  exact ⟨0, 0, 1, 0, 1, 1, by decide, rfl, by decide, by decide, rfl⟩

/-- Gate a two-row entity count on checked assignments and a checked
    canonical scheme. Booleans are premises, not evidence authentication. -/
def checkedPair (canonical first second : Bool) (x y : Nat) : Option Nat :=
  if canonical && first && second then some (countPair x y) else none

theorem unchecked_scheme (first second : Bool) (x y : Nat) :
    checkedPair false first second x y = none := rfl

theorem unchecked_first (canonical second : Bool) (x y : Nat) :
    checkedPair canonical false second x y = none := by
  cases canonical <;> rfl

theorem unchecked_second (canonical first : Bool) (x y : Nat) :
    checkedPair canonical first false x y = none := by
  cases canonical <;> cases first <;> rfl

theorem checked_returns_pair (x y : Nat) :
    checkedPair true true true x y = some (countPair x y) := rfl

#print axioms pair_count_agrees
#print axioms shared_label_understates
#print axioms alternate_labels_overstate
#print axioms no_label_classifier
#print axioms equal_count_wrong_grouping
#print axioms unchecked_scheme
#print axioms unchecked_first
#print axioms unchecked_second
#print axioms checked_returns_pair

end Eosphorus.LabelCounts
