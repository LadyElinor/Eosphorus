import Selection
import CareCases

/-! A variant of CARE-001. Only the report of 60 has arrived.
The positive remainder is 40. Every destination here is fictional. -/
set_option autoImplicit false
namespace Eosphorus.SelectionCases
open Eosphorus.Care Eosphorus.CareCases Eosphorus.Selection

def owing : Case := { base with reports := [less] }
def confirm (dest filed : Nat) : Confirmation :=
  ⟨dest, ⟨award owing, dest, 40⟩, 3, filed, 10⟩
def a := confirm 51 4
def b := confirm 83 4
def later := confirm 97 6
def both : File := ⟨[a,b], []⟩
def three : File := ⟨[later,a,b], []⟩
def decision : Choice := ⟨1,0,4,[a,b],a.item⟩
def solo : Choice := {decision with cited := [a]}
def question : Objection := ⟨7,9,51,5,none⟩
def contested : File := {both with objections := [question]}

example : stands owing both decision 4 = true := by decide
example : stands owing both solo 4 = false := by decide
-- An incomplete file defeats even a correct comparison.
example : stands owing ⟨[a],[]⟩ solo 4 = true := by decide
example : stands owing both {decision with cited := [a,a]} 4 = false := by decide
example : stands owing both {decision with cited := [b,a]} 4 = true := by decide
example : stands owing ⟨[b,a,b],[]⟩ decision 4 = true := by decide
example : stands owing both {decision with chosen := later.item} 4 = false := by decide
example : stands owing both {decision with tick := 3} 5 = false := by decide
example : stands owing both decision 3 = false := by decide
example : stands owing three decision 5 = true ∧ stands owing three decision 6 = false := by decide
example : stands owing three {decision with cited := [a,b,later]} 6 = false := by decide
example : stands owing three {decision with tick := 6, cited := [a,b,later]} 6 = true := by decide
-- A late replacement cannot substantiate the citation even if the set is unchanged.
def copyB : Confirmation := {b with id := 400, filed := 6}
example : stands owing ⟨[a,b,copyB],[]⟩ {decision with cited := [a,copyB]} 6 = false := by decide
example : stands owing both {decision with cited := [a,{b with id := 400}]} 5 = false := by decide
example : stands owing contested decision 5 = false ∧ options owing contested 5 = [b.item] := by decide
example : stands owing contested {decision with tick := 5, cited := [b], chosen := b.item} 5 =
    true := by decide
example : blocks question {a.item with amount := 100} 5 = true ∧
    blocks question a.item 5 = true := by decide
example : usable owing both 5 {a with item := {a.item with amount := 100}} = false := by decide
example : options disputed both 4 = [] ∧ options base both 4 = [] := by decide
example : options resolved both 7 = [] := by decide
example : stands (handoff owing (offer 2) 5) both decision 5 = false := by decide
example : stands owing both {decision with tenure := 1} 4 = false := by decide
example : options owing ⟨[a], [{question with person := 10}]⟩ 5 = [a.item] := by decide
example : options owing ⟨[a], [{question with cleared := some 6}]⟩ 5 = [] ∧
    options owing ⟨[a], [{question with cleared := some 6}]⟩ 6 = [a.item] := by decide
example : options owing ⟨[a], [{question with cleared := some 5}]⟩ 6 = [] := by decide
example : options owing both 10 ≠ [] ∧ options owing both 11 = [] := by decide

-- Compare separate receiving snapshots. CARE-001 is a single-credit model.
def unpaid : Case := {base with reports := [{less with credit := ⟨0,3⟩}]}
def whole : Confirmation := {a with item := {a.item with amount := 100}}
def twoAmounts : File := ⟨[whole,a], []⟩
example : options unpaid twoAmounts 5 = [whole.item] ∧
    options owing twoAmounts 5 = [a.item] := by decide
example : options unpaid ⟨[whole,a],[question]⟩ 5 = [] ∧
    options owing ⟨[whole,a],[question]⟩ 5 = [] := by decide

-- Renewal can preserve the comparison. Losing one option cannot, even
-- when the selected destination still qualifies.
def briefB : Confirmation := {b with expires := 5}
def earlier : Choice := {decision with cited := [a,briefB]}
example : stands owing ⟨[a,briefB,copyB],[]⟩ earlier 6 = true := by decide
example : stands owing ⟨[a,briefB],[]⟩ earlier 6 = false ∧
    options owing ⟨[a,briefB],[]⟩ 6 = [a.item] := by decide

end Eosphorus.SelectionCases
