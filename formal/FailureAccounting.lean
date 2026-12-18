namespace Eosphorus.FailureAccounting

/-- Four supplied counts over one declared population.  The structure does
not infer how any row should be classified. -/
structure Tally where
  total : Nat
  gateFailures : Nat
  unstable : Nat
  guardHits : Nat
deriving DecidableEq, Repr

def WellFormed (tally : Tally) : Prop :=
  tally.gateFailures ≤ tally.total ∧
  tally.unstable ≤ tally.total ∧
  tally.guardHits ≤ tally.total

instance (tally : Tally) : Decidable (WellFormed tally) := by
  unfold WellFormed
  infer_instance

def SameFailureCategory (tally : Tally) : Prop :=
  tally.gateFailures = tally.unstable

instance (tally : Tally) : Decidable (SameFailureCategory tally) := by
  unfold SameFailureCategory
  infer_instance

/-- Counts recalculated from the pinned GRQM shoulder table.  This constant
records arithmetic only; it does not validate the source classifications. -/
def sourceTally : Tally := ⟨1500, 1250, 439, 996⟩

theorem source_tally_is_well_formed : WellFormed sourceTally := by
  decide

theorem source_gate_failure_is_not_instability :
    ¬ SameFailureCategory sourceTally := by
  decide

theorem well_formed_does_not_entail_same_failure_category :
    ∃ tally : Tally, WellFormed tally ∧ ¬ SameFailureCategory tally := by
  exact ⟨sourceTally, source_tally_is_well_formed,
    source_gate_failure_is_not_instability⟩

theorem a_relabelled_count_needs_equality
    {tally : Tally} (same : SameFailureCategory tally) :
    tally.gateFailures = tally.unstable :=
  same

#print axioms source_tally_is_well_formed
#print axioms source_gate_failure_is_not_instability
#print axioms well_formed_does_not_entail_same_failure_category
#print axioms a_relabelled_count_needs_equality

end Eosphorus.FailureAccounting
