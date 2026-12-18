import ObservationBinding

namespace Eosphorus.ObservationBindingCases

open Eosphorus.ObservationBinding

private def exact : InputReceipt :=
  ⟨7, 7, true, false, true⟩

private def fallback : InputReceipt :=
  ⟨7, 0, false, true, true⟩

private def unbound : InputReceipt :=
  ⟨7, 7, true, false, false⟩

example : RequestedInputApplied exact := by decide
example : ¬ RequestedInputApplied fallback := by decide
example : ¬ RequestedInputApplied unbound := by decide
example : Output (fun n => n + 1) exact = 8 := by decide
example : Output (fun n => n + 1) fallback = 1 := by decide
example : WarrantsTargetValue ⟨12, 12, 7, false⟩ := by decide
example : ¬ WarrantsTargetValue ⟨10, 12, 7, false⟩ := by decide
example : WarrantsTargetValue ⟨10, 12, 7, true⟩ := by decide
example : ¬ WarrantsTargetValue ⟨13, 12, 7, true⟩ := by decide
example : sameAtOne 1 = changesAfterOne 1 := same_sample_opposite_target.1
example : sameAtOne 2 ≠ changesAfterOne 2 := same_sample_opposite_target.2

end Eosphorus.ObservationBindingCases
