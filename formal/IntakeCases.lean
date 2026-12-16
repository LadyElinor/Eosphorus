import Intake

set_option autoImplicit false
namespace Eosphorus.Intake
open Eosphorus.Dispatch

private def cleared : State := ⟨1, some 1, false, false⟩
example : admitted 1 [false, true] = admitted 1 [false] := by decide
example : receipt 1 [false, true] ≠ receipt 1 [false] := by decide
example : (receipt 0 [true]).2 = true := by decide
example : (run cleared [.dispatch]).sent = true := by decide
example : (run cleared [.material, .authorize 1, .dispatch]).sent = false := by decide
example : (run cleared [.material, .authorize 2, .dispatch]).sent = true := by decide
example : (run cleared [.dispatch, .material]).sent = true := by decide
example : receipt 0 [true] = receipt 0 [true, true] := by decide

end Eosphorus.Intake
