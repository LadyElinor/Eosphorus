import Std
set_option autoImplicit false

namespace Eosphorus.CounterpartyMargins

/-- One closed, comparable, nonnegative two-seller/two-buyer allocation. -/
structure Allocation where
  ac : Nat
  ad : Nat
  bc : Nat
  bd : Nat
  deriving DecidableEq, Repr

def margins (m : Allocation) : Nat × Nat × Nat × Nat :=
  (m.ac + m.ad, m.bc + m.bd, m.ac + m.bc, m.ad + m.bd)

def fits (m : Allocation) (a b c d : Nat) : Prop :=
  margins m = (a, b, c, d)

theorem conserved (m : Allocation) (a b c d : Nat)
    (h : fits m a b c d) : a + b = c + d := by
  simp [fits, margins] at h
  omega

theorem cell_bounds (m : Allocation) (a b c d : Nat)
    (h : fits m a b c d) : c - b ≤ m.ac ∧ m.ac ≤ min a c := by
  simp [fits, margins] at h
  omega

def construct (a b c x : Nat) : Allocation :=
  ⟨x, a - x, c - x, b - (c - x)⟩

theorem bounds_sufficient (a b c d x : Nat)
    (balance : a + b = c + d)
    (lo : c - b ≤ x) (hi : x ≤ min a c) :
    fits (construct a b c x) a b c d ∧ (construct a b c x).ac = x := by
  simp [fits, margins, construct] <;> omega

theorem possible_iff (a b c d x : Nat) :
    (∃ m : Allocation, fits m a b c d ∧ m.ac = x) ↔
      a + b = c + d ∧ c - b ≤ x ∧ x ≤ min a c := by
  constructor
  · rintro ⟨m, hm, rfl⟩
    exact ⟨conserved m a b c d hm, cell_bounds m a b c d hm⟩
  · rintro ⟨h, lo, hi⟩
    exact ⟨construct a b c x, bounds_sufficient a b c d x h lo hi⟩

theorem collapsed_bounds_determine (m n : Allocation) (a b c d : Nat)
    (hm : fits m a b c d) (hn : fits n a b c d)
    (h : c - b = min a c) : m.ac = n.ac := by
  have p := cell_bounds m a b c d hm
  have q := cell_bounds n a b c d hn
  omega

theorem equal_margins_different_counterparty (k : Nat) (h : 0 < k) :
    ∃ m n : Allocation, margins m = margins n ∧ m.ac ≠ n.ac := by
  refine ⟨⟨k, 0, 0, k⟩, ⟨0, k, k, 0⟩, ?_, ?_⟩
  · simp [margins]
  · simp <;> omega

theorem no_margin_only_cell_classifier (f : Nat × Nat × Nat × Nat → Nat)
    (h : ∀ m : Allocation, f (margins m) = m.ac) : False := by
  have p := h ⟨1, 0, 0, 1⟩
  have q := h ⟨0, 1, 1, 0⟩
  simp [margins] at p q
  omega

#print axioms conserved
#print axioms cell_bounds
#print axioms bounds_sufficient
#print axioms possible_iff
#print axioms collapsed_bounds_determine
#print axioms equal_margins_different_counterparty
#print axioms no_margin_only_cell_classifier

end Eosphorus.CounterpartyMargins
