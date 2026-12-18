namespace Eosphorus.ParameterBinding

/-- A finite run record.  `reportedScale` may describe a result, but the
modeled transition uses only `input` and `appliedDelta`. -/
structure Run where
  revision : Nat
  input : Nat
  appliedDelta : Nat
  reportedScale : Nat
  output : Nat
deriving DecidableEq, Repr

/-- The run agrees with the transition modeled in this exercise. -/
def Honest (run : Run) : Prop :=
  run.output = run.input + run.appliedDelta

/-- A deliberately narrow matched contrast.  It binds revision and input and
requires both the applied parameter and observed output to differ. -/
def ParameterContrast (left right : Run) : Prop :=
  left.revision = right.revision ∧
  left.input = right.input ∧
  left.appliedDelta ≠ right.appliedDelta ∧
  left.output ≠ right.output

/-- Only the report scale changes; the applied transition and result do not. -/
def LabelOnlyChange (left right : Run) : Prop :=
  left.revision = right.revision ∧
  left.input = right.input ∧
  left.appliedDelta = right.appliedDelta ∧
  left.output = right.output ∧
  left.reportedScale ≠ right.reportedScale

instance (run : Run) : Decidable (Honest run) := by
  unfold Honest
  infer_instance

instance (left right : Run) : Decidable (ParameterContrast left right) := by
  unfold ParameterContrast
  infer_instance

instance (left right : Run) : Decidable (LabelOnlyChange left right) := by
  unfold LabelOnlyChange
  infer_instance

/-- A display-only change cannot satisfy the modeled parameter contrast. -/
theorem label_only_blocks_parameter_contrast
    {left right : Run} (changed : LabelOnlyChange left right) :
    ¬ ParameterContrast left right := by
  intro contrast
  exact contrast.2.2.1 changed.2.2.1

/-- A parameter contrast entails a change in the applied value. -/
theorem contrast_requires_applied_change
    {left right : Run} (contrast : ParameterContrast left right) :
    left.appliedDelta ≠ right.appliedDelta :=
  contrast.2.2.1

/-- A parameter contrast entails a changed result in this narrow record. -/
theorem contrast_requires_output_change
    {left right : Run} (contrast : ParameterContrast left right) :
    left.output ≠ right.output :=
  contrast.2.2.2

/-- Different report scales can coexist with equal, honest transitions. -/
theorem different_labels_can_describe_same_behavior :
    ∃ left right : Run,
      Honest left ∧ Honest right ∧
      LabelOnlyChange left right := by
  exact ⟨⟨1, 10, 1, 1000000, 11⟩,
    ⟨1, 10, 1, 10000, 11⟩, by decide, by decide, by decide⟩

/-- Changing the applied value can produce a matched contrast, while the
theorem deliberately says nothing about external validity or causation. -/
theorem applied_change_can_form_contrast :
    ∃ left right : Run,
      Honest left ∧ Honest right ∧
      ParameterContrast left right := by
  exact ⟨⟨1, 10, 1, 1000000, 11⟩,
    ⟨1, 10, 3, 1000000, 13⟩, by decide, by decide, by decide⟩

#print axioms label_only_blocks_parameter_contrast
#print axioms contrast_requires_applied_change
#print axioms contrast_requires_output_change
#print axioms different_labels_can_describe_same_behavior
#print axioms applied_change_can_form_contrast

end Eosphorus.ParameterBinding
