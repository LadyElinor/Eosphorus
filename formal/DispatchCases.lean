import Dispatch

set_option autoImplicit false
namespace Eosphorus.Dispatch

private def access (v : Nat) : Opportunity :=
  ⟨v, 1, 3, true, true, true, true, true, true, false⟩
private def signed : State := ⟨1, some 1, false, false, 2, 4, some (access 1)⟩
private def sends (xs : List Event) := (run signed xs).sent

example : sends [.note, .dispatch] = true := by decide
example : sends [.material, .dispatch] = false := by decide
example : sends [.material, .authorize 1, .dispatch] = false := by decide
example : sends [.material, .authorize 3, .material, .dispatch] = false := by decide
example : sends [.material, .authorize 2, .record (access 2), .dispatch] = true := by decide
example : sends [.stay, .material, .lift, .dispatch] = false := by decide
example : sends [.stay, .material, .authorize 2, .dispatch] = false := by decide
example : sends [.stay, .material, .authorize 2, .lift, .record (access 2), .dispatch] = true := by decide
example : sends [.revoke, .lift, .dispatch] = false := by decide
example : sends [.dispatch, .stay, .material, .revoke] = true := by decide
example : ready (run signed [.dispatch, .authorize 1, .lift]) = false := by decide

end Eosphorus.Dispatch

namespace Eosphorus.Dispatch
example : sends [.material, .authorize 2, .dispatch] = false := by decide
example : sends [.material, .authorize 2, .record (access 1), .dispatch] = false := by decide
example : sends [.record {access 1 with unresolved := true}, .dispatch] = false := by decide
example : sends [.record {access 1 with intakeComplete := false}, .dispatch] = false := by decide
example : sends [.record {access 1 with deadline := 4}, .dispatch] = false := by decide
example : sends [.record {access 1 with deadline := 4}, .tick, .dispatch] = true := by decide
example : (intervene ⟨true,true,true,8,6⟩ 4 4).isSome = true := by decide
example : (intervene ⟨true,true,true,9,6⟩ 4 4).isSome = false := by decide
end Eosphorus.Dispatch

namespace Eosphorus.Dispatch
example : sends [.handoff, .dispatch] = false := by decide
example : sends [.record {access 1 with deadline := 5}, .handoff,
  .authorize 1, .tick, .dispatch] = false := by decide
example : sends [.record {access 1 with deadline := 5}, .handoff,
  .authorize 1, .tick, .tick, .dispatch] = true := by decide
example : temporaryLive ⟨8,6,true,true,true⟩ 6 = false := by decide
example : (intervene ⟨false,true,true,8,6⟩ 4 4).isSome = false := by decide
example : sends [.record {access 1 with received := 3}, .dispatch] = false := by decide
end Eosphorus.Dispatch
