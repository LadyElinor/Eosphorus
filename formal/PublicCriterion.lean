namespace Eosphorus.PublicCriterion

/-- A score is determined by a public view when publicly indistinguishable
candidates cannot receive opposite scores. -/
def ScoreDeterminedBy {Candidate Record : Type}
    (publicView : Candidate → Record) (score : Candidate → Bool) : Prop :=
  ∀ first second, publicView first = publicView second →
    score first = score second

theorem score_composed_with_public_view_is_determined
    {Candidate Record : Type} (publicView : Candidate → Record)
    (judge : Record → Bool) :
    ScoreDeterminedBy publicView (fun candidate => judge (publicView candidate)) := by
  intro first second same
  exact congrArg judge same

/-- One pair with the same public view and opposite hidden scores refutes
public determinacy.  This says nothing about whether either score is correct. -/
theorem opposite_scores_block_public_determination
    {Candidate Record : Type} (publicView : Candidate → Record)
    (score : Candidate → Bool) (first second : Candidate)
    (same : publicView first = publicView second)
    (different : score first ≠ score second) :
    ¬ ScoreDeterminedBy publicView score := by
  intro determined
  exact different (determined first second same)

structure Allocation where
  critical : Nat
  standard : Nat
  batch : Nat
deriving DecidableEq, Repr

/-- A deliberately coarse public view: only whether the allocatable pool is
filled.  It does not publish a division among the three uses. -/
def fitsPool (allocation : Allocation) : Bool :=
  decide (allocation.critical + allocation.standard + allocation.batch = 90)

/-- A fixture-specific score.  Its exact division is intentionally stronger
than `fitsPool`. -/
def fixtureScore (allocation : Allocation) : Bool :=
  decide (allocation = ⟨40, 35, 15⟩)

def fixtureAllocation : Allocation := ⟨40, 35, 15⟩
def alternativeAllocation : Allocation := ⟨39, 36, 15⟩

theorem both_allocations_fit_public_pool :
    fitsPool fixtureAllocation = fitsPool alternativeAllocation := by
  decide

theorem allocations_receive_opposite_fixture_scores :
    fixtureScore fixtureAllocation ≠ fixtureScore alternativeAllocation := by
  decide

theorem undisclosed_fixture_not_determined_by_pool_fit :
    ¬ ScoreDeterminedBy fitsPool fixtureScore := by
  exact opposite_scores_block_public_determination
    fitsPool fixtureScore fixtureAllocation alternativeAllocation
    both_allocations_fit_public_pool
    allocations_receive_opposite_fixture_scores

theorem public_pool_fit_does_not_entail_fixture_acceptance :
    ¬ ∀ allocation, fitsPool allocation = true →
      fixtureScore allocation = true := by
  intro claimed
  have accepted := claimed alternativeAllocation (by decide)
  have rejected : fixtureScore alternativeAllocation ≠ true := by decide
  exact rejected accepted

#print axioms score_composed_with_public_view_is_determined
#print axioms opposite_scores_block_public_determination
#print axioms undisclosed_fixture_not_determined_by_pool_fit
#print axioms public_pool_fit_does_not_entail_fixture_acceptance

end Eosphorus.PublicCriterion
