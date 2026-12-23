import ServiceReform

set_option autoImplicit false
namespace Eosphorus.ServiceReform.Cases
open Eosphorus.ServiceReform

def a : Cell := ⟨1, 5, 5, some true, some true, some true⟩
def b : Cell := ⟨2, 5, 5, some true, some true, some true⟩
def ready : Review :=
  ⟨1, 9, 1, 1, [1, 2], [a, b], [10], [⟨10, some true, some false⟩],
    some true, some true, some true, some true, some true, some true, some true⟩

example : serviceReview ready = true ∧ closureReview ready = true := by decide
example : cellReview {ready with cells := [a]} = false := by decide
example : cellReview {ready with requiredCells := [1, 1], cells := [a, a]} = false := by decide
example : cellReview {ready with cells := [{a with delivered := 10}, {b with delivered := 0}]} =
    false := by decide
example : serviceReview {ready with fallbackVerified := none} = false := by decide
example : closureReview {ready with duties := []} = false := by decide
example : closureReview {ready with duties := [⟨10, some true, some true⟩]} = false := by decide
example : closureReview {ready with requiredDuties := [], duties := []} = true := by decide
def old : Review := { ready with duties := [⟨10, none, none⟩] }
def fresh : Review := { replaceProvider old 2 with reviewedRevision := 2 }
example : serviceReview fresh = true ∧ dutyReview fresh = false ∧
    closureReview fresh = false := by decide

end Eosphorus.ServiceReform.Cases
