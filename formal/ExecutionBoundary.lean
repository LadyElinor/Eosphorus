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

#print axioms exact_mediated_effect_warrants
#print axioms proposal_alone_is_not_execution
#print axioms authentication_without_effect_is_insufficient
#print axioms actual_mismatch_blocks
#print axioms ephemeral_acceptance_is_not_freshness
#print axioms freshness_requires_durability
#print axioms persistence_does_not_upgrade

end ExecutionBoundary
