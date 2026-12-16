import Reservation
import SelectionCases

set_option autoImplicit false
namespace Eosphorus.ReservationCases
open Eosphorus.Selection Eosphorus.SelectionCases Eosphorus.Reservation

def key := slot a.item
def other := {decision with chosen := b.item}
def request (s : Choice) : Request := ⟨owing,both,s,5,some ⟨s,4,5,none⟩⟩
def first := request decision
def second := request other

example : slot b.item = key := by decide
example : batch key none [] = [] := by decide
example : batch key none [first,second] = [a.item] := by decide
example : batch key none [second,first] = [b.item] := by decide
example : batch key none [first,first] = [a.item] := by decide
example : batch key (some a.item) [second] = [] := by decide
example : (batch key none [first] ++ batch key none [second]).length = 2 := by decide
example : batch key none [{first with approval := none},second] = [b.item] := by decide
example : accept key none {first with approval := second.approval} = none := by decide
example : accept key none {first with now := 6} = none := by decide
example : accept key none {first with approval := some ⟨decision,5,5,some 5⟩} = none := by decide
example : accept key none {first with approval := some ⟨decision,5,5,some 6⟩} = some a.item := by decide
example : accept key none {first with approval := some ⟨decision,3,5,none⟩} = none := by decide
example : accept key none {first with approval := some ⟨decision,6,7,none⟩} = none := by decide
example : accept key none {first with routes := contested} = none := by decide
example : accept {key with amount := 100} none first = none := by decide
example : accept {key with target := {key.target with revision := 4}} none first = none := by decide
example : accept key none (request solo) = none := by decide
example : accept key none first = some a.item ∧ remainder first.dossier 5 = some 40 := by decide
end Eosphorus.ReservationCases
