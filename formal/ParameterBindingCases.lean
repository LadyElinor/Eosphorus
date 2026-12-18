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

private def declaredTwenty : ReceiptRun := ⟨1, 20, 0, 10, 101⟩
private def declaredFifty : ReceiptRun := ⟨1, 50, 0, 10, 202⟩
private def appliedFifty : ReceiptRun := ⟨1, 50, 50, 60, 202⟩

example : ReceiptContrast declaredTwenty declaredFifty := by decide
example : ReceiptOnlyChange declaredTwenty declaredFifty := by decide
example : ¬ BehaviorContrast declaredTwenty declaredFifty := by decide
example : BehaviorContrast declaredTwenty appliedFifty := by decide
example : ∃ left right : ReceiptRun,
    ReceiptContrast left right ∧ ¬ BehaviorContrast left right := by
  exact changed_receipt_can_bind_ignored_parameter

end Eosphorus.ParameterBindingCases
