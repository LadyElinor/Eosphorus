namespace Eosphorus.ValidationWarrant

/-- Four supplied facts about an evaluation.  The model does not authenticate
any field or decide whether the rubric is morally adequate. -/
structure Evaluation where
  rubricConforms : Bool
  evidenceBound : Bool
  independentReview : Bool
  scopeFit : Bool
deriving DecidableEq, Repr

def ConformancePassed (evaluation : Evaluation) : Prop :=
  evaluation.rubricConforms = true

/-- A deliberately strict local warrant requires more than conformance. -/
def WarrantedForUse (evaluation : Evaluation) : Prop :=
  ConformancePassed evaluation ∧
  evaluation.evidenceBound = true ∧
  evaluation.independentReview = true ∧
  evaluation.scopeFit = true

instance (evaluation : Evaluation) : Decidable (ConformancePassed evaluation) := by
  unfold ConformancePassed
  infer_instance

instance (evaluation : Evaluation) : Decidable (WarrantedForUse evaluation) := by
  unfold WarrantedForUse
  infer_instance

/-- A clean internal rubric can lack independent review. -/
theorem conformance_does_not_imply_warrant :
    ∃ evaluation : Evaluation,
      ConformancePassed evaluation ∧ ¬ WarrantedForUse evaluation := by
  exact ⟨⟨true, true, false, true⟩, rfl, by decide⟩

/-- Equal conformance states can accompany opposite local warrant states. -/
theorem same_conformance_does_not_fix_warrant :
    ∃ first second : Evaluation,
      first.rubricConforms = second.rubricConforms ∧
      WarrantedForUse first ∧ ¬ WarrantedForUse second := by
  exact ⟨⟨true, true, true, true⟩, ⟨true, true, false, true⟩,
    rfl, by decide, by decide⟩

theorem warranted_requires_independent_review {evaluation : Evaluation}
    (warranted : WarrantedForUse evaluation) :
    evaluation.independentReview = true := by
  exact warranted.2.2.1

theorem scope_mismatch_blocks_warrant {evaluation : Evaluation}
    (mismatch : evaluation.scopeFit = false) :
    ¬ WarrantedForUse evaluation := by
  intro warranted
  have impossible : false = true := mismatch.symm.trans warranted.2.2.2
  contradiction

#print axioms conformance_does_not_imply_warrant
#print axioms same_conformance_does_not_fix_warrant
#print axioms warranted_requires_independent_review
#print axioms scope_mismatch_blocks_warrant

end Eosphorus.ValidationWarrant
