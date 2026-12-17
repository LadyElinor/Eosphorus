import AfterRefusal

set_option autoImplicit false
namespace Eosphorus.AfterRefusalCases
open Eosphorus.AfterRefusal

private def unpaid : State := ⟨true, true, true, false⟩
private def payer : State := ⟨true, true, true, true⟩
private def conditional : State := ⟨false, true, true, true⟩

example : allowed (refuse unpaid) .contact = false := by decide
example : (refuse unpaid).dutyOpen = true := by decide
example : allowed (refuse unpaid) .inspectOwnRecords = true := by decide
example : allowed (refuse unpaid) .settle = false := by decide
example : allowed (refuse payer) .settle = true := by decide
example : allowed (refuse conditional) .settle = false := by decide
example : allowed (refuse payer) .publish = false := by decide

end Eosphorus.AfterRefusalCases
