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

#print axioms observed_rows_alone_are_insufficient
#print axioms declared_counts_alone_are_insufficient
#print axioms no_unknown_gives_equal_bounds
#print axioms one_unknown_refutes_identical_bounds

end TelemetryBounds
