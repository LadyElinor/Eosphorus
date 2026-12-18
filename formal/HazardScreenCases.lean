import HazardScreen

namespace Eosphorus.HazardScreenCases

open Eosphorus.HazardScreen

private def cleared : Screen := ⟨true, false, false, false⟩
private def supported : Screen := ⟨true, true, true, true⟩
private def unmatched : Screen := ⟨false, true, true, true⟩

example : Triggered cleared := by decide
example : ¬ NoConsentFinding cleared := by decide
example : ¬ NoCorrectionFinding cleared := by decide
example : ¬ DepletionFinding cleared := by decide
example : NoConsentFinding supported := by decide
example : NoCorrectionFinding supported := by decide
example : DepletionFinding supported := by decide
example : ¬ Triggered unmatched := by decide
example : ¬ NoConsentFinding unmatched := by decide
example : cleared.matched = supported.matched := by decide

end Eosphorus.HazardScreenCases
