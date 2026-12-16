import Correction
import Depot
set_option autoImplicit false
namespace Eosphorus.CorrectionCases
open Eosphorus.Correction Eosphorus.Depot

private def call : Scope := ⟨7,2,91,.phone⟩
private def box : Scope := {call with channel := .inbox}
private def yes : Choice := ⟨call,15,30,true⟩
private def stop : Choice := ⟨call,20,20,false⟩
private def fresh : Choice := ⟨call,24,25,true⟩
private def chosen : Choice := ⟨box,21,28,true⟩
private def back := [yes,stop,chosen]

example : permits call 19 back = true := by decide
example : permits call 24 back = false := by decide
example : permits box 24 back = true := by decide
example : permits box 24 [yes,stop] = false := by decide
example : permits call 24 (fresh :: back) = true := by decide
example : permits call 26 (fresh :: back) = false := by decide
example : permits call 24 ({stop with day := 24, last := 24} :: fresh :: back) = false := by decide
example : permits call 24 [fresh,{stop with day := 24, last := 24}] = false := by decide
example : permits {box with event := 92} 24 back = false := by decide
example : permits {box with person := 8} 24 back = false := by decide
example : permits call 24 [] = false := by decide

private def post : Posting := ⟨91,amend.claim,2,22,true⟩
private def seen : Receipt := ⟨91,7,23,24,some true⟩
private def unknown := {seen with usable := none}
example : coverage post none 24 24 [] = none := by decide
example : coverage post (some []) 24 24 [] = some true := by decide
example : coverage post (some [7]) 24 24 [] = some false := by decide
example : acknowledged post 7 24 unknown = true ∧ timely post 7 24 24 [unknown] = false := by decide
example : timely post 7 24 24 [seen] = true ∧ permits call 24 back = false := by decide
example : timely post 7 23 24 [seen] = false := by decide
example : timely post 7 24 24 [{seen with received := 24}] = false := by decide
example : timely post 7 24 24 [{seen with received := 21}] = false := by decide
example : timely post 7 24 24 [{seen with event := 92}] = false := by decide
example : coverage post (some [7,8]) 24 24 [seen,{seen with person := 9}] = some false := by decide
example : reviewed post issued brief amend 24 = false := by decide
example : reviewed post partlyReviewed brief amend 24 = true ∧
    reviewed post partlyReviewed schedule amend 24 = false := by decide
example : reviewed {post with revision := 3} partlyReviewed brief amend 24 = false := by decide
example : reviewed post partlyReviewed brief amend 24 = true ∧
    coverage post (some [7]) 24 24 [] = some false := by decide
end Eosphorus.CorrectionCases
