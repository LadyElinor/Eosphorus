import Dispatch

set_option autoImplicit false
namespace Eosphorus.Dispatch

private def signed : State := ⟨1, some 1, false, false⟩
private def sends (xs : List Event) := (run signed xs).sent

example : sends [.note, .dispatch] = true := by decide
example : sends [.material, .dispatch] = false := by decide
example : sends [.material, .authorize 1, .dispatch] = false := by decide
example : sends [.material, .authorize 3, .material, .dispatch] = false := by decide
example : sends [.material, .authorize 2, .dispatch] = true := by decide
example : sends [.stay, .material, .lift, .dispatch] = false := by decide
example : sends [.stay, .material, .authorize 2, .dispatch] = false := by decide
example : sends [.stay, .material, .authorize 2, .lift, .dispatch] = true := by decide
example : sends [.revoke, .lift, .dispatch] = false := by decide
example : sends [.dispatch, .stay, .material, .revoke] = true := by decide
example : ready (run signed [.dispatch, .authorize 1, .lift]) = false := by decide

end Eosphorus.Dispatch
