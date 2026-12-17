namespace AttestedState

inductive Status where
  | done
  | signed
  | validated
  | integrated
  | delivered
  deriving DecidableEq, Repr

structure Binding where
  artifact : Nat
  revision : Nat
  actor : Nat
  authority : Nat
  dependencyState : Nat
  workload : Nat
  deriving DecidableEq, Repr

structure Claim where
  status : Status
  binding : Binding
  deriving DecidableEq, Repr

structure Receipt where
  observed : Claim
  exported : Bool
  deriving DecidableEq, Repr

def Warrants (receipt : Receipt) (claim : Claim) : Prop :=
  receipt.exported = true ∧ receipt.observed = claim

theorem exact_exported_warrants (claim : Claim) :
    Warrants { observed := claim, exported := true } claim := by
  exact ⟨rfl, rfl⟩

theorem unexported_does_not_warrant (claim : Claim) :
    ¬ Warrants { observed := claim, exported := false } claim := by
  simp [Warrants]

theorem binding_mismatch_blocks
    (receipt : Receipt) (claim : Claim)
    (different : receipt.observed.binding ≠ claim.binding) :
    ¬ Warrants receipt claim := by
  intro h
  apply different
  rw [h.2]

theorem matching_label_is_insufficient :
    ∃ left right : Claim,
      left.status = right.status ∧ left.binding ≠ right.binding := by
  let b1 : Binding := ⟨0, 0, 0, 0, 0, 0⟩
  let b2 : Binding := ⟨0, 1, 0, 0, 0, 0⟩
  exact ⟨⟨Status.done, b1⟩, ⟨Status.done, b2⟩, rfl, by decide⟩

structure Lifecycle where
  done : Bool
  signed : Bool
  validated : Bool
  integrated : Bool
  delivered : Bool
  deriving DecidableEq, Repr

theorem integration_does_not_imply_validation :
    ∃ state : Lifecycle,
      state.integrated = true ∧ state.validated = false := by
  exact ⟨⟨false, false, false, true, false⟩, rfl, rfl⟩

theorem signature_does_not_imply_authority :
    ∃ signed authorized : Bool, signed = true ∧ authorized = false := by
  exact ⟨true, false, rfl, rfl⟩

theorem completion_does_not_imply_delivery :
    ∃ state : Lifecycle,
      state.done = true ∧ state.delivered = false := by
  exact ⟨⟨true, false, false, false, false⟩, rfl, rfl⟩

#print axioms exact_exported_warrants
#print axioms unexported_does_not_warrant
#print axioms binding_mismatch_blocks
#print axioms matching_label_is_insufficient
#print axioms integration_does_not_imply_validation
#print axioms signature_does_not_imply_authority
#print axioms completion_does_not_imply_delivery

end AttestedState

