import ConcessionReview

set_option autoImplicit false
namespace Eosphorus.ConcessionReview.Cases
open Eosphorus.ConcessionReview

def strong : Rubric := ⟨.strong, .strong, .strong, .strong, .strong, .strong, .strong, .strong⟩
def allPartial : Rubric := ⟨.partialCredit, .partialCredit, .partialCredit, .partialCredit, .partialCredit, .partialCredit, .partialCredit, .partialCredit⟩
def clear : Review :=
  ⟨strong, some true, some true, some true, some true, some true, some true, some 10, 2, some 2⟩

example : score strong = some 16 ∧ band strong = some .guardrails := by decide
example : score allPartial = some 8 ∧ band allPartial = some .reject := by decide
example : band {allPartial with baseline := .strong} = some .renegotiate := by decide
example : band {strong with exit := .failed, risk := .failed} = some .renegotiate := by decide
example : score {strong with exit := .unknown} = none := by decide
example : proceed clear = true := by decide
example : proceed {clear with independentBaseline := none} = false := by decide
example : proceed {clear with riskAdjustedDelta := some 0} = false := by decide
example : proceed {clear with revision := 3} = false := by decide
example : band {strong with exit := .failed} = some .guardrails ∧
    proceed {clear with rubric := {strong with exit := .failed}} = false := by decide
example : band {strong with baseline := .partialCredit} = some .guardrails ∧
    proceed {clear with rubric := {strong with baseline := .partialCredit}} = false := by decide
example : band {strong with exit := .partialCredit, risk := .partialCredit, incidence := .partialCredit} =
    some .guardrails := by decide
example : funding (some 0) (some 0) (some 0) = .unresolved := by decide
example : funding (some 0) (some 3) (some 0) = .federalFormulaOnly := by decide
example : funding (some 0) (some 3) (some 2) = .otherNonlease := by decide

end Eosphorus.ConcessionReview.Cases
