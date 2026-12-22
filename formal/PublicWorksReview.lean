import Std

set_option autoImplicit false
namespace Eosphorus.PublicWorksReview

/-- A supplied disjoint bridge on a common monetary and scope basis. -/
structure ScopeBridge where
  retainedBefore : Nat
  retainedAfter : Nat
  removedBefore : Nat
  addedAfter : Nat

def oldTotal (b : ScopeBridge) : Nat := b.retainedBefore + b.removedBefore
def newTotal (b : ScopeBridge) : Nat := b.retainedAfter + b.addedAfter
def headline (b : ScopeBridge) : Nat × Nat := (oldTotal b, newTotal b)
def commonIncrease (b : ScopeBridge) : Bool := decide (b.retainedBefore < b.retainedAfter)

theorem bridge_identity (b : ScopeBridge) :
    (newTotal b : Int) - (oldTotal b : Int) =
      (b.retainedAfter : Int) - (b.retainedBefore : Int) +
      (b.addedAfter : Int) - (b.removedBefore : Int) := by
  unfold newTotal oldTotal
  omega

theorem reduction_with_growth_requires_net_removal (b : ScopeBridge)
    (growth : b.retainedBefore < b.retainedAfter)
    (reduction : newTotal b < oldTotal b) : b.addedAfter < b.removedBefore := by
  unfold newTotal oldTotal at reduction
  omega

def cheaperWork : ScopeBridge := ⟨100, 80, 0, 0⟩
def lessWork : ScopeBridge := ⟨60, 80, 40, 0⟩

theorem same_headline_opposite_common_change :
    headline cheaperWork = headline lessWork ∧
      commonIncrease cheaperWork = false ∧ commonIncrease lessWork = true := by decide

theorem no_headline_only_classifier (f : Nat × Nat → Bool)
    (correct : ∀ b, f (headline b) = commonIncrease b) : False := by
  have h₁ : f (100, 80) = false := correct cheaperWork
  have h₂ : f (100, 80) = true := correct lessWork
  have h : false = true := h₁.symm.trans h₂
  cases h

/-- Two cutoffs. Receipts denote legally usable supplied cash, not pledges. -/
structure CashPlan where
  opening : Nat
  earlyFunds : Nat
  laterFunds : Nat
  earlyDue : Nat
  laterDue : Nat

def totalView (p : CashPlan) : Nat × Nat × Nat :=
  (p.opening, p.earlyFunds + p.laterFunds, p.earlyDue + p.laterDue)

def covered (p : CashPlan) : Bool :=
  decide (p.earlyDue ≤ p.opening + p.earlyFunds ∧
    p.earlyDue + p.laterDue ≤ p.opening + p.earlyFunds + p.laterFunds)

theorem coverage_implies_final_total (p : CashPlan) (h : covered p = true) :
    p.earlyDue + p.laterDue ≤ p.opening + p.earlyFunds + p.laterFunds := by
  simp [covered] at h
  exact h.2

theorem early_shortfall_blocks (p : CashPlan)
    (h : p.opening + p.earlyFunds < p.earlyDue) : covered p = false := by
  have hn : ¬ p.earlyDue ≤ p.opening + p.earlyFunds := by omega
  simp [covered, hn]

def timely : CashPlan := ⟨0, 5, 5, 5, 5⟩
def late : CashPlan := ⟨0, 0, 10, 5, 5⟩

theorem equal_totals_opposite_coverage :
    totalView timely = totalView late ∧ covered timely = true ∧ covered late = false := by decide

theorem no_total_only_classifier (f : Nat × Nat × Nat → Bool)
    (correct : ∀ p, f (totalView p) = covered p) : False := by
  have h₁ : f (0, 10, 10) = true := correct timely
  have h₂ : f (0, 10, 10) = false := correct late
  have h : true = false := h₁.symm.trans h₂
  cases h

/-- Advancing five units can cure the first cutoff while a later fee
    makes the unchanged total cash insufficient. -/
theorem fee_can_move_shortfall :
    covered late = false ∧ covered timely = true ∧
      covered ⟨0, 5, 5, 5, 6⟩ = false := by decide

#print axioms bridge_identity
#print axioms reduction_with_growth_requires_net_removal
#print axioms same_headline_opposite_common_change
#print axioms no_headline_only_classifier
#print axioms coverage_implies_final_total
#print axioms early_shortfall_blocks
#print axioms equal_totals_opposite_coverage
#print axioms no_total_only_classifier
#print axioms fee_can_move_shortfall

end Eosphorus.PublicWorksReview
