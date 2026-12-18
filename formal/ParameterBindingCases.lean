import ParameterBinding

namespace Eosphorus.ParameterBindingCases

open Eosphorus.ParameterBinding

private def million : Run := ⟨1, 10, 1, 1000000, 11⟩
private def tenThousand : Run := ⟨1, 10, 1, 10000, 11⟩
private def appliedThree : Run := ⟨1, 10, 3, 1000000, 13⟩
private def otherRevision : Run := ⟨2, 10, 3, 1000000, 13⟩
private def otherInput : Run := ⟨1, 12, 3, 1000000, 15⟩

example : Honest million := by decide
example : Honest tenThousand := by decide
example : LabelOnlyChange million tenThousand := by decide
example : ¬ ParameterContrast million tenThousand := by decide
example : ParameterContrast million appliedThree := by decide
example : ¬ ParameterContrast million otherRevision := by decide
example : ¬ ParameterContrast million otherInput := by decide
example : ∃ left right : Run,
    Honest left ∧ Honest right ∧ LabelOnlyChange left right := by
  exact different_labels_can_describe_same_behavior
example : ∃ left right : Run,
    Honest left ∧ Honest right ∧ ParameterContrast left right := by
  exact applied_change_can_form_contrast

end Eosphorus.ParameterBindingCases
