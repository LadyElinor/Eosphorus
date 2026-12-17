import TelemetryBounds

open TelemetryBounds

example : ¬ ReceiptPopulationWarrant False True := by
  exact observed_rows_alone_are_insufficient

example : ¬ ReceiptPopulationWarrant True False := by
  exact declared_counts_alone_are_insufficient

example : complianceBounds 2 0 = { lower := 2, upper := 2 } := by
  exact no_unknown_gives_equal_bounds 2

example : (complianceBounds 0 1).lower = 0 := by
  rfl

example : (complianceBounds 0 1).upper = 1 := by
  rfl

example : (complianceBounds 0 1).lower ≠ (complianceBounds 0 1).upper := by
  exact one_unknown_refutes_identical_bounds 0
