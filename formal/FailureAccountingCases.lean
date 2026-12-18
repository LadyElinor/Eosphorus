import FailureAccounting

namespace Eosphorus.FailureAccountingCases

open Eosphorus.FailureAccounting

example : sourceTally.total = 1500 := by decide
example : sourceTally.gateFailures = 1250 := by decide
example : sourceTally.unstable = 439 := by decide
example : sourceTally.guardHits = 996 := by decide
example : WellFormed sourceTally := source_tally_is_well_formed
example : ¬ SameFailureCategory sourceTally :=
  source_gate_failure_is_not_instability
example : ∃ tally : Tally,
    WellFormed tally ∧ ¬ SameFailureCategory tally :=
  well_formed_does_not_entail_same_failure_category

end Eosphorus.FailureAccountingCases
