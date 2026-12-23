import Intake

set_option autoImplicit false
namespace Eosphorus.Intake
open Eosphorus.Dispatch

private def access (v : Nat) : Opportunity :=
  ⟨v, 1, 3, true, true, true, true, true, true, false⟩
private def cleared : State := ⟨1, some 1, false, false, 2, 4, some (access 1)⟩
example : admitted 1 [false, true] = admitted 1 [false] := by decide
example : receipt 1 [false, true] ≠ receipt 1 [false] := by decide
example : (receipt 0 [true]).2 = true := by decide
example : (run cleared [.dispatch]).sent = true := by decide
example : (run cleared [.material, .authorize 1, .dispatch]).sent = false := by decide
example : (run cleared [.material, .authorize 2, .record (access 2), .dispatch]).sent = true := by decide
example : (run cleared [.dispatch, .material]).sent = true := by decide
example : receipt 0 [true] = receipt 0 [true, true] := by decide

end Eosphorus.Intake

namespace Eosphorus.Intake
open Eosphorus.Dispatch
example : (run cleared [.material, .authorize 2, .dispatch]).sent = false := by decide
example : (run cleared [.record {access 1 with intakeComplete := false}, .dispatch]).sent = false := by decide
end Eosphorus.Intake
