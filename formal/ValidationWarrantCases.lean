import ValidationWarrant

namespace Eosphorus.ValidationWarrantCases

open Eosphorus.ValidationWarrant

private def internalOnly : Evaluation := ⟨true, true, false, true⟩
private def reviewed : Evaluation := ⟨true, true, true, true⟩
private def unbound : Evaluation := ⟨true, false, true, true⟩
private def outOfScope : Evaluation := ⟨true, true, true, false⟩

example : ConformancePassed internalOnly := by decide
example : ¬ WarrantedForUse internalOnly := by decide
example : WarrantedForUse reviewed := by decide
example : ¬ WarrantedForUse unbound := by decide
example : ¬ WarrantedForUse outOfScope := by decide
example : internalOnly.rubricConforms = reviewed.rubricConforms := by decide
example : ¬ ReportedControlGatePassed
    ⟨[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], 2, 5⟩ := by decide
example : ReportedControlGatePassed
    ⟨[1, 2, 3, 4, 5, 6], [1, 2], 2, 2⟩ := by decide
example : ¬ WarrantedControlGatePassed
    ⟨[1, 2, 3, 4, 5, 6], [1, 2], 2, 2⟩ := by decide
example : WarrantedControlGatePassed
    ⟨[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], 5, 5⟩ := by decide

end Eosphorus.ValidationWarrantCases
