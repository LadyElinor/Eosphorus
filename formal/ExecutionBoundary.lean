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

/-- A description can be reused. The pair of request and attempt numbers
    must be canonical in a stipulated scope, not inferred from the receipt. -/
structure Attempt where
  request : Nat
  number : Nat
  operation : Operation
  deriving DecidableEq, Repr

structure AttemptReceipt where
  observed : Attempt
  execution : Receipt
  bindingVerified : Bool
  deriving DecidableEq, Repr

def WarrantsAttempt (r : AttemptReceipt) (t : Attempt) : Prop :=
  r.observed = t ∧ r.bindingVerified = true ∧ WarrantsExecution r.execution t.operation

theorem attempt_requires_description (r : AttemptReceipt) (t : Attempt)
    (h : WarrantsAttempt r t) : WarrantsExecution r.execution t.operation :=
  h.2.2

theorem unverified_binding_blocks (r : AttemptReceipt) (t : Attempt)
    (h : r.bindingVerified = false) : ¬ WarrantsAttempt r t := by
  intro w
  have bad : false = true := h.symm.trans w.2.1
  nomatch bad

theorem different_request_blocks (r : AttemptReceipt) (t : Attempt)
    (h : r.observed.request ≠ t.request) : ¬ WarrantsAttempt r t := by
  intro w
  exact h (congrArg Attempt.request w.1)

theorem different_attempt_blocks (r : AttemptReceipt) (t : Attempt)
    (h : r.observed.number ≠ t.number) : ¬ WarrantsAttempt r t := by
  intro w
  exact h (congrArg Attempt.number w.1)

/-- A witness of a fully observed description for the first attempt. -/
def observedExecution (o : Operation) : Receipt :=
  ⟨o, some o, true, true, true, true⟩

def firstAttemptReceipt (o : Operation) (q a : Nat) : AttemptReceipt :=
  ⟨⟨q, a, o⟩, observedExecution o, true⟩

theorem first_attempt_warranted (o : Operation) (q a : Nat) :
    WarrantsAttempt (firstAttemptReceipt o q a) ⟨q, a, o⟩ := by
  simp [WarrantsAttempt, firstAttemptReceipt, observedExecution, WarrantsExecution]

theorem same_description_different_attempt (o : Operation) (q a b : Nat)
    (different : a ≠ b) :
    WarrantsExecution (firstAttemptReceipt o q a).execution o ∧
      WarrantsAttempt (firstAttemptReceipt o q a) ⟨q, a, o⟩ ∧
      ¬ WarrantsAttempt (firstAttemptReceipt o q a) ⟨q, b, o⟩ := by
  refine ⟨?_, first_attempt_warranted o q a, ?_⟩
  · exact (first_attempt_warranted o q a).2.2
  · exact different_attempt_blocks _ _ different

#print axioms attempt_requires_description
#print axioms unverified_binding_blocks
#print axioms different_request_blocks
#print axioms different_attempt_blocks
#print axioms first_attempt_warranted
#print axioms same_description_different_attempt

end ExecutionBoundary
