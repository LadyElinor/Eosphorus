namespace Eosphorus.QuestionFit

/-- The kind of proposition for which a record is offered. -/
inductive Basis where
  | summary
  | journal
  | protocol
deriving DecidableEq, Repr

structure Claim where
  basis : Basis
  value : Nat
deriving DecidableEq, Repr

structure Receipt where
  basis : Basis
  value : Nat
deriving DecidableEq, Repr

/-- A receipt supports this deliberately small claim only when both its
question-basis and value match. -/
def Supports (receipt : Receipt) (claim : Claim) : Prop :=
  receipt.basis = claim.basis ∧ receipt.value = claim.value

instance (receipt : Receipt) (claim : Claim) : Decidable (Supports receipt claim) := by
  unfold Supports
  infer_instance

theorem support_requires_basis {receipt : Receipt} {claim : Claim}
    (h : Supports receipt claim) : receipt.basis = claim.basis :=
  h.1

theorem support_requires_value {receipt : Receipt} {claim : Claim}
    (h : Supports receipt claim) : receipt.value = claim.value :=
  h.2

theorem exact_receipt_supports (claim : Claim) :
    Supports ⟨claim.basis, claim.value⟩ claim := by
  exact ⟨rfl, rfl⟩

/-- Numerical agreement does not establish that the offered record answers
the question asked. -/
theorem same_value_is_insufficient :
    ∃ receipt : Receipt, ∃ claim : Claim,
      receipt.value = claim.value ∧ ¬ Supports receipt claim := by
  refine ⟨⟨.summary, 2⟩, ⟨.journal, 2⟩, rfl, ?_⟩
  decide

/-- Changing the requested basis invalidates an otherwise exact match. -/
theorem changed_basis_reopens {receipt : Receipt} {claim : Claim}
    (h : Supports receipt claim) (next : Basis) (different : next ≠ claim.basis) :
    ¬ Supports receipt { claim with basis := next } := by
  intro nextSupport
  exact different (nextSupport.1.symm.trans h.1)

#print axioms support_requires_basis
#print axioms support_requires_value
#print axioms exact_receipt_supports
#print axioms same_value_is_insufficient
#print axioms changed_basis_reopens

end Eosphorus.QuestionFit
