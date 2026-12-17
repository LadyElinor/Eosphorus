import Regression

namespace Eosphorus.RegressionCases

open Eosphorus.Regression

private def cleanSuccess : Report := ⟨0, 0⟩
private def greenMismatch : Report := ⟨1, 0⟩
private def failedProcess : Report := ⟨0, 1⟩

example : GateOpen cleanSuccess := by decide
example : ProcessSucceeded greenMismatch := by decide
example : ¬ ComparisonsClean greenMismatch := by decide
example : ¬ GateOpen greenMismatch := by decide
example : ComparisonsClean failedProcess := by decide
example : ¬ ProcessSucceeded failedProcess := by decide
example : ¬ GateOpen failedProcess := by decide

end Eosphorus.RegressionCases
