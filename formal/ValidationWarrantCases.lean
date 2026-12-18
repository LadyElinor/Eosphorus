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

end Eosphorus.ValidationWarrantCases
