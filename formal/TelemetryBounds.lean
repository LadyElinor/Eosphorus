import Std

namespace TelemetryBounds

def ReceiptPopulationWarrant
    (expectedRowsIncluded actualFieldsChecked : Prop) : Prop :=
  expectedRowsIncluded ∧ actualFieldsChecked

theorem observed_rows_alone_are_insufficient :
    ¬ ReceiptPopulationWarrant False True := by
  simp [ReceiptPopulationWarrant]

theorem declared_counts_alone_are_insufficient :
    ¬ ReceiptPopulationWarrant True False := by
  simp [ReceiptPopulationWarrant]

structure Bounds where
  lower : Nat
  upper : Nat
  deriving DecidableEq, Repr

def complianceBounds (proven unknown : Nat) : Bounds :=
  { lower := proven, upper := proven + unknown }

theorem no_unknown_gives_equal_bounds (proven : Nat) :
    complianceBounds proven 0 = { lower := proven, upper := proven } := by
  simp [complianceBounds]

theorem one_unknown_refutes_identical_bounds (proven : Nat) :
    (complianceBounds proven 1).lower ≠
      (complianceBounds proven 1).upper := by
  simp [complianceBounds]

/-- Exhaustive disjoint flagged/unflagged strata. Each additional count
    represents one possible labeling of the unresolved units in that stratum.
    No prevalence or independence assumption is imposed. -/
theorem screening_joint_counts_iff
    (knownFlagged knownMissed unknownFlagged unknownUnflagged found missed : Nat) :
    (∃ a b : Nat, a ≤ unknownFlagged ∧ b ≤ unknownUnflagged ∧
      found = knownFlagged + a ∧ missed = knownMissed + b) ↔
    (knownFlagged ≤ found ∧ found ≤ knownFlagged + unknownFlagged ∧
      knownMissed ≤ missed ∧ missed ≤ knownMissed + unknownUnflagged) := by
  constructor
  · rintro ⟨a, b, ha, hb, hf, hm⟩
    omega
  · intro h
    refine ⟨found - knownFlagged, missed - knownMissed, ?_, ?_, ?_, ?_⟩ <;> omega

-- The observed eight true flags are identical in two completions.
-- In one there are no misses, in the other there are 92.
example : ∃ a b : Nat, a ≤ 0 ∧ b ≤ 92 ∧ 8 = 8 + a ∧ 0 = 0 + b := by
  exact ⟨0, 0, by decide, by decide, by decide, by decide⟩
example : ∃ a b : Nat, a ≤ 0 ∧ b ≤ 92 ∧ 8 = 8 + a ∧ 92 = 0 + b := by
  exact ⟨0, 92, by decide, by decide, by decide, by decide⟩

#print axioms screening_joint_counts_iff
#print axioms observed_rows_alone_are_insufficient
#print axioms declared_counts_alone_are_insufficient
#print axioms no_unknown_gives_equal_bounds
#print axioms one_unknown_refutes_identical_bounds

end TelemetryBounds
