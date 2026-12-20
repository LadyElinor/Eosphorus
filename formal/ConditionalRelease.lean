import Std

namespace Eosphorus.ConditionalRelease

/-- Recognition against one stipulated rule. These are verified observations,
    not general requirements for legal discharge. -/
def recognizes (due credited : Nat)
    (horizon applied request effective : Bool) : Prop :=
  credited < due ∧ horizon = true ∧ applied = true ∧
  request = true ∧ effective = true

instance (due credited : Nat) (horizon applied request effective : Bool) :
    Decidable (recognizes due credited horizon applied request effective) :=
  inferInstanceAs (Decidable (credited < due ∧ horizon = true ∧ applied = true ∧
    request = true ∧ effective = true))

theorem requires_each_gate (due credited : Nat)
    (horizon applied request effective : Bool)
    (h : recognizes due credited horizon applied request effective) :
    horizon = true ∧ applied = true ∧ request = true ∧ effective = true :=
  h.2

theorem payment_gap_positive (due credited : Nat)
    (horizon applied request effective : Bool)
    (h : recognizes due credited horizon applied request effective) :
    0 < due - credited := by
  have hc := h.1
  omega

theorem fully_paid_not_residual_release (due : Nat)
    (horizon applied request effective : Bool) :
    ¬ recognizes due due horizon applied request effective := by
  simp [recognizes]

theorem no_effective_release (due credited : Nat) (horizon applied request : Bool) :
    ¬ recognizes due credited horizon applied request false := by
  simp [recognizes]

theorem no_request (due credited : Nat) (horizon applied effective : Bool) :
    ¬ recognizes due credited horizon applied false effective := by
  simp [recognizes]

theorem same_cash_different_disposition :
    recognizes 100 60 true true true true ∧
    ¬ recognizes 100 60 true true true false ∧ 100 - (60 : Nat) = 40 := by
  decide

theorem cash_not_classifier (f : Nat → Nat → Bool)
    (h₁ : f 100 60 = true ↔ recognizes 100 60 true true true true)
    (h₂ : f 100 60 = true ↔ recognizes 100 60 true true true false) : False := by
  have hp := h₁.mpr same_cash_different_disposition.1
  exact same_cash_different_disposition.2.1 (h₂.mp hp)

#print axioms requires_each_gate
#print axioms payment_gap_positive
#print axioms fully_paid_not_residual_release
#print axioms no_effective_release
#print axioms no_request
#print axioms same_cash_different_disposition
#print axioms cash_not_classifier

end Eosphorus.ConditionalRelease
