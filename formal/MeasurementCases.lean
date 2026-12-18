import Measurement

namespace Eosphorus.MeasurementCases

open Eosphorus.Measurement

private def observed : Report := ⟨7, .unknown, false⟩
private def permitted : Report := ⟨7, .allow, true⟩
private def stopped : Report := ⟨7, .block, true⟩
private def assertedWithoutWarrant : Report := ⟨7, .allow, false⟩

example : Valid observed := by decide
example : Valid permitted := by decide
example : Valid stopped := by decide
example : ¬ Valid assertedWithoutWarrant := by decide
example : observed.measurement = permitted.measurement := by decide
example : permitted.assessment ≠ stopped.assessment := by decide
example : (reviseAssessment permitted .unknown false).measurement = permitted.measurement := by
  exact revision_preserves_measurement _ _ _
example : ∃ a b : Report, a.measurement = b.measurement ∧ Valid a ∧ ¬ Valid b := by
  exact measurement_equality_does_not_transfer_validity
example : invertedGoodScoreRisk 20 .missing = none := by decide
example : invertedGoodScoreRisk 20 (.observed 0) = some 20 := by decide
example : invertedGoodScoreRisk 20 (.observed 20) = some 0 := by decide
example : Observation.observed 0 ≠ .missing := by decide
example : repeatedAgreement Assessment.allow none = none := by decide
example : repeatedAgreement Assessment.allow (some .allow) = some true := by decide
example : repeatedAgreement Assessment.allow (some .block) = some false := by decide

end Eosphorus.MeasurementCases
