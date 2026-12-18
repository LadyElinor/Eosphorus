namespace ExecutionBoundary

structure Operation where
  tool : Nat
  arguments : Nat
  destination : Nat
  capability : Nat
  policyVersion : Nat
  deriving DecidableEq, Repr

structure Receipt where
  proposed : Operation
  actual : Option Operation
  allowed : Bool
  mediatorAuthenticated : Bool
  effectObserved : Bool
  responseBound : Bool
  deriving DecidableEq, Repr

def WarrantsExecution (receipt : Receipt) (operation : Operation) : Prop :=
  receipt.proposed = operation ∧
  receipt.actual = some operation ∧
  receipt.allowed = true ∧
  receipt.mediatorAuthenticated = true ∧
  receipt.effectObserved = true ∧
  receipt.responseBound = true

theorem exact_mediated_effect_warrants (operation : Operation) :
    WarrantsExecution
      { proposed := operation, actual := some operation, allowed := true,
        mediatorAuthenticated := true, effectObserved := true,
        responseBound := true }
      operation := by
  simp [WarrantsExecution]

theorem proposal_alone_is_not_execution (operation : Operation) :
    ¬ WarrantsExecution
      { proposed := operation, actual := none, allowed := true,
        mediatorAuthenticated := true, effectObserved := false,
        responseBound := false }
      operation := by
  simp [WarrantsExecution]

theorem authentication_without_effect_is_insufficient (operation : Operation) :
    ¬ WarrantsExecution
      { proposed := operation, actual := some operation, allowed := true,
        mediatorAuthenticated := true, effectObserved := false,
        responseBound := true }
      operation := by
  simp [WarrantsExecution]

theorem actual_mismatch_blocks
    (receipt : Receipt) (operation : Operation)
    (different : receipt.actual ≠ some operation) :
    ¬ WarrantsExecution receipt operation := by
  intro h
  exact different h.2.1

def FreshnessWarrant
    (nonceAccepted authoritativeState durableAcrossRestart : Prop) : Prop :=
  nonceAccepted ∧ authoritativeState ∧ durableAcrossRestart

theorem ephemeral_acceptance_is_not_freshness
    (nonceAccepted authoritativeState : Prop) :
    ¬ FreshnessWarrant nonceAccepted authoritativeState False := by
  simp [FreshnessWarrant]

theorem freshness_requires_durability
    {nonceAccepted authoritativeState durableAcrossRestart : Prop}
    (h : FreshnessWarrant nonceAccepted authoritativeState durableAcrossRestart) :
    durableAcrossRestart := by
  exact h.2.2

inductive TrustClass where
  | untrusted
  | asserted
  | verified
  deriving DecidableEq, Repr

def afterPersistence (trust : TrustClass) (_copies : Nat) : TrustClass := trust

theorem persistence_does_not_upgrade
    (trust : TrustClass) (copies : Nat) :
    afterPersistence trust copies = trust := by
  rfl

/-- A terminal status does not itself say whether an operation ran, produced
an observed effect or bound that effect to an output. -/
structure CompletionReceipt where
  completed : Bool
  operationPerformed : Bool
  effectObserved : Bool
  outputBound : Bool
deriving DecidableEq, Repr

def CompletionWarrantsExecution (receipt : CompletionReceipt) : Prop :=
  receipt.completed = true ∧
  receipt.operationPerformed = true ∧
  receipt.effectObserved = true ∧
  receipt.outputBound = true

instance (receipt : CompletionReceipt) :
    Decidable (CompletionWarrantsExecution receipt) := by
  unfold CompletionWarrantsExecution
  infer_instance

/-- A placeholder can terminate cleanly without executing the named work. -/
theorem completed_placeholder_is_not_execution :
    ¬ CompletionWarrantsExecution
      { completed := true, operationPerformed := false,
        effectObserved := false, outputBound := false } := by
  decide

/-- Modeled completion warrants execution only when every independent premise
is supplied. -/
theorem completed_observed_bound_run_can_warrant_execution :
    CompletionWarrantsExecution
      { completed := true, operationPerformed := true,
        effectObserved := true, outputBound := true } := by
  decide

#print axioms exact_mediated_effect_warrants
#print axioms proposal_alone_is_not_execution
#print axioms authentication_without_effect_is_insufficient
#print axioms actual_mismatch_blocks
#print axioms ephemeral_acceptance_is_not_freshness
#print axioms freshness_requires_durability
#print axioms persistence_does_not_upgrade
#print axioms completed_placeholder_is_not_execution
#print axioms completed_observed_bound_run_can_warrant_execution

end ExecutionBoundary
