import Recovery

set_option autoImplicit false
namespace Eosphorus.RecoveryCases
open Eosphorus.Recovery

private def record : Archive := ⟨17, 23, 41⟩
private def store : Store := ⟨record, 4⟩
private def old : Grant := ⟨9, 4, 3, 8⟩
private def fresh : Grant := ⟨9, 5, 5, 9⟩

example : live store 5 old = true := by decide
example : live (revoke store) 5 old = false := by decide
example : operatorRecord (restart (revoke store)) = record := by decide
example : policyRecord (restart (revoke store)) 5 old = none := by decide
example : policyRecord (restart (revoke store)) 5 fresh = some record := by decide
example : policyRecord (restart (revoke store)) 9 fresh = none := by decide

end Eosphorus.RecoveryCases
