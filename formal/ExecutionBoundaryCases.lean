import ExecutionBoundary

open ExecutionBoundary

def planned : Operation := ⟨1, 2, 3, 4, 5⟩
def otherTool : Operation := ⟨9, 2, 3, 4, 5⟩

example : WarrantsExecution
    { proposed := planned, actual := some planned, allowed := true,
      mediatorAuthenticated := true, effectObserved := true,
      responseBound := true }
    planned := by
  exact exact_mediated_effect_warrants planned

example : ¬ WarrantsExecution
    { proposed := planned, actual := none, allowed := true,
      mediatorAuthenticated := true, effectObserved := false,
      responseBound := false }
    planned := by
  exact proposal_alone_is_not_execution planned

example : ¬ WarrantsExecution
    { proposed := planned, actual := some otherTool, allowed := true,
      mediatorAuthenticated := true, effectObserved := true,
      responseBound := true }
    planned := by
  apply actual_mismatch_blocks
  decide

example : ¬ FreshnessWarrant True True False := by
  exact ephemeral_acceptance_is_not_freshness True True

example : FreshnessWarrant True True True := by
  simp [FreshnessWarrant]

example : afterPersistence TrustClass.untrusted 1000 = TrustClass.untrusted := by
  exact persistence_does_not_upgrade TrustClass.untrusted 1000

example : ¬ CompletionWarrantsExecution
    { completed := true, operationPerformed := false,
      effectObserved := false, outputBound := false } := by
  exact completed_placeholder_is_not_execution

example : CompletionWarrantsExecution
    { completed := true, operationPerformed := true,
      effectObserved := true, outputBound := true } := by
  exact completed_observed_bound_run_can_warrant_execution
