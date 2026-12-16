import Respite
set_option autoImplicit false
namespace Eosphorus.RespiteCases
open Eosphorus.Respite

private def splitDay : List Gap := [⟨0,60⟩,⟨120,60⟩,⟨210,30⟩]
private def tight : List Gap := [⟨0,89⟩,⟨90,89⟩]

example : audit none 90 90 = none := by decide
example : audit (some []) 90 90 = some false := by decide
example : audit (some [⟨0,240⟩]) 90 90 = some true := by decide
example : usable splitDay = 150 ∧ longest splitDay = 60 := by decide
example : fits splitDay 0 60 = true := by decide
example : fits splitDay 1 60 = false := by decide
example : fits splitDay 60 1 = false := by decide
example : fits splitDay 120 60 = true := by decide
example : fits splitDay 120 0 = false := by decide
example : fits splitDay 210 30 = true := by decide
example : fits splitDay 210 31 = false := by decide
example : usable early = usable late ∧ longest early = longest late := by decide
example : fits early 90 90 = false ∧ fits late 90 90 = true := by decide
example : usable tight = 178 ∧ longest tight = 89 := by decide
example : longest [⟨0,89⟩,⟨90,90⟩] = 90 := by decide
example : (600 : Int) + (-700) < 0 ∧ 600 + (0 : Int) > 0 := by decide
end Eosphorus.RespiteCases
