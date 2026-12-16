import Together

set_option autoImplicit false
namespace Eosphorus.TogetherCases
open Eosphorus.Respite Eosphorus.Together

private def whole : List Gap := [⟨0,60⟩]
private def live (cs : List (List Gap)) (start : Nat) (access : Option Bool)
    (choices : List (Option Bool)) : Bool :=
  decide (2 ≤ cs.length ∧ cs.length = choices.length ∧ access = some true) &&
  choices.all (fun c => decide (c = some true)) && cs.all (fun gs => fits gs start 45)
private def both := [some true,some true]

example : live [[],whole] 0 (some true) both = false := by decide
example : live [whole,[]] 0 (some true) both = false := by decide
example : live [whole,whole] 0 (some true) both = true := by decide
example : live [whole,whole] 0 none both = false := by decide
example : live [whole,whole] 0 (some false) both = false := by decide
example : live [whole,whole] 0 (some true) [some false,some true] = false := by decide
example : live [whole,whole] 0 (some true) [none,some true] = false := by decide
example : live [] 0 (some true) [] = false := by decide
example : live [whole] 0 (some true) [some true] = false := by decide
example : live [whole,whole] 15 (some true) both = true := by decide
example : live [whole,whole] 16 (some true) both = false := by decide
example : live [whole,[⟨8,44⟩]] 8 (some true) both = false := by decide
example : live [whole,[⟨7,46⟩]] 7 (some true) both = true := by decide
example : latest [⟨3,57⟩,⟨15,45⟩,⟨0,60⟩] = 15 := by decide
example : live [ab,ac,bc] 0 (some true) (some true :: both) = false := by decide
end Eosphorus.TogetherCases
