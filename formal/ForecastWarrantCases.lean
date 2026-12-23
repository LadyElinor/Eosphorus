import ForecastWarrant

set_option autoImplicit false
namespace Eosphorus.ForecastWarrant.Cases
open Eosphorus.ForecastWarrant

def life : Scope := ⟨1, 4, .lifecycle, 10, 2⟩
def annual : Scope := { life with kind := .appropriation, horizon := 1 }
def base : Scenario := ⟨1, false, 50, some true⟩
def adverse : Scenario := ⟨2, true, 200, some true⟩
def ready : Review :=
  ⟨life, life, 3, 2, 4, 200, [1, 2], [base, adverse],
    some true, some true, some true, some true, some true, some true⟩

example : supportsScope annual annual = true ∧ supportsScope annual life = false := by decide
example : commitmentReview ready = true := by decide
example : commitmentReview {ready with reviewedScope := annual} = false := by decide
example : commitmentReview {ready with scope := annual, reviewedScope := annual} = false := by decide
example : commitmentReview {ready with scope := {life with revision := 5}} = false := by decide
example : commitmentReview {ready with now := 4} = true := by decide
example : commitmentReview {ready with now := 5} = false := by decide
example : commitmentReview {ready with now := 1} = false := by decide
example : scenarioReview {ready with scenarios := [base]} = false := by decide
example : scenarioReview {ready with scenarios := [base], requiredScenarios := [1]} = false := by decide
example : scenarioReview {ready with scenarios := [base, base], requiredScenarios := [1,1]} =
    false := by decide
def high : Review := {ready with scenarios := [base, {adverse with cost := 201}]}
example : scenarioReview high = true ∧ withinLimit high = false ∧
    commitmentReview high = false := by decide

end Eosphorus.ForecastWarrant.Cases
